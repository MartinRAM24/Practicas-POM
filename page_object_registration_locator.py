import selenium
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class LoginPageAround:
    # El localizador del campo Correo electrónico
    email_field = (By.ID, 'email')
    # El localizador del campo Contraseña
    password_field = (By.ID, 'password')
    # El localizador del botón Iniciar sesión
    sign_in_button = (By.CLASS_NAME, 'auth-form__button')
    # Agrega aquí un localizador para el botón Registrarse
    registration_button = (By.CLASS_NAME, 'header__auth-link')

    # El constructor de clase
    def __init__(self, driver):
        self.driver = driver

    # El método comprueba si se puede hacer clic en el botón Iniciar sesión
    def check_sign_in_is_enabled(self):
        return self.driver.find_element(*self.sign_in_button).is_enabled()

    # El método hace clic en el botón Iniciar sesión
    def click_sign_in_button(self):
        self.driver.find_element(*self.sign_in_button).click()

    # El método hace clic en el botón Registrarse
    def click_registration_button(self):
        self.driver.find_element(*self.registration_button).click()

    # El método valida el texto en el botón Registrarse
    def check_text_registration_button(self):
        registration_button_text = self.driver.find_element(*self.registration_button).text
        assert registration_button_text == 'Registrarse', f'El texto del botón no coincide con "registrarse"'

    def wait_for_load_home_page(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.email_field))

class TestButton:
    driver= None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.get('https://around-v1.nm.tripleten-services.com/signin?lng=es')
        cls.home_page = LoginPageAround(cls.driver)

    def test_buttons(self):
        self.home_page.wait_for_load_home_page()
        self.home_page.check_sign_in_is_enabled()
        self.home_page.check_text_registration_button()
        self.home_page.click_sign_in_button()
        self.home_page.click_registration_button()


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()