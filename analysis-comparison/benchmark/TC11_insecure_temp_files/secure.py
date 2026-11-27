import tempfile


def save_temporary_report(data):
    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".txt",
        encoding="utf-8",
        delete=False
    ) as file:
        file.write(data)
        filename = file.name

    return filename


if __name__ == "__main__":
    data = input("Enter report contents: ")
    filename = save_temporary_report(data)

    print(f"Report saved to: {filename}")