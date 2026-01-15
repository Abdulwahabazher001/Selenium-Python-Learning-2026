import pytest
from pageObjects.GooglePage import GooglePage # Namma create panna file import panrom
import time

def test_google_search_pom(setup_teardown):
    driver = setup_teardown
    
    driver.get("https://www.google.com")
    
    # --- POM Magic Starts ---
    # Object Create panrom
    google_home = GooglePage(driver)
    
    # Direct-a Action panrom (Locator pathi kavalai illa)
    google_home.do_search("Selenium Python")
    
    # --- Validation ---
    print("Title is:", driver.title)
    # Ippo Pass aagra maari podu, Report Green aagudha nu papom
    assert "Google" in driver.title 
    
    time.sleep(2)