Feature: Login en The App

  @login @smoke 
  Scenario Outline: Abrir Login
    Given cargo la data del excel con ID "<ID>"
    Given que abro la aplicación "TheApp"
    When ingreso username y password desde el excel
    Then el reporte debe mostrar los datos enviados

    Examples: DATA
      | ID    |
      | 02 |

  @loginFallido @smoke 
  Scenario Outline: Login Fallido
    Given cargo la data del excel con ID "<ID>"
    Given que abro la aplicación "TheApp"
    When ingreso username y password desde el excel
    Then muestra un mensaje de error "Invalid login credentials, please try again"

    Examples: DATA
      | ID    |
      | 03 |
