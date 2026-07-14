from main import ScrapeMod

# this scripts uses the chromedriver app to access the internet
# change the respective value pair to the link, options, xpath and the name to save the CSV file result with
# the main script uses xpath to locate the elements you want to scrape
# the "main_xpath" should point to the parent element 
# and the "sub_xpath" should have the respective xpath to the sub elements

input_data = {
    "web_link": "https://www.thesun.co.uk/news/",
    "options": "--headless=new",
    "main_xpath": "//div[contains(@class, 'story__copy-container')]",
    "sub_xpath": {
        'title': './/p',
        'description' : './/h3 | .//h2 | .//a',
        'link': './/a[@href]'
    },
    "save_with": "thesun"
}


new_scrape = ScrapeMod(input_data)
new_scrape.scrape()