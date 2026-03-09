import re

import Variables
from Pages.basePage import basePage
from Tests.Main_function import Common_functions

class Product_Details(basePage):
    # Locator(s) - names must end with _xpath

    def __init__(self, driver):
        super().__init__(driver)


    Add_to_cart_xpath = "//button[@id='button-cart']"

    Home_xpath = "//i[@class='fa fa-home']"
    shopping_cart_xpath = "//span[normalize-space()='Shopping Cart']"
    product_code_xpath = "//li[contains(text(),'Product Code:')]"


    def navigate_to_product_details_page(self,product,logger):
        self.element_click("Home_xpath",self.Home_xpath)
        self.element_click("iphone_xpath",product)
        logger.info("clicked on product")

    def product_details_page_navigation_confirmation(self,product_url,logger):
        if self.driver.current_url == product_url:
            logger.info("Navigation to product details page is successful")
            return True
        else:
            logger.info("Navigation to Product details page is not successful")
            return False

    def verify_add_to_cart_is_present(self,logger):
        if self.check_display_status("Add_to_cart_xpath",self.Add_to_cart_xpath):
            logger.info("Add to cart button is present in product details page")
            return True
        else:
            logger.info("Add to cart button is not visible")
            return False

    def add_to_cart(self,logger):
        self.element_click("Add_to_cart_xpath",self.Add_to_cart_xpath)
        logger.info("Clicked on Add to cart button")
        product_code = self.retrieve_element_text("product_code_xpath", self.product_code_xpath)
        product_id = product_code.split(":")[1] #["Product Code","Product 11"]
        return product_id

    def navigate_to_cart(self,logger):
        self.element_click("shopping_cart_xpath",self.shopping_cart_xpath)
        logger.info("Clicked on shopping cart")

    def added_item_to_cart_confirmation(self,product_code, logger):
        added_item_confirmation_xpath= f"//td[contains(text(),'{product_code}')]"
        if self.check_display_status("added_item_confirmation_xpath",added_item_confirmation_xpath):
            logger.info("Product is added to cart successfully")
            return True
        else:
            logger.info("Product is not added to cart")
            return False


