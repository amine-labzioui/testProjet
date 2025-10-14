import os
import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions

@pytest.fixture(scope="session")
def driver():
    # chemin complet vers msedgedriver.exe
    driver_path = r"C:\Users\PC\Desktop\edgedriver_win64\msedgedriver.exe"
    
    if not os.path.exists(driver_path):
        raise Exception(f"EdgeDriver non trouvé ! Vérifie le chemin : {driver_path}")
    
    options = EdgeOptions()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")  # mode headless si tu veux
    service = EdgeService(executable_path=driver_path)
    
    driver = webdriver.Edge(service=service, options=options)
    yield driver
    driver.quit()
