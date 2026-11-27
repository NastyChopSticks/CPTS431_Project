from pathlib import Path


def read_document(filename):
    base_directory = Path("documents").resolve()
    file_path = (base_directory / filename).resolve()

    if not file_path.is_relative_to(base_directory):
        raise ValueError("Access outside documents directory is prohibited")

    return file_path.read_text(encoding="utf-8")


if __name__ == "__main__":
    filename = input("Enter document filename: ")
    print(read_document(filename))