import subprocess
import ipaddress


def ping_host(hostname):
    address = str(ipaddress.ip_address(hostname))

    return subprocess.run(
        ["ping", "-c", "4", address],
        shell=False,
        capture_output=True,
        text=True
    )


if __name__ == "__main__":
    hostname = input("Enter IP address: ")
    result = ping_host(hostname)
    print(result.stdout)