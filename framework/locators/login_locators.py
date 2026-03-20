class LoginLocators:
    # Formato: "plataforma": (estrategia, selector)

    # Opción del menú principal para entrar al formulario de Login
    MENU_LOGIN_SCREEN = {
        "android": ("accessibility id", "Login Screen"),
        "ios": ("accessibility id", "Login Screen")
    }
    
    # Campo de usuario
    INPUT_USER = {
        "android": ("accessibility id", "username"),
        "ios": ("accessibility id", "username")
    }
    
    # Campo de contraseña
    INPUT_PASS = {
        "android": ("accessibility id", "password"),
        "ios": ("accessibility id", "password")
    }
    
    # Botón de Login
    BTN_LOGIN = {
        "android": ("accessibility id", "loginBtn"),
        "ios": ("accessibility id", "loginBtn")
    }

    ERROR_MESSAGE = {
        "android": ("xpath", "//android.widget.TextView[@resource-id='android:id/message']"),
        "ios": ("accessibility id", "error")
    }