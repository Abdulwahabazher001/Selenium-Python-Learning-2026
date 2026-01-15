import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import os

# --- DRIVER SETUP FIXTURE ---
@pytest.fixture()
def setup_teardown(request):
    # Setup
    edge_options = Options()
    edge_options.add_argument("--log-level=3")
    
    # Path (Un laptop path)
    driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
    service_obj = Service(driver_path)
    
    driver = webdriver.Edge(service=service_obj, options=edge_options)
    driver.maximize_window()
    
    # Return driver to test
    yield driver 
    
    # Teardown
    driver.quit()

# --- SCREENSHOT ON FAILURE HOOK (The Magic) ---
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
    Test Fail aana, Screenshot eduthu HTML Report la vaikkum function.
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        # Fail aanal mattum ulla pogum
        if (report.skipped and xfail) or (report.failed and not xfail):
            # Driver-a 'setup_teardown' fixture kitta irundhu edukkurom
            driver = item.funcargs.get('setup_teardown') 
            if driver:
                # Screenshot Name formatting
                file_name = report.nodeid.replace("::", "_") + ".png"
                _capture_screenshot(driver, file_name)
                
                if file_name:
                    # Report la image add panrom
                    html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                           'onclick="window.open(this.src)" align="right"/></div>' % file_name
                    extra.append(pytest_html.extras.html(html))
        report.extra = extra

def _capture_screenshot(driver, name):
    driver.save_screenshot(name)