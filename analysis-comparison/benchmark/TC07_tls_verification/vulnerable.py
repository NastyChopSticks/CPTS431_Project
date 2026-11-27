import requests


def fetch_account_details():
    response = requests.get(
        "https://example.com/account",
        verify=False,
        timeout=10
    )

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    print(fetch_account_details())