import configparser
config=configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")


class ReadProperties:

    @staticmethod
    def get_bank_app_url():
        return config.get("application_url","bank_app_url")

    @staticmethod
    def get_username():
        return config.get("login_data","username")
    @staticmethod
    def get_password():
        return config.get("login_data","password")
