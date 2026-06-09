from selenium import webdriver
from selenium.webdriver.common.by import By
import time
opt = webdriver.ChromeOptions()
opt.add_experimental_option("detach",True)
opt.add_argument("--start-maximized")

def test_svg():

    driver = webdriver.Chrome(options=opt)
    driver.implicitly_wait(5)

    driver.get("https://testautomationpractice.blogspot.com/")
    time.sleep(3)

    svg1=driver.find_element(By.XPATH,"//div[@class='svg-container']//*[local-name()='svg']//*[name()='circle']")
    print(svg1.get_attribute("fill"))

    svg2=driver.find_element(By.XPATH,"//div[@class='svg-container']//*[local-name()='svg']//*[name()='rect']")
    print(svg2.get_attribute("fill"))

    svg3=driver.find_element(By.XPATH,"//div[@class='svg-container']//*[local-name()='svg']//*[name()='polygon']")
    print(svg2.get_attribute("fill"))

    driver.quit()

