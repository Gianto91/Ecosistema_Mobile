import os
import subprocess
from datetime import datetime

from framework.core.driver_factory import create_driver
from framework.core.excel_reader import ExcelReader
from framework.core.word_report import WordReport
from framework.core.logger import get_logger
from framework.core import config
from framework.utils.screenshot import take_screenshot
from framework.pages.login_page import LoginPage
from framework.pages.booking_search_page import BookingSearchPage

logger = get_logger(__name__)


def _resolve_sheet_name_from_tags(scenario, available_sheets):
    """Obtiene la hoja a partir de tags @hoja_<NombreHoja> o @sheet_<NombreHoja>."""
    if not available_sheets:
        return "Hoja1"

    tags = getattr(scenario, "tags", [])
    for tag in tags:
        tag_value = str(tag).strip()
        for prefix in ("hoja_", "sheet_"):
            if tag_value.lower().startswith(prefix):
                candidate = tag_value[len(prefix):]
                for sheet_name in available_sheets:
                    if sheet_name.lower() == candidate.lower():
                        return sheet_name

    return "Hoja1" if "Hoja1" in available_sheets else available_sheets[0]


def _append_report_evidence(context, title, content):
    if hasattr(context, "report") and context.report is not None:
        context.report.add_text_evidence(title, content)


def _cleanup_screenshots_dir():
    if not os.path.isdir(config.SCREENSHOTS_DIR):
        return
    for file_name in os.listdir(config.SCREENSHOTS_DIR):
        if file_name.lower().endswith(".png"):
            file_path = os.path.join(config.SCREENSHOTS_DIR, file_name)
            try:
                os.remove(file_path)
            except OSError:
                pass


def reset_app_state(context):
    """Reinicia la app al final de cada escenario para aislar pruebas."""
    driver = getattr(context, "driver", None)
    if driver is None:
        return

    reset_mode = getattr(context, "reset_mode", "hard")

    app_id = (
        config.ANDROID_APP_PACKAGE
        if context.platform == "android"
        else config.IOS_BUNDLE_ID
    )

    try:
        if context.platform == "android":
            driver.terminate_app(app_id)
            if reset_mode == "hard":
                clear_result = subprocess.run(
                    ["adb", "shell", "pm", "clear", app_id],
                    check=True,
                    capture_output=True,
                    text=True
                )
                pid_result = subprocess.run(
                    ["adb", "shell", "pidof", app_id],
                    check=False,
                    capture_output=True,
                    text=True
                )
                is_running = bool(pid_result.stdout.strip())
                clear_output = (clear_result.stdout or clear_result.stderr).strip()
                verification_msg = (
                    f"pm clear: {clear_output or 'sin salida'} | "
                    f"proceso activo tras limpieza: {is_running}"
                )
                _append_report_evidence(context, "Reset post-escenario (Android hard)", verification_msg)
                logger.info(f"Verificación reset hard: {verification_msg}")
            if reset_mode == "hard":
                logger.info("Reinicio duro aplicado: app cerrada y caché limpiada")
            else:
                driver.activate_app(app_id)
                logger.info("Reinicio suave aplicado: app cerrada y relanzada")
        else:
            # En iOS simulador/dispositivo relanzamos para dejar estado limpio.
            driver.terminate_app(app_id)
            driver.activate_app(app_id)
            if reset_mode == "hard":
                logger.info("En iOS se aplicó reinicio suave (hard reset no implementado)")
            else:
                logger.info("Reinicio suave aplicado en iOS")
    except Exception as e:
        logger.warning(f"No se pudo reiniciar la app al finalizar escenario: {e}")

def before_all(context):
    # 1. Determinar plataforma
    context.platform = os.getenv("PLATFORM", "android").lower()
    logger.info(f"Plataforma seleccionada: {context.platform}")
    context.reset_mode = os.getenv("APP_RESET_MODE", "hard").lower()
    if context.reset_mode not in ("hard", "soft"):
        logger.warning(f"APP_RESET_MODE inválido: {context.reset_mode}. Se usará 'hard'")
        context.reset_mode = "hard"
    logger.info(f"Modo de reinicio post-escenario: {context.reset_mode}")

    # 2. Descubrir hojas y cargar data por defecto
    context.available_sheets = ExcelReader.get_sheet_names(config.EXCEL_FILE)
    if not context.available_sheets:
        raise RuntimeError("No se encontraron hojas en test_data.xlsx")

    context.sheet_data_cache = {}
    default_sheet = "Hoja1" if "Hoja1" in context.available_sheets else context.available_sheets[0]
    context.all_test_data = ExcelReader.get_data(config.EXCEL_FILE, default_sheet)
    context.sheet_data_cache[default_sheet] = context.all_test_data
    logger.info(
        f"Hojas disponibles: {context.available_sheets}. "
        f"Hoja por defecto: {default_sheet} | Filas: {len(context.all_test_data)}"
    )

    # 2.1 Inicializar un único reporte para toda la ejecución
    first_row = context.all_test_data[0] if context.all_test_data else {}
    device_name = (
        config.ANDROID_DEVICE_NAME
        if context.platform == "android"
        else config.IOS_DEVICE_NAME
    )
    report_test_name = first_row.get('Prueba', 'Ejecución completa Behave')
    if report_test_name is None or str(report_test_name).strip() == "":
        report_test_name = "Ejecución completa Behave"

    context.report = WordReport(
        tester_name=first_row.get('QA_Responsable', 'QA Team'),
        test_name=str(report_test_name).strip(),
        platform=context.platform,
        device=device_name,
        logo_path=config.REPORT_LOGO_FILE
    )
    context.report_name = f"Reporte_Ejecucion_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    context.executed_scenarios = 0
    context.failed_scenarios = 0

    # Limpiar screenshots residuales al iniciar la corrida
    _cleanup_screenshots_dir()

    # 3. Inicializar el Driver (solo una vez para la suite)
    context.driver = None
    try:
        context.driver = create_driver(context.platform)
        logger.info("Driver inicializado correctamente")
    except Exception as e:
        logger.error(f"Error al inicializar el driver: {e}")
        raise

