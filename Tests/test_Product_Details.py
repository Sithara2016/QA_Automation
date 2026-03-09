import allure
from allure_commons.types import Severity

from Tests.baseTest import baseTest
from Pages.Register_and_Login_Page import Register_login
from Pages.Product_details_Page import Product_Details
from Main_function import Common_functions
import Variables


class Test_product_details(baseTest):


    @allure.severity(Severity.CRITICAL)
    @allure.title("Product details page Navigation")
    def test_Product_details_view(self, logger):
        login_page = Register_login(self.driver)
        login_page.login(Variables.valid_email,Variables.New_password,logger)
        product_details = Product_Details(self.driver)
        product_details.navigate_to_product_details_page(Variables.mac_product_xpath,logger)
        assert product_details.product_details_page_navigation_confirmation(Variables.mac_product_url,logger),"Navigation Unsuccessful"
        assert product_details.verify_add_to_cart_is_present(logger),"Add to cart button is not visible"

    @allure.severity(Severity.MINOR)
    @allure.title("Adding item to cart")
    def test_add_to_cart(self,logger):
        login_page = Register_login(self.driver)
        login_page.login(Variables.valid_email, Variables.New_password, logger)
        product_details = Product_Details(self.driver)
        product_details.navigate_to_product_details_page(Variables.iphone_xpath,logger)
        assert product_details.product_details_page_navigation_confirmation(Variables.iphone_product_url,logger),"Navigation Unsuccessful"
        added_item_code = product_details.add_to_cart(logger)
        product_details.navigate_to_cart(logger)
        assert product_details.added_item_to_cart_confirmation(added_item_code,logger),"Product is not added to cart"


    @allure.severity(Severity.BLOCKER)
    @allure.title("Changing Password")
    def test_change_password(self,logger):
        login_page = Register_login(self.driver)
        login_page.login(Variables.valid_email, Variables.New_password, logger)
        login_page.navigate_to_my_account_page(logger)
        login_page.change_password(Variables.valid_password,logger)
        login_page.logout_from_Account(logger)
        login_page.login(Variables.valid_email, Variables.valid_password, logger)
        assert login_page.login_confirmation(logger),"Login failed with new password"


