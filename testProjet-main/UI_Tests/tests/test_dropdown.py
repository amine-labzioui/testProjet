from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.common.by import By
import os
import time

# --- CONFIGURATION DU DRIVER ---
driver_path = r"C:\Users\PC\Desktop\edgedriver_win64\msedgedriver.exe"

if not os.path.exists(driver_path):
    raise Exception(f"EdgeDriver non trouvé ! Vérifie le chemin : {driver_path}")

options = EdgeOptions()
options.add_argument("--start-maximized")
# options.add_argument("--headless=new")  # décommente pour exécution sans ouvrir Edge

service = EdgeService(executable_path=driver_path)
driver = webdriver.Edge(service=service, options=options)

try:
    # --- OUVERTURE DE LA PAGE ---
    driver.get("https://formy-project.herokuapp.com/dropdown")
    time.sleep(2)  # laisse la page charger

    # --- INTERACTION AVEC LE DROPDOWN ---
    dropdown = driver.find_element(By.ID, "dropdownMenuButton")
    dropdown.click()
    time.sleep(1)
    driver.find_element(By.LINK_TEXT, "Checkbox").click()
    time.sleep(1)

    # --- VERIFICATION ---
    if "checkbox" in driver.current_url:
        print("✅ Test réussi : Page Checkbox ouverte via Dropdown.")
    else:
        print("❌ Test échoué : URL inattendue :", driver.current_url)

finally:
    driver.quit()