def before_scenario(context, scenario):
    app_id = (
        config.ANDROID_APP_PACKAGE
        if context.platform == "android"
        else config.IOS_BUNDLE_ID
    )
    context.driver.activate_app(app_id)

    selected_sheet = _resolve_sheet_name_from_tags(scenario, context.available_sheets)
    if selected_sheet in context.sheet_data_cache:
        context.all_test_data = context.sheet_data_cache[selected_sheet]
    else:
        context.all_test_data = ExcelReader.get_data(config.EXCEL_FILE, selected_sheet)
        context.sheet_data_cache[selected_sheet] = context.all_test_data
    context.current_sheet = selected_sheet

    # 1. Buscar la data específica para este escenario usando el nombre o un tag
    # Buscamos en el Excel la fila donde 'Escenario_Nombre' coincida con el nombre en Gherkin
    context.current_data = next((row for row in context.all_test_data 
                                if row['Escenario_Nombre'] == scenario.name), None)

    if hasattr(context, 'report') and context.report is not None:
        scenario_name_for_header = None
        scenario_id_for_header = None
        if context.current_data:
            scenario_name_for_header = context.current_data.get('Escenario_Nombre')
            scenario_id_for_header = context.current_data.get('ID')
        context.report.set_test_name(scenario_name_for_header or scenario.name)
        context.report.set_test_id(scenario_id_for_header or "N/A")

    context.executed_scenarios += 1
    _append_report_evidence(
        context,
        f"Escenario #{context.executed_scenarios}",
        f"Nombre: {scenario.name} | Hoja: {context.current_sheet}"
    )
    
    # 3. Inicializar las Pages para este escenario
    context.login_page = LoginPage(context.driver, context.platform)
    context.booking_page = BookingSearchPage(context.driver, context.platform)

def after_step(context, step):
    # Tomar evidencia de cada paso, sea que falló o pasó
    if hasattr(context, 'report') and context.report is not None:
        step_label = f"{step.step_type.upper()} {step.name}"
        img_path = take_screenshot(context.driver, step_label)
        if img_path:
            context.report.add_step_evidence(step_label, img_path)
            try:
                os.remove(img_path)
            except OSError:
                logger.warning(f"No se pudo eliminar screenshot temporal: {img_path}")

def after_scenario(context, scenario):
    if hasattr(context, 'report') and context.report is not None:
        _append_report_evidence(
            context,
            f"Resultado escenario: {scenario.name}",
            f"Estado: {scenario.status}"
        )

    status_name = getattr(scenario.status, "name", str(scenario.status)).lower()
    if status_name in ("failed", "error", "hook_error", "undefined"):
        context.failed_scenarios += 1
        logger.info(
            f"Escenario marcado como fallido para reporte: {scenario.name} (status={status_name})"
        )

    reset_app_state(context)

def after_all(context):
    if hasattr(context, 'report') and context.report is not None:
        run_has_failures = bool(getattr(context, "failed", False)) or context.failed_scenarios > 0
        logger.info(
            f"Resumen ejecución: failed_flag={getattr(context, 'failed', False)}, "
            f"failed_scenarios={context.failed_scenarios}, "
            f"estado_cabecera={'FALLIED' if run_has_failures else 'APROVED'}"
        )
        context.report.set_test_status(not run_has_failures)
        status_suffix = "fallied" if run_has_failures else "Aproved"
        report_file_name = f"{context.report_name}-{status_suffix}"
        context.report.save_report(report_file_name)
        logger.info(f"Reporte único guardado: {report_file_name}.docx")

    if getattr(context, 'driver', None) is not None:
        context.driver.quit()
        logger.info("Driver cerrado correctamente")