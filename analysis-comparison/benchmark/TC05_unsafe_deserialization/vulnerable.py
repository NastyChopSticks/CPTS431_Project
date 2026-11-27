import pickle

def load_user_profile(filename):
    with open(filename, "rb") as file:
        profile = pickle.load(file)

    return profile

if __name__ == "__main__":
    filename = input("Enter profile filename: ")
    profile = load_user_profile(filename)
    print(profile)