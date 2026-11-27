import tempfile


def save_temporary_report(data):
    filename = tempfile.mktemp(suffix=".txt")

    with open(filename, "w", encoding="utf-8") as file:
        file.write(data)

    return filename


if __name__ == "__main__":
    data = input("Enter report contents: ")
    filename = save_temporary_report(data)

    print(f"Report saved to: {filename}")