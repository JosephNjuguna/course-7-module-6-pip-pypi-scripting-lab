from datetime import datetime


def generate_log(data):
    """Write each entry in `data` to log_YYYYMMDD.txt and return the filename."""
    if not isinstance(data, list):
        raise ValueError("Log data must be a list of entries.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    log_data = ["User logged in", "User updated profile", "Report exported"]
    generate_log(log_data)