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
# options.add_argument("--headless=new")  # décommente pour exécution sans fenêtre

service = EdgeService(executable_path=driver_path)
driver = webdriver.Edge(service=service, options=options)

try:
    # --- OUVERTURE DE LA PAGE ---
    driver.get("https://formy-project.herokuapp.com/switch-window")
    time.sleep(2)  # laisse la page charger

    # --- CLIC SUR LE BOUTON ALERT ---
    try:
        driver.find_element(By.ID, "alert-button").click()
    except:
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for b in buttons:
            if 'alert' in b.text.lower():
                b.click()
                break
    time.sleep(1)

    # --- VERIFICATION DE L'ALERTE ---
    try:
        alert = driver.switch_to.alert
        alert_text = alert.text
        alert.accept()
        print(f"✅ Test réussi : Alerte détectée et acceptée. Texte alerte : '{alert_text}'")
    except:
        print("❌ Test échoué : Aucune alerte détectée.")

finally:
    driver.quit()
