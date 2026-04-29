import allure
import pytest
import pytest
import re
from config.driver_factory import create_driver
from pages.ios.home_page import HomePageIOS


@pytest.fixture
def driver():
    driver = create_driver("ios")
    yield driver
    driver.quit()


# ==================== Header ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Header")
def test_user_name_displayed(driver):
    """ID 11: Verificar que muestra el nombre del usuario correcto."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Obtener nombre de usuario de la cabecera"):
        user_name = home.get_user_name()
    with allure.step("Validar que el nombre no está vacío"):
        assert user_name, "El nombre de usuario no se muestra"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Header")
def test_user_level_and_points(driver):
    """ID 12: Verificar tarjeta de Nivel y Puntos."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Obtener nivel del usuario"):
        level = home.get_user_level()
    with allure.step("Obtener puntos (semillas) del usuario"):
        points = home.get_user_points()
    with allure.step("Validar que nivel y puntos se muestran"):
        assert level, "El nivel no se muestra"
        assert points, "Los puntos no se muestran"


# ==================== Store ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Store")
def test_favorite_store_status(driver):
    """ID 13: Verificar estado de la tienda favorita."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Obtener estado de la tienda favorita"):
        status = home.get_store_status()
    with allure.step("Validar que el estado es 'Abierto' o 'Cerrado'"):
        assert status in ["Abierto", "Cerrado"], f"Estado inesperado: {status}"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Store")
def test_no_favorite_store(driver):
    """ID 25: Verificar estado cuando no hay tienda favorita configurada."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Verificar que se muestra el botón 'Escoge la tuya'"):
        assert home.is_choose_store_button_visible(), "No se muestra el botón para elegir tienda"
    with allure.step("Pulsar el botón 'Escoge la tuya'"):
        home.click_choose_store()
    with allure.step("Validar que se navega al selector de tiendas"):
        # Asumimos que el selector de tiendas tiene algún identificador único.
        # Puede ser una pantalla con un título o un elemento específico.
        assert home.is_store_selector_screen(), "No se navegó al selector de tiendas"


# ==================== Banners ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Banners")
def test_banner_carousel_swipe(driver):
    """ID 15: Verificar carrusel de banners (deslizamiento horizontal)."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Obtener título del primer banner visible"):
        first_title = home.get_current_banner_title()
    with allure.step("Deslizar carrusel hacia la izquierda"):
        home.swipe_banner_left()
    with allure.step("Obtener título después del deslizamiento"):
        second_title = home.get_current_banner_title()
    with allure.step("Validar que el banner cambió"):
        assert first_title != second_title, "El carrusel no se deslizó correctamente"
    with allure.step("Deslizar hacia la derecha para volver al original"):
        home.swipe_banner_right()
    with allure.step("Validar que se recuperó el banner inicial"):
        assert home.get_current_banner_title() == first_title, "No se pudo volver al banner original"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Banners")
def test_banner_navigation(driver):
    """ID 16: Verificar redirección al hacer clic en un banner."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Pulsar sobre el primer banner promocional"):
        home.click_first_banner()
    with allure.step("Validar que se navega a la pantalla de detalle"):
        assert home.is_in_promo_page(), "No se redirigió a la página de la oferta"


# ==================== Coupons ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Coupons")
def test_coupons_display(driver):
    """ID 17: Verificar visualización de cupones."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Obtener datos del primer cupón"):
        discount = home.get_coupon_discount()
        description = home.get_coupon_description()
        expiration = home.get_coupon_expiration_date()
    with allure.step("Validar que todos los campos están presentes"):
        assert discount, "El descuento no se muestra"
        assert description, "La descripción no se muestra"
        assert expiration, "La fecha de expiración no se muestra"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Coupons")
def test_activate_coupon(driver):
    """ID 18: Activar un cupón y verificar cambio de estado."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Pulsar botón Activar en el primer cupón"):
        home.click_activate_button()
    with allure.step("Verificar que el cupón ahora muestra 'Activado'"):
        assert home.is_coupon_activated(), "El cupón no se marcó como activado"
        assert home.is_activate_button_disabled(), "El botón Activar sigue habilitado"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Coupons")
def test_coupon_expiration_format(driver):
    """ID 19: Validar formato de fecha de expiración."""
    home = HomePageIOS(driver)
    home.open()
    expiration_text = home.get_coupon_expiration_date()
    pattern = r"^Expira el \d{1,2} [a-z]{3} \d{4}$"
    assert re.match(pattern, expiration_text), f"Formato incorrecto: {expiration_text}"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Coupons")
def test_see_all_coupons(driver):
    """ID 20: Botón 'Verlos todos' navega al listado completo."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Pulsar el enlace 'Verlos todos'"):
        home.click_see_all_coupons()
    with allure.step("Validar que se abre la pantalla de lista de cupones"):
        assert home.is_coupons_list_screen(), "No se navegó al listado completo"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Coupons")
def test_coupon_activated_state(driver):
    """ID 135: Verificar estado visual 'Activado' en cupón ya activado."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Validar que el cupón activado muestra 'Activado'"):
        assert home.is_coupon_activated(), "El cupón no muestra estado 'Activado'"
    with allure.step("Validar que el botón de activación no está disponible"):
        assert home.is_activate_button_disabled(), "El botón Activar sigue siendo clickeable"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Coupons")
