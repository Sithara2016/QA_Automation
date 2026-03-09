import Variables
from Pages.basePage import basePage
from Tests.Main_function import Common_functions


class Register_login(basePage):
    # Locator(s) - names must end with _xpath

    def __init__(self, driver):
        super().__init__(driver)

    My_account_xpath = "//span[normalize-space()='My Account']"
    My_account_option_xpath = "(//a[contains(text(),'My Account')])[1]"
    my_account_password_xpath = "//a[normalize-space()='Password']"
    change_password_input_xpath = "//input[@id='input-password']"
    change_password_confirm_xpath = "//input[@id='input-confirm']"
    Register_option_xpath = "//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Register']"
    login_option_xpath = "//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Login']"
    first_name_xpath = "//input[@id='input-firstname']"
    last_name_xpath = "//input[@id='input-lastname']"
    email_xpath = "//input[@id='input-email']"
    telephone_xpath = "//input[@id='input-telephone']"
    password_xpath = "//input[@id='input-password']"
    confirm_password_xpath = "//input[@id='input-confirm']"
    News_letter_yes_xpath = "//label[normalize-space()='Yes']"
    privacy_policy_check_box_xpath = "//input[@name='agree']"
    continue_button_xpath = "//input[@value='Continue']"
    Register_page_confirmation_xpath = "//h1[normalize-space()='Register Account']"
    Registration_successful_xpath = "//h1[normalize-space()='Your Account Has Been Created!']"
    first_name_error_xpath = "//div[contains(text(),'First Name must be between 1 and 32 characters!')]"
    login_button_xpath = "//input[@value='Login']"
    logout_option_xpath = "//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Logout']"
    login_confirmation_xpath = "//h2[normalize-space()='My Account']"

    def Navigate_to_Register_page(self,logger):
        """Type text into the search bar and submit the search using basePage helpers."""
        # Use basePage helper to type into element (click, clear, send keys)
        self.element_click("My_account_xpath",self.My_account_xpath)
        # Press Enter on the search input to submit
        self.element_click("Register_button_xpath", self.Register_option_xpath)

        if self.check_display_status("Register_page_confirmation_xpath",self.Register_page_confirmation_xpath):
            logger.info("Navigated to Register Page")
        else:
            logger.info("Navigation to Register page Failed")

    generated_email = Variables.generate_email_with_timestamp()

    def Fill_Register_Details(self,logger):
        """Fill registration form fields and submit the form.
        This fills first name, last name, email, telephone, password and confirmation,
        selects newsletter subscription, accepts privacy policy and clicks Continue."""
        # Fill fields (using example/test data)
        self.type_into_element("Madhu", "first_name_xpath", self.first_name_xpath)
        self.type_into_element("Kumar", "last_name_xpath", self.last_name_xpath)

        # Generate a unique email using Common_functions.generate_email_with_timestamp


        # store for later use and type into the email field
        self.type_into_element(self.generated_email, "email_xpath", self.email_xpath)
        self.type_into_element("1234567890", "telephone_xpath", self.telephone_xpath)
        # Use a simple password for test purposes
        self.type_into_element("Password123", "password_xpath", self.password_xpath)
        self.type_into_element("Password123", "confirm_password_xpath", self.confirm_password_xpath)


        logger.info("Filled registration details: first name, last name, email, telephone, and passwords")

        # Select newsletter subscription (Yes)
        try:
            self.element_click("News_letter_yes_xpath", self.News_letter_yes_xpath)
            logger.info("Selected newsletter subscription: Yes")
        except Exception:
            logger.info("Could not select newsletter option (it may be already selected or not present)")

        # Accept privacy policy and submit
        try:
            self.element_click("privacy_policy_check_box_xpath", self.privacy_policy_check_box_xpath)
            logger.info("Checked privacy policy checkbox")
        except Exception:
            logger.info("Could not check privacy policy checkbox")

        # Click Continue to submit the registration
        try:
            self.element_click("continue_button_xpath", self.continue_button_xpath)
            logger.info("Clicked Continue to submit registration")
        except Exception:
            logger.info("Could not click Continue button to submit registration")

    def registration_Confirmation(self,logger):
        if self.check_display_status("Registration_successful_xpath",self.Registration_successful_xpath):
            logger.info("Registration successful with email: ", self.generated_email)
            return True
        elif self.check_display_status("first_name_error_xpath",self.first_name_error_xpath):
            logger.info("First Name should be correctly filled")
            return False
        else:
            return False


    def login_to_Account(self,email, password,logger):
        self.element_click("My_account_xpath", self.My_account_xpath)
        self.element_click("Login_option_xpath", self.login_option_xpath)
        self.type_into_element(email, "email_xpath", self.email_xpath)
        self.type_into_element( password, "password_xpath", self.password_xpath)
        self.element_click("Login_button_xpath", self.login_button_xpath)
        logger.info("Login with email is successful")

    def logout_from_Account(self,logger):
        self.element_click("My_account_xpath", self.My_account_xpath)
        self.element_click("Logout_option_xpath", self.logout_option_xpath)
        logger.info("Logged out from the account")

    def login_confirmation(self,logger):
        if self.check_display_status("login_confirmation_xpath",self.login_confirmation_xpath):
            logger.info("Login successful, My Account page is displayed")
            return True
        else:
            return False

    def login(self,email,password,logger):
        self.login_to_Account(email,password,logger)
        self.login_confirmation(logger)

    def navigate_to_my_account_page(self,logger):
        self.element_click("My_account_xpath", self.My_account_xpath)
        self.element_click("My_account_option_xpath", self.My_account_option_xpath)
        logger.info("Navigated to My Account page")


    def change_password(self,new_password,logger):
        self.element_click("my_account_password_xpath", self.my_account_password_xpath)
        self.type_into_element(new_password, "change_password_input_xpath", self.change_password_input_xpath)
        self.type_into_element(new_password, "change_password_confirm_xpath", self.change_password_confirm_xpath)
        self.element_click("continue_button_xpath", self.continue_button_xpath)
        logger.info("Password change submitted")
