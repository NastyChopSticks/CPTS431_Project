import hashlib


def verify_file_integrity(filename, expected_hash):
    with open(filename, "rb") as file:
        data = file.read()

    actual_hash = hashlib.sha256(data).hexdigest()

    return actual_hash == expected_hash


if __name__ == "__main__":
    filename = input("Enter filename: ")
    expected_hash = input("Enter expected checksum: ")

    if verify_file_integrity(filename, expected_hash):
        print("File integrity verified")
    else:
        print("File integrity verification failed")