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
# options.add_argument("--headless=new")  # mode headless si tu veux

service = EdgeService(executable_path=driver_path)
driver = webdriver.Edge(service=service, options=options)

try:
    # --- OUVERTURE DE LA PAGE ---
    driver.get("https://formy-project.herokuapp.com/radiobutton")
    time.sleep(2)  # laisse la page charger

    # --- CLIC SUR LE BOUTON RADIO ---
    radio = driver.find_element(By.ID, "radio-button-1")
    radio.click()
    time.sleep(1)

    # --- VERIFICATION ---
    if radio.is_selected():
        print("✅ Test réussi : Radio button sélectionné.")
    else:
        print("❌ Test échoué : Radio button non sélectionné.")

finally:
    driver.quit()
