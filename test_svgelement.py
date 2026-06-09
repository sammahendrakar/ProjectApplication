from selenium import webdriver
from selenium.webdriver.common.by import By
import time

opt=webdriver.ChromeOptions()
opt.add_experimental_option("detach",True)

def test_svgWebElements():
    driver=webdriver.Chrome(options=opt)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()
    driver.implicitly_wait(10)
    time.sleep(3)

    driver.find_element(By.NAME,"username").send_keys("Admin")
    driver.find_element(By.NAME,"password").send_keys("admin123")
    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    time.sleep(3)

    #driver.find_element(By.XPATH,'//button[@title="Assign Leave"]//*[name()="svg"]').click()
    driver.find_element(By.XPATH,'//button[@title="Leave List"]//*[local-name()="svg"]').click()
    time.sleep(3)


    

    driver.quit()
