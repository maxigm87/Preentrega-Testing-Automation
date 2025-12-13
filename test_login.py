from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.saucedemo.com/")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    assert "inventory.html" in driver.current_url, "No se redirigió a la página de inventario"
    print("Inicio de sesión exitoso y redirigido a la página de inventario.")

except Exception as e:  
     print(f"Error en test_login: {e}")
     raise

finally:
    driver.quit()