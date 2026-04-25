class BookingLocators:
    # Formato: "plataforma": (estrategia, selector)

    # Opción del menú principal para entrar a la búsqueda de reservas
    MENU_BOOKING_SEARCH = {
        "android": ("accessibility id", "Booking Search"),
        "ios": ("accessibility id", "Booking Search")
    }

    # Campo de destino / búsqueda
    INPUT_DESTINATION = {
        "android": ("accessibility id", "destinationInput"),
        "ios": ("accessibility id", "destinationInput")
    }

    # Campos de fecha (desde / hasta)
    INPUT_DATE_FROM = {
        "android": ("accessibility id", "dateFrom"),
        "ios": ("accessibility id", "dateFrom")
    }

    INPUT_DATE_TO = {
        "android": ("accessibility id", "dateTo"),
        "ios": ("accessibility id", "dateTo")
    }

    # Botón de búsqueda
    BTN_SEARCH = {
        "android": ("accessibility id", "searchBtn"),
        "ios": ("accessibility id", "searchBtn")
    }

    # Resultado individual en la lista de resultados
    RESULT_ITEM = {
        "android": ("xpath", "//android.widget.ListView/android.view.ViewGroup"),
        "ios": ("xpath", "//XCUIElementTypeTable/XCUIElementTypeCell")
    }
class BookingLocators:
    # Pre-flujo / permisos
    BTN_OK_NOTIFICATION = {
        "android": (
            "android uiautomator",
            'new UiSelector().className("android.widget.Button").instance(2)'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[1]")
    }

    BTN_ALLOW_NOTIFICATION = {
        "android": (
            "android uiautomator",
            'new UiSelector().resourceId("com.android.permissioncontroller:id/permission_allow_button")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[1]")
    }

    BTN_CLOSE_SESSION = {
        "android": (
            "android uiautomator",
            'new UiSelector().resourceId("CROSS")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[1]")
    }

    # Búsqueda destino y fechas
    INPUT_DESTINATION = {
        "android": (
            "android uiautomator",
            'new UiSelector().resourceIdMatches(".*stays-destination.*")'
        ),
        "ios": ("accessibility id", "stays-destination")
    }

    INPUT_DESTINATION_EDITTEXT = {
        "android": (
            "android uiautomator",
            'new UiSelector().className("android.widget.EditText")'
        ),
        "ios": ("xpath", "//XCUIElementTypeTextField")
    }

    INPUT_DESTINATION_FOCUSED = {
        "android": (
            "android uiautomator",
            'new UiSelector().focused(true)'
        ),
        "ios": ("xpath", "//XCUIElementTypeTextField[@hasKeyboardFocus='true']")
    }

    DEFAULT_DROPDOWN_DESTINATION = {
        "android": (
            "android uiautomator",
            'new UiSelector().text("Trending in Cartagena de Indias, Colombia")'
        ),
        "ios": ("accessibility id", "Trending in Cartagena de Indias, Colombia")
    }

    DEFAULT_CITY_DESTINATION = {
        "android": (
            "android uiautomator",
            'new UiSelector().text("Cartagena de Indias").instance(0)'
        ),
        "ios": ("accessibility id", "Cartagena de Indias")
    }

    BTN_SELECT_DATE = {
        "android": (
            "android uiautomator",
            'new UiSelector().resourceId("com.booking:id/facet_date_picker_confirm")'
        ),
        "ios": ("accessibility id", "Confirm")
    }

    DATE_PICKER_MONTH_TITLE = {
        "android": (
            "xpath",
            '//*[@content-desc="May 2026"]'
        ),
        "ios": ("xpath", "//XCUIElementTypeStaticText[contains(@name, '2026')]")
    }

    DATE_PICKER_NEXT_MONTH = {
        "android": (
            "android uiautomator",
            'new UiSelector().descriptionContains("Next month")'
        ),
        "ios": ("accessibility id", "Next month")
    }

    DATE_PICKER_PREV_MONTH = {
        "android": (
            "android uiautomator",
            'new UiSelector().descriptionContains("Previous month")'
        ),
        "ios": ("accessibility id", "Previous month")
    }

    # Ocupación
    INPUT_OCCUPANCY = {
        "android": (
            "android uiautomator",
            'new UiSelector().resourceId("stays-occupancy")'
        ),
        "ios": ("accessibility id", "stays-occupancy")
    }

    INCREASE_ROOMS = {
        "android": (
            "android uiautomator",
            'new UiSelector().description("Increase Rooms")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[@name='Increase Rooms']")
    }

    DECREASE_ROOMS = {
        "android": (
            "android uiautomator",
            'new UiSelector().description("Decrease Rooms")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[@name='Decrease Rooms']")
    }

    INCREASE_ADULTS = {
        "android": (
            "android uiautomator",
            'new UiSelector().description("Increase Adults")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[@name='Increase Adults']")
    }

    DECREASE_ADULTS = {
        "android": (
            "android uiautomator",
            'new UiSelector().description("Decrease Adults")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[@name='Decrease Adults']")
    }

    INCREASE_CHILDREN = {
        "android": (
            "android uiautomator",
            'new UiSelector().description("Increase Children")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[@name='Increase Children']")
    }

    DECREASE_CHILDREN = {
        "android": (
            "android uiautomator",
            'new UiSelector().description("Decrease Children")'
        ),
        "ios": ("xpath", "//XCUIElementTypeButton[@name='Decrease Children']")
    }

    CHILD_AGE_DROPDOWN = {
        "android": (
            "android uiautomator",
            'new UiSelector().resourceId("InputRadioCurrentOption_TestTag")'
        ),
        "ios": ("xpath", "//XCUIElementTypePicker")
    }

    BTN_APPLY_OCCUPANCY = {
        "android": (
            "android uiautomator",
            'new UiSelector().className("android.widget.Button").instance(6)'
        ),
        "ios": ("accessibility id", "Apply")
    }

    BTN_SEARCH = {
        "android": (
            "android uiautomator",
            'new UiSelector().resourceId("TextTestTag_TestTag")'
        ),
        "ios": ("accessibility id", "Search")
    }
