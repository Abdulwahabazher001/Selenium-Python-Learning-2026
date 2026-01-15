import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.options import Options

# --- LOGS மறைக்க இந்த செட்டிங்ஸ் போடு ---
edge_options = Options()
edge_options.add_argument("--log-level=3")  # 3னா வெறும் Fatal Error மட்டும் காட்டு
edge_options.add_experimental_option('excludeSwitches', ['enable-logging']) # தேவையில்லாத லாக்ஸ் வேணாம்
# ----------------------------------------

driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)
driver = webdriver.Edge(service=service_obj, options=edge_options)

driver.maximize_window()

# --- IMPLICIT WAIT (Global) ---
driver.implicitly_wait(10) 

try:
    # 2. Open URL
    print("Opening website...")
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

    # 3. Click Start Button
    # Implicit wait irukradhala, button load aaga late aanalum 10s wait pannum.
    driver.find_element(By.XPATH, "//div[@id='start']/button").click()
    print("Start button clicked. Loading start aayiduchu...")

    # 4. EXPLICIT WAIT (Specific for Loading)
    # Implicit wait inga work aagadhu, yenna element already HTML la iruku aana "Hidden" ah iruku.
    # So, adhu "Visible" aagra varaikum Explicit wait vachu wait panrom.
    print("Waiting for text to appear...")
    
    wait = WebDriverWait(driver, 10) # 15 seconds max wait
    finish_element = wait.until(EC.visibility_of_element_located((By.ID, "finish")))

    # 5. Print Result
    print(f"Success! Text retrieved: {finish_element.text}")

except Exception as e:
    print(f"Error nadanthuruchu: {e}")

finally:
    # 6. Close Browser
    # Konjam neram output paaka 5 sec sleep potruken (Optional)
    time.sleep(5) 
    driver.quit()
    print("Browser closed.")