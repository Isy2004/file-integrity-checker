import hashlib
import json
import os
import requests
from datetime import datetime

CONFIG_FILE = "config.json"
HASH_FILE = "hashes.json"
LOG_FILE = "events.log"

def load_config():
    with open(CONFIG_FILE, "r") as file:
        return json.load(file)


def load_hashes():
    if not os.path.exists(HASH_FILE):
        return {}

    with open(HASH_FILE, "r") as file:
        return json.load(file)


def save_hashes(hashes):
    with open(HASH_FILE, "w") as file:
        json.dump(hashes, file, indent=4)


def calculate_file_hash(file_path, algorithm="sha256"):
    hash_function = hashlib.new(algorithm)

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                hash_function.update(chunk)

        return hash_function.hexdigest()

    except PermissionError:
        return None


def get_all_files(paths):
    files = []

    for path in paths:
        if os.path.isfile(path):
            files.append(path)

        elif os.path.isdir(path):
            for root, _, filenames in os.walk(path):
                for filename in filenames:
                    files.append(os.path.join(root, filename))

    return files


def send_discord_alert(webhook_url, message):
    if not webhook_url or webhook_url == "YOUR_DISCORD_WEBHOOK_URL_HERE":
        print("Discord webhook not configured.")
        return

    data = {
        "content": message
    }

    try:
        response = requests.post(webhook_url, json=data, timeout=10)

        if response.status_code not in [200, 204]:
            print(f"Failed to send Discord alert: {response.status_code}")

    except requests.RequestException as error:
        print(f"Error sending Discord alert: {error}")

def write_event_log(message):
    with open(LOG_FILE, "a") as log_file:
        log_file.write(message + "\n\n")


def main():
    config = load_config()
    old_hashes = load_hashes()
    new_hashes = {}

    paths = config["paths_to_monitor"]
    algorithm = config.get("hash_algorithm", "sha256")
    webhook_url = config.get("discord_webhook_url")

    current_files = get_all_files(paths)
    alerts = []

    for file_path in current_files:
        file_hash = calculate_file_hash(file_path, algorithm)

        if file_hash is None:
            continue

        new_hashes[file_path] = file_hash

        if file_path not in old_hashes:
            alerts.append(f"New file detected: `{file_path}`")

        elif old_hashes[file_path] != file_hash:
            alerts.append(f"File modified: `{file_path}`")

    for old_file_path in old_hashes:
        if old_file_path not in new_hashes:
            alerts.append(f"File deleted: `{old_file_path}`")

    if alerts:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        message = "**File Integrity Alert**\n"
        message += f"Time: `{timestamp}`\n\n"
        message += "\n".join(alerts)

        print(message)
        write_event_log(message)
        send_discord_alert(webhook_url, message)

    else:
        print("No file changes detected.")

    save_hashes(new_hashes)


if __name__ == "__main__":
    main()

