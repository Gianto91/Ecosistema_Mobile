Feature: Busqueda de hospedaje en Booking

  @booking @smoke @hoja_BookingData
  Scenario Outline: Buscar estadia por destino, fechas y ocupacion
    Given cargo la data del excel con ID "<ID>"
    Given que abro la aplicación "TheApp"
    When realizo la busqueda en booking desde el excel
    Then la busqueda de booking es ejecutada

    Examples: DATA
      | ID  |
      | B01 |
