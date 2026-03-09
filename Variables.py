from datetime import datetime


def generate_email_with_timestamp():  # Fixed spelling of 'generate'
    time_stamp = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
    return "madhu" + time_stamp + "@gmail.com"  # Corrected the spelling of 'gmail'

fname = "Madhu"

email_password = []
valid_email = "test4321.com@gmail.com"
valid_password = "Test@1234"
New_password = "Madhu@1234"
iphone_xpath = "//a[normalize-space()='iPhone']"
mac_product_xpath = "//div[@class='caption']//a[contains(text(),'MacBook')]"
mac_product_url = "https://tutorialsninja.com/demo/index.php?route=product/product&product_id=43"
iphone_product_url = "https://tutorialsninja.com/demo/index.php?route=product/product&product_id=40"
