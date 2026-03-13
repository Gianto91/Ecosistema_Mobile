import os
from typing import Optional

from framework.core.config import SCREENSHOTS_DIR
from framework.core.logger import get_logger

logger = get_logger(__name__)


def take_screenshot(driver, step_name: str) -> Optional[str]:
    """
    Toma una captura de pantalla y la guarda en report/screenshots/.

    Args:
        driver: instancia del driver de Appium.
        step_name: nombre descriptivo del paso (se usará como nombre de archivo).

    Returns:
        Ruta absoluta de la imagen guardada, o None si falló.
    """
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

    safe_name = step_name.replace(" ", "_").replace("/", "-")
    img_path = os.path.join(SCREENSHOTS_DIR, f"{safe_name}.png")

    try:
        driver.save_screenshot(img_path)
        logger.debug(f"Captura guardada: {img_path}")
        return img_path
    except Exception as e:
        logger.error(f"No se pudo tomar la captura '{step_name}': {e}")
        return None
