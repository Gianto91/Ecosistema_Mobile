from framework.pages.base_page import BasePage
from framework.locators.booking_locators import BookingLocators


class BookingSearchPage(BasePage):

    def abrir_pantalla_busqueda(self):
        self.click(BookingLocators.MENU_BOOKING_SEARCH)

    def ingresar_destino(self, destino):
        self.type_text(BookingLocators.INPUT_DESTINATION, destino)

    def seleccionar_fecha_desde(self, fecha):
        # Implementación mínima: escribe la fecha en el campo
        self.type_text(BookingLocators.INPUT_DATE_FROM, fecha)

    def seleccionar_fecha_hasta(self, fecha):
        self.type_text(BookingLocators.INPUT_DATE_TO, fecha)

    def click_en_buscar(self):
        self.click(BookingLocators.BTN_SEARCH)

    def obtener_resultados(self):
        self.wait_for_element(BookingLocators.RESULT_ITEM)
        return self.get_elements(BookingLocators.RESULT_ITEM)

    def seleccionar_resultado_por_indice(self, indice=0):
        items = self.obtener_resultados()
        if items and len(items) > indice:
            items[indice].click()

    def realizar_busqueda(self, destino, fecha_desde, fecha_hasta):
        self.abrir_pantalla_busqueda()
        self.ingresar_destino(destino)
        self.seleccionar_fecha_desde(fecha_desde)
        self.seleccionar_fecha_hasta(fecha_hasta)
        self.click_en_buscar()
from datetime import datetime

from appium.webdriver.common.appiumby import AppiumBy
from framework.pages.base_page import BasePage
from framework.locators.booking_locators import BookingLocators


