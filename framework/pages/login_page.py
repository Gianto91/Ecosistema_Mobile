from framework.pages.base_page import BasePage
from framework.locators.login_locators import LoginLocators

class LoginPage(BasePage):

    def abrir_pantalla_login(self):
        self.click(LoginLocators.MENU_LOGIN_SCREEN)
    
    def ingresar_usuario(self, usuario):
        self.type_text(LoginLocators.INPUT_USER, usuario)

    def ingresar_password(self, password):
        self.type_text(LoginLocators.INPUT_PASS, password)

    def click_en_login(self):
        self.click(LoginLocators.BTN_LOGIN)

    def obtener_mensaje_error(self):
        self.wait_for_element(LoginLocators.ERROR_MESSAGE)
        return self.get_text(LoginLocators.ERROR_MESSAGE)

    def realizar_login_completo(self, usuario, password):
        """Método de alto nivel para el step de Behave"""
        self.abrir_pantalla_login()
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.click_en_login()

