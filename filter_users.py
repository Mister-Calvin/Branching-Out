import json


def filter_users_by_name(name):
    """
    Filters and prints users from users.json that match the given name (case-insensitive).
    """
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user["name"].lower() == name.lower()]

    for user in filtered_users:
        print(user)


def filter_users_by_age(age):
    """
    Filters and prints users from users.json that match the given age (case-insensitive).
    """
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if str(user["age"]) == str(age)]

    for user in filtered_users:
        print(user)


def filter_users_by_email(email):
    """
    Filters and prints users from users.json that match the given email (case-insensitive).
    """
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user["email"].lower() == email.lower()]
    for user in filtered_users:
        print(user)


if __name__ == "__main__":
    filter_option = input("What would you like to filter by?"
                          "\n-name"
                          "\n-age"
                          "\n-email: ").strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search)
    elif filter_option == "age":
        age_to_search = input("Enter an age to filter users: ").strip()
        filter_users_by_age(age_to_search)
    elif filter_option == "email":
        email_to_search = input("Enter an email to filter users: ").strip()
        filter_users_by_email(email_to_search)
    else:
        print("Filtering by that option is not yet supported.")
