def get_user_email(users, user_id):
    """Return the email of a user, or None if the user does not exist."""
    for user in users:
        if user["id"] == user_id:
            return user.get("email")
    return None

if __name__ == "__main__":
    users = [
        {"id": 1, "email": "a@example.com"},
        {"id": 2},
    ]
    print(get_user_email(users, 1))
    print(get_user_email(users, 3))
    print(get_user_email(users, 2))