class BookingSearchPage(BasePage):
    DEFAULT_ROOMS = 1
    DEFAULT_ADULTS = 2
    DEFAULT_CHILDREN = 0

    def _safe_click(self, locator_dict, timeout=3):
        if self.is_element_present(locator_dict, timeout=timeout):
            self.click(locator_dict)
            return True
        return False

    def dismiss_initial_popups(self):
        # No todos los diálogos aparecen en cada ejecución.
        self._safe_click(BookingLocators.BTN_OK_NOTIFICATION)
        self._safe_click(BookingLocators.BTN_ALLOW_NOTIFICATION)
        self._safe_click(BookingLocators.BTN_CLOSE_SESSION)

    def set_destination(self, destination, dropdown_destination=None):
        self.click(BookingLocators.INPUT_DESTINATION)

        destination_written = False

        # En Booking, el tap abre una pantalla distinta y el campo editable
        # suele ser un EditText enfocado, no el mismo elemento inicial.
        for locator in (
            BookingLocators.INPUT_DESTINATION_FOCUSED,
            BookingLocators.INPUT_DESTINATION_EDITTEXT,
            BookingLocators.INPUT_DESTINATION,
        ):
            if self.is_element_present(locator, timeout=4):
                self.type_text(locator, destination)
                destination_written = True
                break

        if not destination_written:
            raise AssertionError("No se pudo escribir el destino en Booking")

        suggestion_text = dropdown_destination or "Trending in Cartagena de Indias, Colombia"

        exact_suggestion_locators = [
            {
                "android": ("android uiautomator", f'new UiSelector().text("{suggestion_text}")'),
                "ios": ("accessibility id", suggestion_text),
            },
            {
                "android": ("android uiautomator", f'new UiSelector().textContains("{suggestion_text}")'),
                "ios": ("xpath", f'//*[contains(@name, "{suggestion_text}")]'),
            },
        ]

        for locator_dict in exact_suggestion_locators:
            if self.is_element_present(locator_dict, timeout=8):
                self.click(locator_dict)
                return

        if self.is_element_present(BookingLocators.DEFAULT_CITY_DESTINATION, timeout=8):
            self.click(BookingLocators.DEFAULT_CITY_DESTINATION)
            return

        fallback_selectors = [
            (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().textContains("{suggestion_text}")'),
            (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{suggestion_text}")'),
            (AppiumBy.XPATH, f'//*[contains(@text, "{suggestion_text}")]'),
            (AppiumBy.XPATH, f'//*[contains(@content-desc, "{suggestion_text}")]'),
        ]

        for strategy, value in fallback_selectors:
            elements = self.driver.find_elements(strategy, value)
            if elements:
                elements[0].click()
                return

        raise AssertionError(
            f"No se encontró ni se pudo tapear el destino sugerido: {suggestion_text}"
        )

    def _parse_booking_date(self, date_label):
        value = (date_label or "").strip()
        formats = (
            "%b %d %Y",
            "%B %d %Y",
            "%b %d, %Y",
            "%B %d, %Y",
        )

        for date_format in formats:
            try:
                return datetime.strptime(value, date_format)
            except ValueError:
                continue

        return None

    def _build_date_selectors(self, date_label):
        selectors = [
            (AppiumBy.ACCESSIBILITY_ID, date_label),
            (AppiumBy.XPATH, f'//*[@content-desc="{date_label}"]'),
            (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().description("{date_label}")'),
            (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{date_label}")'),
        ]

        parsed_date = self._parse_booking_date(date_label)
        if parsed_date:
            month_year = parsed_date.strftime("%B %Y")
            day = str(parsed_date.day)
            day_two_digits = parsed_date.strftime("%d")

            selectors.extend([
                (
                    AppiumBy.XPATH,
                    f'//*[@content-desc="{month_year}"]//android.widget.Button[contains(@content-desc,"{day}")]'
                ),
                (
                    AppiumBy.XPATH,
                    f'//*[@content-desc="{month_year}"]//android.widget.Button[@text="{day}" or @text="{day_two_digits}"]'
                ),
                (
                    AppiumBy.XPATH,
                    f'//android.widget.Button[@text="{day}" and ancestor::*[@content-desc="{month_year}"]]'
                ),
            ])

        return selectors

    def _open_date_picker(self):
        # En Booking el calendario suele quedar oculto tras el destino/ocupación.
        # El flujo normal requiere abrir el panel de fechas antes de tapear un día.
        if self.is_element_present(BookingLocators.DATE_PICKER_MONTH_TITLE, timeout=3):
            return

        # Intentamos abrir el calendario desde el botón visible del flujo actual.
        for locator in (
            BookingLocators.BTN_SELECT_DATE,
            BookingLocators.INPUT_DESTINATION,
        ):
            if self.is_element_present(locator, timeout=2):
                try:
                    self.click(locator)
                    break
                except Exception:
                    continue

        if self.is_element_present(BookingLocators.DATE_PICKER_MONTH_TITLE, timeout=4):
            return

        raise AssertionError("No se pudo abrir el selector de fechas de Booking")

    def _navigate_to_month(self, date_label):
        parsed_date = self._parse_booking_date(date_label)
        if parsed_date is None:
            return

        target_month_year = parsed_date.strftime("%B %Y")
        max_attempts = 12

        for _ in range(max_attempts):
            if self.is_element_present(
                {
                    "android": ("xpath", f'//*[@content-desc="{target_month_year}"]'),
                    "ios": ("xpath", f'//*[@name="{target_month_year}"]'),
                },
                timeout=2,
            ):
                return

            if self.is_element_present(BookingLocators.DATE_PICKER_NEXT_MONTH, timeout=2):
                self.click(BookingLocators.DATE_PICKER_NEXT_MONTH)
                continue

            break

        # Si no encontramos el mes, seguimos intentando tapear por visibilidad actual.
        return

    def _tap_date_cell(self, date_label):
        if not date_label:
            return

        self._open_date_picker()
        self._navigate_to_month(date_label)

        # Booking puede exponer la fecha por content-desc, texto o por jerarquía mes/día.
        candidate_selectors = self._build_date_selectors(date_label)

        for strategy, value in candidate_selectors:
            elements = self.driver.find_elements(strategy, value)
            if elements:
                elements[0].click()
                return

        # Último recurso: buscar cualquier botón visible que contenga el día.
        parsed_date = self._parse_booking_date(date_label)
        if parsed_date:
            day = str(parsed_date.day)
            fallback_selectors = [
                (AppiumBy.XPATH, f'//android.widget.Button[contains(@text, "{day}")]'),
                (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().textContains("{day}")'),
                (AppiumBy.XPATH, f'//*[@text="{day}"]'),
            ]

            for strategy, value in fallback_selectors:
                elements = self.driver.find_elements(strategy, value)
                if elements:
                    elements[0].click()
                    return

        raise AssertionError(f"No se encontró la fecha en calendario: {date_label}")

    def set_stay_dates(self, checkin_label, checkout_label):
        self._tap_date_cell(checkin_label)
        self._tap_date_cell(checkout_label)
        self.click(BookingLocators.BTN_SELECT_DATE)

    def _adjust_counter(self, default_value, target_value, increase_locator, decrease_locator):
        target = int(target_value)
        delta = target - int(default_value)

        if delta > 0:
            for _ in range(delta):
                self.click(increase_locator)
        elif delta < 0:
            for _ in range(abs(delta)):
                self.click(decrease_locator)

    def _select_child_ages(self, child_ages):
        if not child_ages:
            return

        normalized = str(child_ages).replace("|", ",").replace(";", ",")
        ages = [value.strip() for value in normalized.split(",") if value.strip()]

        for age in ages:
            self.click(BookingLocators.CHILD_AGE_DROPDOWN)
            selector = f'new UiSelector().text("{age}")'
            self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, selector).click()

    def set_occupancy(self, rooms, adults, children, child_ages=None):
        self.click(BookingLocators.INPUT_OCCUPANCY)

        self._adjust_counter(
            self.DEFAULT_ROOMS,
            rooms,
            BookingLocators.INCREASE_ROOMS,
            BookingLocators.DECREASE_ROOMS,
        )
        self._adjust_counter(
            self.DEFAULT_ADULTS,
            adults,
            BookingLocators.INCREASE_ADULTS,
            BookingLocators.DECREASE_ADULTS,
        )
        self._adjust_counter(
            self.DEFAULT_CHILDREN,
            children,
            BookingLocators.INCREASE_CHILDREN,
            BookingLocators.DECREASE_CHILDREN,
        )

        if int(children) > 0:
            self._select_child_ages(child_ages)

        self.click(BookingLocators.BTN_APPLY_OCCUPANCY)

    def tap_search(self):
        self.click(BookingLocators.BTN_SEARCH)

    def perform_search(self, destination, checkin, checkout, rooms, adults, children, child_ages=None, dropdown_destination=None):
        self.dismiss_initial_popups()
        self.set_destination(destination, dropdown_destination)
        self.set_stay_dates(checkin, checkout)
        self.set_occupancy(rooms, adults, children, child_ages)
        self.tap_search()
