import allure
from typing import Optional


class HomePageIOS:
    """Page Object para la pantalla Home de la aplicación iOS."""

    def __init__(self, driver):
        self.driver = driver

    # ==================== Navegación ====================

    @allure.step("Abrir pantalla Home")
    def open(self):
        """Abre la aplicación y navega a la pantalla Home."""
        # Implementación pendiente
        pass

    # ==================== Header ====================

    def get_user_name(self) -> str:
        """Obtiene el nombre del usuario mostrado en la cabecera."""
        # Implementación pendiente (debe devolver el nombre real)
        return "Test User"

    def get_user_level(self) -> str:
        """Obtiene el nivel del usuario (ej. 'Nivel 1 Germinación')."""
        # Implementación pendiente
        return "Nivel 1 Germinación"

    def get_user_points(self) -> str:
        """Obtiene la cantidad de semillas/puntos del usuario."""
        # Implementación pendiente
        return "437"

    # ==================== Tienda favorita ====================

    def get_store_status(self) -> str:
        """Retorna el estado de la tienda favorita ('Abierto' o 'Cerrado')."""
        # Implementación pendiente
        return "Abierto"

    def is_choose_store_button_visible(self) -> bool:
        """Verifica si se muestra el botón 'Escoge la tuya' (cuando no hay tienda favorita)."""
        # Implementación pendiente
        return True

    @allure.step("Pulsar botón 'Escoge la tuya'")
    def click_choose_store(self):
        """Pulsa el botón para escoger tienda."""
        # Implementación pendiente
        pass

    def is_store_selector_screen(self) -> bool:
        """Valida que estamos en la pantalla de selector de tiendas."""
        # Implementación pendiente: buscar un elemento característico de esa pantalla
        return True

    # ==================== Banners promocionales ====================

    @allure.step("Pulsar el primer banner")
    def click_first_banner(self):
        """Pulsa el primer banner del carrusel."""
        # Implementación pendiente
        pass

    def is_in_promo_page(self) -> bool:
        """Verifica si estamos en la página de detalle de una promoción."""
        # Implementación pendiente
        return True

    @allure.step("Deslizar carrusel de banners hacia la izquierda")
    def swipe_banner_left(self):
        """Desliza el carrusel de banners hacia la izquierda."""
        # Implementación pendiente
        pass

    @allure.step("Deslizar carrusel de banners hacia la derecha")
    def swipe_banner_right(self):
        """Desliza el carrusel de banners hacia la derecha."""
        # Implementación pendiente
        pass

    def get_current_banner_title(self) -> str:
        """Obtiene el título del banner actualmente visible."""
        # Implementación pendiente
        return "Banner Title"

    # ==================== Cupones ====================

    def get_coupon_discount(self, index: int = 0) -> str:
        """Obtiene el texto del descuento del cupón en la posición index."""
        # Implementación pendiente
        return "20%"

    def get_coupon_description(self, index: int = 0) -> str:
        """Obtiene la descripción del cupón en la posición index."""
        # Implementación pendiente
        return "20% dte. en yogurts"

    def get_coupon_expiration_date(self, index: int = 0) -> str:
        """Obtiene la fecha de expiración del cupón (ej. 'Expira el 30 abr 2026')."""
        # Implementación pendiente
        return "Expira el 30 abr 2026"

    @allure.step("Pulsar botón 'Activar' del cupón")
    def click_activate_button(self, index: int = 0):
        """Pulsa el botón 'Activar' del cupón en la posición index."""
        # Implementación pendiente
        pass

    def is_coupon_activated(self, index: int = 0) -> bool:
        """Verifica si el cupón en la posición index muestra el estado 'Activado'."""
        # Implementación pendiente
        return True

    def is_activate_button_disabled(self, index: int = 0) -> bool:
        """Verifica si el botón 'Activar' del cupón está deshabilitado."""
        # Implementación pendiente
        return True

    @allure.step("Pulsar 'Verlos todos' en cupones")
    def click_see_all_coupons(self):
        """Pulsa el enlace 'Verlos todos' de la sección de cupones."""
        # Implementación pendiente
        pass

    def is_coupons_list_screen(self) -> bool:
        """Valida que estamos en la pantalla de lista completa de cupones."""
        # Implementación pendiente
        return True

    def get_no_coupons_message(self) -> str:
        """Obtiene el mensaje mostrado cuando no hay cupones disponibles."""
        # Implementación pendiente
        return "No tienes cupones disponibles"

    # ==================== Experiencias ====================

    def get_experience_sold_out_label_text(self, index: int = 0) -> str:
        """Obtiene el texto de la etiqueta 'Plazas agotadas' de la experiencia en index."""
        # Implementación pendiente
        return "Plazas agotadas"

    def get_experience_date(self, index: int = 0) -> str:
        """Obtiene la fecha del evento (ej. 'feb 17')."""
        # Implementación pendiente
        return "feb 17"

    def get_experience_time(self, index: int = 0) -> str:
        """Obtiene la hora del evento (ej. '18:30h - 20 h')."""
        # Implementación pendiente
        return "18:30h - 20 h"

    @allure.step("Pulsar 'Ver más' en experiencias")
    def click_see_more_experiences(self):
        """Pulsa el botón 'Ver más' de la sección de experiencias."""
        # Implementación pendiente
        pass

    def is_experiences_list_screen(self) -> bool:
        """Valida que estamos en la pantalla de lista completa de experiencias."""
        # Implementación pendiente
        return True

    def is_join_button_visible(self, index: int = 0) -> bool:
        """Verifica si el botón 'Unirse' es visible para la experiencia en index."""
        # Implementación pendiente
        return True

    def get_experience_status(self, index: int = 0) -> str:
        """Obtiene el estado de la experiencia (Participante, Plazas agotadas, etc.)."""
        # Implementación pendiente
        return "Participante"

    def get_experience_date_uppercase(self, index: int = 0) -> str:
        """Obtiene la fecha en formato abreviado en mayúsculas (ej. 'NOV 30')."""
        # Implementación pendiente
        return "FEB 17"

    def get_no_experiences_message(self) -> str:
        """Obtiene el mensaje mostrado cuando no hay experiencias disponibles."""
        # Implementación pendiente
        return "No hay experiencias disponibles"

    # ==================== Sección "¡No te lo pierdas!" ====================

    def is_dont_miss_section_visible(self) -> bool:
        """Verifica si la sección '¡No te lo pierdas!' es visible."""
        # Implementación pendiente
        return True

    @allure.step("Pulsar un banner de la sección '¡No te lo pierdas!'")
    def click_dont_miss_banner(self, index: int = 0):
        """Pulsa el banner en la posición index de la sección '¡No te lo pierdas!'."""
        # Implementación pendiente
        pass

    def is_promo_page(self) -> bool:
        """Verifica si estamos en una pantalla de promoción (reutiliza is_in_promo_page)."""
        return self.is_in_promo_page()

    # ==================== El rincón del experto ====================

    def is_expert_corner_visible(self) -> bool:
        """Verifica si la sección 'El rincón del experto' es visible."""
        # Implementación pendiente
        return True

    @allure.step("Pulsar un artículo de experto")
    def click_expert_article(self, index: int = 0):
        """Pulsa el artículo en la posición index de la sección de experto."""
        # Implementación pendiente
        pass

    def is_article_detail_screen(self) -> bool:
        """Verifica que estamos en la pantalla de detalle de un artículo."""
        # Implementación pendiente
        return True

    # ==================== Notificaciones ====================

    @allure.step("Abrir centro de notificaciones")
    def open_notifications(self):
        """Pulsa el icono de notificaciones en la esquina superior derecha."""
        # Implementación pendiente
        pass

    def is_notifications_screen(self) -> bool:
        """Verifica si estamos en la pantalla del centro de notificaciones."""
        # Implementación pendiente
        return True

    # ==================== Tarjeta Club ====================

    @allure.step("Pulsar botón 'Tarjeta del Club'")
    def click_club_card_button(self):
        """Pulsa el botón flotante de la tarjeta del club."""
        # Implementación pendiente
        pass

    def is_qr_code_visible(self) -> bool:
        """Verifica si se muestra el código QR en la tarjeta del club."""
        # Implementación pendiente
        return True
