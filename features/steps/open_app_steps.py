from behave import given
from selenium.webdriver.support.ui import WebDriverWait
from framework.core.logger import get_logger

logger = get_logger(__name__)


@given("the app is launched")
def step_launch_app(context):
    assert context.driver is not None, "El driver no fue inicializado"
    # Espera explícita: verifica que el contexto de la app esté activo
    WebDriverWait(context.driver, 15).until(
        lambda d: d.current_package is not None or d.execute_script("mobile: activeAppInfo") is not None
    )
    logger.info("Aplicación lanzada y activa")