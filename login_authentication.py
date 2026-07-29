def login_required(func):
    def wrapper(logged_in):
        if logged_in:
            return func()
        else:
            print("Access Denied! Please login first.")
    return wrapper

@login_required
def dashboard():
    print("Welcome to the Dashboard!")

status = input("Are you logged in? (yes/no): ")

if status.lower() == "yes":
    dashboard(True)
else:
    dashboard(False)