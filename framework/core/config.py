import os

# ── Appium ────────────────────────────────────────────────────────────────────
APPIUM_HOST = os.getenv("APPIUM_HOST", "127.0.0.1")
APPIUM_PORT = os.getenv("APPIUM_PORT", "4723")
APPIUM_URL = f"http://{APPIUM_HOST}:{APPIUM_PORT}"

# ── Plataforma ─────────────────────────────────────────────────────────────────
PLATFORM = os.getenv("PLATFORM", "android").lower()

# ── Timeouts (segundos) ────────────────────────────────────────────────────────
DEFAULT_WAIT = int(os.getenv("DEFAULT_WAIT", 15))
IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", 5))

# ── Rutas ──────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORT_DIR = os.path.join(BASE_DIR, "report")
SCREENSHOTS_DIR = os.path.join(REPORT_DIR, "screenshots")
REPORT_ASSETS_DIR = os.path.join(REPORT_DIR, "assets")
REPORT_LOGO_FILE = os.getenv("REPORT_LOGO_FILE", os.path.join(REPORT_ASSETS_DIR, "qa_logo.png"))
EXCEL_FILE = os.path.join(DATA_DIR, "test_data.xlsx")

# ── Dispositivos ───────────────────────────────────────────────────────────────
ANDROID_DEVICE_NAME = os.getenv("ANDROID_DEVICE_NAME", "Medium_Phone_API_36.1")
ANDROID_APP_PACKAGE = os.getenv("ANDROID_APP_PACKAGE", "com.appiumpro.the_app")
ANDROID_APP_ACTIVITY = os.getenv("ANDROID_APP_ACTIVITY", ".MainActivity")

IOS_DEVICE_NAME = os.getenv("IOS_DEVICE_NAME", "iPhone 16e")
IOS_OS_VERSION = os.getenv("IOS_OS_VERSION", "18.3")
IOS_BUNDLE_ID = os.getenv("IOS_BUNDLE_ID", "com.appiumpro.the_app")
