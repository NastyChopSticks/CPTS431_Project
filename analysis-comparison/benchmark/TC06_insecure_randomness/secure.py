import secrets
import string


def generate_reset_token(length=32):
    characters = string.ascii_letters + string.digits

    return "".join(
        secrets.choice(characters) for _ in range(length)
    )


if __name__ == "__main__":
    token = generate_reset_token()
    print(f"Password reset token: {token}")