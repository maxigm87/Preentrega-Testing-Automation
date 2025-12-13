from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.saucedemo.com/")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    
    assert driver.title == "Swag Labs", "El título de la página no es correcto"
    print("Título de la página verificado correctamente")

    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) > 0, "No se encontraron productos en la página de inventario"
    print(f"Se encontraron {len(products)} productos en la página de inventario")

    menu_hamburger = wait.until(EC.presence_of_element_located((By.ID, "menu_button_container")))
    assert menu_hamburger.is_displayed(), "El menú hamburguesa no está presente"
    print("El menú hamburguesa está presente")

    shopping_cart = wait.until(EC.presence_of_element_located((By.ID, "shopping_cart_container")))
    assert shopping_cart.is_displayed(), "El carrito de compras no está presente"
    print("El carrito de compras está presente")

    filtro = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "product_sort_container")))
    assert filtro.is_displayed(), "El carrito de compras no está presente"
    print("El filtro está presente")

except Exception as e:  
     print(f"Error en test_inventory: {e}")
     raise

finally:
    driver.quit()