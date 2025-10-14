from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.common.by import By
import time
import os

# --- CONFIGURATION DU DRIVER ---
driver_path = r"C:\Users\PC\Desktop\edgedriver_win64\msedgedriver.exe"

if not os.path.exists(driver_path):
    raise Exception(f"EdgeDriver non trouvé ! Vérifie le chemin : {driver_path}")

options = EdgeOptions()
options.add_argument("--start-maximized")  # ouvre Edge en mode maximisé
# options.add_argument("--headless=new")  # décommenter si tu veux sans ouvrir de fenêtre

service = EdgeService(executable_path=driver_path)
driver = webdriver.Edge(service=service, options=options)

try:
    # --- OUVERTURE DE LA PAGE ---
    driver.get("https://formy-project.herokuapp.com/form")
    time.sleep(2)  # laisse la page charger

    # --- REMPLISSAGE DU FORMULAIRE ---
    driver.find_element(By.ID, "first-name").send_keys("John")
    driver.find_element(By.ID, "last-name").send_keys("Doe")
    driver.find_element(By.ID, "job-title").send_keys("QA Engineer")

    # Radio button et checkbox
    driver.find_element(By.CSS_SELECTOR, "input[value='radio-button-2']").click()
    driver.find_element(By.ID, "checkbox-1").click()

    # Dropdown
    dropdown = driver.find_element(By.ID, "select-menu")
    for option in dropdown.find_elements(By.TAG_NAME, "option"):
        if option.text.strip() == "5-9":
            option.click()
            break

    # Date picker
    datepicker = driver.find_element(By.ID, "datepicker")
    datepicker.clear()
    datepicker.send_keys("10/13/2025")

    # Submit
    driver.find_element(By.LINK_TEXT, "Submit").click()
    time.sleep(2)

    # --- VERIFICATION DU MESSAGE DE SUCCÈS ---
    try:
        message = driver.find_element(By.CLASS_NAME, "alert").text
    except:
        message = driver.find_element(By.CLASS_NAME, "alert-success").text

    if "The form was successfully submitted!" in message:
        print("✅ Test réussi ! Formulaire soumis avec succès.")
    else:
        print("❌ Test échoué ! Message inattendu :", message)

finally:
    driver.quit()
