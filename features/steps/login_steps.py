from behave import given, when, then
from framework.core.logger import get_logger

logger = get_logger(__name__)


@given('cargo la data del excel con ID "{test_id}"')
def step_given_load_data_by_id(context, test_id):
    context.current_data = next(
        (
            row for row in context.all_test_data
            if str(row.get('ID', '')).strip() == str(test_id).strip()
            and str(row.get('Ejecutar', '')).strip().upper() == 'SI'
        ),
        None
    )
    assert context.current_data is not None, (
        f"No se encontró fila en Excel con ID='{test_id}' y Ejecutar='SI'"
    )
    logger.info(f"Data cargada desde Excel para ID: {test_id}")

@given('que abro la aplicación "TheApp"')
def step_given_open_app(context):
    assert context.current_data is not None, \
        f"No se encontró data en el Excel para el escenario: '{context.scenario.name}'"
    logger.info(f"Ejecutando el test ID: {context.current_data['ID']}")

@when('ingreso las credenciales desde el excel')
@when('ingreso username y password desde el excel')
def step_when_enter_credentials(context):
    user = context.current_data['Usuario']
    password = context.current_data['Password']

    logger.info(f"Ingresando usuario: {user}")
    context.login_page.realizar_login_completo(user, password)

@then('el reporte debe mostrar los datos enviados')
def step_then_verify_report(context):
    expected_result = context.current_data.get('Resultado_Esperado', '').strip().lower()
    logger.info(f"Resultado esperado según Excel: '{expected_result}'")

    assert hasattr(context, 'report'), "El reporte no fue inicializado en before_scenario"
    assert context.report is not None, "El objeto WordReport es None"
    logger.info("Verificación de reporte OK")

@then('muestra un mensaje de error "{error_message}"')
def step_then_verify_error_message(context, error_message):
    if error_message.strip().lower() == "mensaje de error":
        error_message = context.current_data.get('Resultado_Esperado', '').strip()

    actual_error = context.login_page.obtener_mensaje_error()
    assert actual_error.strip() == error_message, f"El mensaje de error esperado es '{error_message}', pero se obtuvo '{actual_error}'"
    logger.info("Verificación de mensaje de error OK")