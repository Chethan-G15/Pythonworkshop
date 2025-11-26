class Application:
    def __init__(self,application_name,catagory,company,app_size,no_of_users,ratings):
        self.application_name = application_name
        self.catagory = catagory
        self.company = company
        self.app_size = app_size
        self.no_of_users = no_of_users
        self.ratings = ratings
    def sigup(self):
        print(f"You signed up {self.application_name}!")
    def sign_in(self):
        print(f"welcome to Application! {self.application_name}")
    def log_out(self):
        print(f"Thank you for visiting the application {self.application_name}!")
    def info(self):
        print(self.application_name)
        print(self.catagory)
        print(self.company)
        print(self.app_size)
        print(self.no_of_users)
        print(self.ratings)

app1=Application("Instagram","Social Media","Meta",600,1000,6.1)
# print(app1.application_name)
# print(app1.catagory)
# print(app1.company)
# print(app1.app_size)
# print(app1.no_of_users)
# print(app1.ratings)
# app1.sigup()
# app1.sign_in()
# app1.log_out()
app1.info()


