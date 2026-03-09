from Tests.baseTest import baseTest
from Pages.Register_and_Login_Page import Register_login
import Variables



class TestSearch(baseTest):
    def test_register(self, logger):
        """Search for 'mac' on the home page and assert that results are found."""
        Register = Register_login(self.driver)
        # perform the search
        Register.Navigate_to_Register_page(logger)
        Register.Fill_Register_Details(logger)
        assert Register.registration_Confirmation(logger),"Could not complete registration"
    # Testing login 
    def test_login(self,logger):
        Login = Register_login(self.driver)
        Login.login_to_Account( Variables.valid_email,Variables.valid_password,logger)
        assert Login.login_confirmation(logger),"Login failed with valid Credentials"


