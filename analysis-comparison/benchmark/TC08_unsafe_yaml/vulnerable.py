import yaml


def load_configuration(filename):
    with open(filename, "r", encoding="utf-8") as file:
        config = yaml.load(file, Loader=yaml.UnsafeLoader)

    return config


if __name__ == "__main__":
    filename = input("Enter configuration filename: ")
    config = load_configuration(filename)

    print(config)