def test_no_coupons(driver):
    """ID 136: Estado cuando no hay cupones disponibles."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Obtener mensaje de cupones vacíos"):
        message = home.get_no_coupons_message()
    with allure.step("Validar que se muestra un mensaje indicativo"):
        assert message, "No se muestra mensaje cuando no hay cupones"


# ==================== Experiences ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Experiences")
def test_experience_sold_out_label(driver):
    """ID 21 y 139: Verificar etiqueta 'Plazas agotadas' en experiencias."""
    home = HomePageIOS(driver)
    home.open()
    label = home.get_experience_sold_out_label_text()
    assert label == "Plazas agotadas", "No se muestra la etiqueta correcta"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Experiences")
def test_experience_datetime_display(driver):
    """ID 22: Verificar fecha y hora de un evento."""
    home = HomePageIOS(driver)
    home.open()
    date = home.get_experience_date()
    time = home.get_experience_time()
    assert date, "Fecha no visible"
    assert time, "Hora no visible"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Experiences")
def test_see_more_experiences(driver):
    """ID 28: Botón 'Ver más' en Experiencias."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Pulsar botón 'Ver más' en la sección Experiencias"):
        home.click_see_more_experiences()
    with allure.step("Validar que se navega al listado completo de experiencias"):
        assert home.is_experiences_list_screen(), "No se navegó al listado"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Experiences")
def test_experience_join_button(driver):
    """ID 137: Verificar estado 'Unirse' en experiencia disponible."""
    home = HomePageIOS(driver)
    home.open()
    assert home.is_join_button_visible(), "No se muestra el botón 'Unirse' para experiencia disponible"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Experiences")
def test_experience_participant_status(driver):
    """ID 138: Verificar estado 'Participante' en experiencia inscrita."""
    home = HomePageIOS(driver)
    home.open()
    status = home.get_experience_status()
    assert status == "Participante", f"El estado esperado es 'Participante', pero es {status}"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Experiences")
def test_experience_date_uppercase_format(driver):
    """ID 140: Verificar formato visual de fecha abreviada en mayúsculas."""
    home = HomePageIOS(driver)
    home.open()
    date = home.get_experience_date_uppercase()
    # Ejemplo: "NOV 30"
    pattern = r"^[A-Z]{3} \d{1,2}$"
    assert re.match(pattern, date), f"Formato de fecha incorrecto: {date}"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Experiences")
def test_no_experiences(driver):
    """ID 141: Estado cuando no hay experiencias disponibles."""
    home = HomePageIOS(driver)
    home.open()
    message = home.get_no_experiences_message()
    assert message, "No se muestra mensaje cuando no hay experiencias"


# ==================== Notifications ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Notifications")
def test_open_notifications(driver):
    """ID 24: Acceso a notificaciones desde icono superior."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Pulsar icono de notificaciones"):
        home.open_notifications()
    with allure.step("Validar que se abre el centro de notificaciones"):
        assert home.is_notifications_screen(), "No se abrió el centro de notificaciones"


# ==================== Additional Sections ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Promotions")
def test_dont_miss_section_visibility(driver):
    """ID 26: Verificar sección '¡No te lo pierdas!'."""
    home = HomePageIOS(driver)
    home.open()
    assert home.is_dont_miss_section_visible(), "La sección '¡No te lo pierdas!' no es visible"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Promotions")
def test_dont_miss_banner_navigation(driver):
    """ID 27: Redirección desde banner en '¡No te lo pierdas!'."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Pulsar un banner de la sección"):
        home.click_dont_miss_banner()
    with allure.step("Validar que se navega al detalle de la promoción"):
        assert home.is_promo_page(), "No se navegó a la pantalla de detalle"


@pytest.mark.home
@allure.feature("Home")
@allure.story("Expert Corner")
def test_expert_corner(driver):
    """ID 29: Verificar sección 'El rincón del experto'."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home y desplazarse hasta la sección"):
        home.open()
        # Asumimos que la página tiene scroll, el método puede hacer scroll si es necesario
    with allure.step("Verificar que la sección es visible"):
        assert home.is_expert_corner_visible(), "La sección 'El rincón del experto' no es visible"
    with allure.step("Pulsar un artículo de experto"):
        home.click_expert_article()
    with allure.step("Validar que se navega al detalle del artículo"):
        assert home.is_article_detail_screen(), "No se navegó al detalle del artículo"


# ==================== Club Card ====================


@pytest.mark.home
@allure.feature("Home")
@allure.story("Club Card")
def test_club_card_qr(driver):
    """ID 30: Verificar que al seleccionar 'Tarjeta Club' se muestra código QR."""
    home = HomePageIOS(driver)
    with allure.step("Abrir Home"):
        home.open()
    with allure.step("Pulsar botón flotante 'Tarjeta del Club'"):
        home.click_club_card_button()
    with allure.step("Validar que se muestra la tarjeta con código QR"):
        assert home.is_qr_code_visible(), "No se muestra el código QR en la tarjeta"
