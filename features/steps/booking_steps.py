from behave import when, then
from framework.core.logger import get_logger

logger = get_logger(__name__)


@when('realizo la busqueda en booking desde el excel')
def step_when_search_booking(context):
    assert context.current_data is not None, "No hay data cargada para el escenario"

    destination = str(context.current_data.get("Destino", "")).strip()
    checkin = str(context.current_data.get("Checkin", "")).strip()
    checkout = str(context.current_data.get("Checkout", "")).strip()
    rooms = int(context.current_data.get("Rooms", 1))
    adults = int(context.current_data.get("Adultos", 2))
    children = int(context.current_data.get("Ninos", 0))
    child_ages = str(context.current_data.get("Edad_Ninos", "")).strip()
    dropdown_destination = str(context.current_data.get("DropDown_Destino", "")).strip()

    assert destination, "La columna 'Destino' es obligatoria"
    assert checkin, "La columna 'Checkin' es obligatoria"
    assert checkout, "La columna 'Checkout' es obligatoria"

    logger.info(
        "Booking Search -> destino=%s, checkin=%s, checkout=%s, rooms=%s, adultos=%s, ninos=%s",
        destination,
        checkin,
        checkout,
        rooms,
        adults,
        children,
    )

    context.booking_page.perform_search(
        destination=destination,
        checkin=checkin,
        checkout=checkout,
        rooms=rooms,
        adults=adults,
        children=children,
        child_ages=child_ages,
        dropdown_destination=dropdown_destination or None,
    )

    context.booking_search_submitted = True


@then('la busqueda de booking es ejecutada')
def step_then_booking_search_submitted(context):
    assert getattr(context, "booking_search_submitted", False), (
        "No se llegó a ejecutar el tap sobre el botón de búsqueda"
    )
    logger.info("La búsqueda de booking fue enviada")
