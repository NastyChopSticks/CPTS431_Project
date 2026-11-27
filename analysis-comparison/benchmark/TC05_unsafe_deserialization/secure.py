import json


def load_user_profile(filename):
    with open(filename, "r", encoding="utf-8") as file:
        profile = json.load(file)

    return profile


if __name__ == "__main__":
    filename = input("Enter profile filename: ")
    profile = load_user_profile(filename)

    print(profile)