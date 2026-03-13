from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from framework.core import config


def create_driver(platform: str):

    if platform.lower() == "android":
        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.device_name = config.ANDROID_DEVICE_NAME
        options.automation_name = "UiAutomator2"
        options.app_package = config.ANDROID_APP_PACKAGE
        options.app_activity = config.ANDROID_APP_ACTIVITY
        options.no_reset = True

    elif platform.lower() == "ios":
        options = XCUITestOptions()
        options.platform_name = "iOS"
        options.device_name = config.IOS_DEVICE_NAME
        options.os_version = config.IOS_OS_VERSION
        options.automation_name = "XCUITest"
        options.bundle_id = config.IOS_BUNDLE_ID
        options.no_reset = True

    else:
        raise ValueError(f"Platform not supported: '{platform}'")

    driver = webdriver.Remote(
        command_executor=config.APPIUM_URL,
        options=options
    )

    return driver