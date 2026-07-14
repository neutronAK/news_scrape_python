from datetime import datetime
import os
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd


class ScrapeMod:
    def __init__(self, input_data):
        self.input_data = input_data

    def scrape(self):
        options  = Options()
        options.add_argument(self.input_data["options"])

        now = datetime.now().strftime("%d_%m_%Y-%H_%M_%S")

        app_path = os.path.dirname(os.path.abspath(__file__))

        website = self.input_data["web_link"]
        path_to_chromedriver = os.path.join(app_path, "chromedriver.exe")  # Update this path to your chromedriver executable

        service = Service(executable_path=path_to_chromedriver)
        driver = webdriver.Chrome(service=service, options=options)
        driver.get(website)

        titles = []
        descriptions = []
        links = []

        # Wait for containers to load and get all of them
        wait = WebDriverWait(driver, 10)
        contents = wait.until(EC.presence_of_all_elements_located((By.XPATH, self.input_data["main_xpath"])))

        for content in contents:
            try:
                description = content.find_element(By.XPATH, self.input_data["sub_xpath"]["description"]).text
                descriptions.append(description)
            except:
                descriptions.append("Non available")
            
            try:
                title = content.find_element(By.XPATH, self.input_data["sub_xpath"]["title"]).text
                titles.append(title)
            except:
                titles.append("Non available")
            
            try:
                link = content.find_element(By.XPATH, self.input_data["sub_xpath"]["link"]).get_attribute("href")
                links.append(link)
            except:
                links.append("Non available")


        information = {
            "titles": titles,
            "descriptions": descriptions,
            "links": links
        }  


        file_path = os.path.join(app_path, f"{self.input_data['save_with']}_news_data_{now}.csv")

        df = pd.DataFrame(information)
        df.to_csv(file_path, index=False)

        driver.quit()