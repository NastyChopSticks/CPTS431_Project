from pathlib import Path


def read_document(filename):
    base_directory = Path("documents")
    file_path = base_directory / filename

    return file_path.read_text(encoding="utf-8")


if __name__ == "__main__":
    filename = input("Enter document filename: ")
    print(read_document(filename))