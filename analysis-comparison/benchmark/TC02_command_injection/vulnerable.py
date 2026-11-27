import subprocess

def ping_host(hostname):
    command = f"ping -c 4 {hostname}"

    return subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

if __name__ == "__main__":
    hostname = input("Enter hostname: ")
    result = ping_host(hostname)
    print(result.stdout)