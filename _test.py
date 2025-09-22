from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

class LoginPageArround:
    email_field = (By.ID, 'email')
    password_field = (By.ID, 'password')

    def __init__(self, driver):
        self.driver = driver

    def set_email(self, email):
        self.driver.find_element(*self.email_field).send_keys(email)

    def set_password(self, password):
        self.driver.find_element(*self.password_field).send_keys(password)

    def check_email_value(self, email):
        actual_value = self.driver.find_element(*self.email_field).get_property("value")
        expected_value = email
        assert actual_value == expected_value, f'Valor esperado de Correo electrónico: "{expected_value}", valor actual: "{actual_value}"'

    def check_password_value(self, password):
        actual_value = self.driver.find_element(*self.password_field).get_property("value")
        expected_value = password
        assert actual_value == expected_value, f'Valor esperado de Contraseña: "{expected_value}", valor actual: "{actual_value}"'

    def wait_for_load_home_page(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.email_field))

class TestPassword:
    driver= None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.get('https://around-v1.nm.tripleten-services.com/signin?lng=es')
        cls.home_page = LoginPageArround(cls.driver)

    def test_email_and_password(self):
        self.home_page.wait_for_load_home_page()
        self.home_page.set_email('ketzaypayola@gmail.com')
        self.home_page.set_password('Mar241198')
        self.home_page.check_email_value('ketzaypayola@gmail.com')
        self.home_page.check_password_value('Mar241198')

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()