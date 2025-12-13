from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # --- ABRIR PÁGINA Y LOGIN ---
    driver.get("https://www.saucedemo.com/")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # --- ESPERAR LA PÁGINA DE PRODUCTOS ---
    wait.until(EC.url_contains("inventory.html"))

    # --- OBTENER NOMBRE DEL PRIMER PRODUCTO ---
    primer_producto = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item")))
    nombre_producto = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text.strip()

    # --- AGREGAR EL PRODUCTO AL CARRITO ---
    boton_agregar = primer_producto.find_element(By.TAG_NAME, "button")
    boton_agregar.click()

    # --- ESPERAR Y VERIFICAR EL BADGE DEL CARRITO ---
    carrito_badge = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    carrito = carrito_badge.text.strip()
    assert carrito == "1", f"Se esperaba 1 producto en el carrito, pero hay {carrito}"
    print("Producto añadido al carrito correctamente.")

    # --- NAVEGAR AL CARRITO ---
    carrito_icono = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
    carrito_icono.click()
    wait.until(EC.url_contains("cart.html"))

    # --- VERIFICAR QUE EL PRODUCTO APAREZCA EN EL CARRITO ---
    producto_en_carrito = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name"))).text.strip()
    assert producto_en_carrito == nombre_producto, f"El producto en el carrito ('{producto_en_carrito}') no coincide con el agregado ('{nombre_producto}')"
    print("El producto aparece correctamente en el carrito.")

except Exception as e:
    print(f"Error en test_carrito: {e}")
    raise

finally:
    driver.quit()
