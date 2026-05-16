# File Integrity Checker

A file integrity monitoring tool that detects file changes using SHA-256 hashing and sends alerts through Discord webhooks. The tool can be automated using CRON jobs to regularly monitor selected files or directories.

## Features

- Monitors files and folders for changes
- Uses SHA-256 hashing via Python's hashlib library
- Detects modified, deleted, and newly created files
- Sends real-time Discord webhook alerts
- Saves local event logs
- Supports scheduled scans using CRON

## Technologies Used

- Python
- hashlib
- JSON
- Discord Webhooks
- Cron jobs
- VS Code

## Project Structure

```text
file-integrity-checker/
├── monitor.py
├── config.example.json
├── requirements.txt
├── README.md
└── .gitignore
```

## How it Works 

This File Integrity Checker calculates the cryptographic hash for each monitored file and stores the baseline in hashes.json. On later scans, the current has is compared against the saved baseline.

If a file has been changed, deleted, or been newly added, the tool triggers an alert. Following this, alerts are printed to the terminal, weitten to the events.log, and optionally sent to Discord

## Setup

Clone the repositry:

```bash
git clone https://github.com/YOUR-USERNAME/file-integrity-checker.git
cd file-integrity-checker
```

Install dependancies: 

```bash
python3 -m pip install -r requirements.txt
```

Create your private config file:

```bash
cp config.example.json config.json
```

Edit config.json and add the folder you want to monitor:

```json
{
    "paths_to_monitor": [
        "/Users/yourname/Documents/test-folder"
    ],
    "hash_algortim": "sha256",
    "discord_webhook_url": "DISCORD_WEBHOOK_URL_HERE"
}
```

## How to Run

Run the File Integrity Checker manually:

```bash
python3 monitor.py
```

Following this, a baseline of file hashes will be created. After modifying a file, run the tool again to detect changes:

```bash
python3 monitor.py
```

## Discord

To configure Discord alerts:

Create a Discord server or use an existing one.
Create a channel for alerts.
Go to channel settings.
Create a webhook under integrations.
Copy the webhook URL into config.json.

## CRON Automation

To run the checker automatically every 5 minutes, open crontab:

```bash
crontab -e
```

Add this line into the terminal:

```bash
*/5 * * * * cd "/path/to/file-integrity-checker" && /path/to/python3 monitor.py >> monitor.log 2>&1
```

Check your Python path with:

```bash
which python3
```

View active cron jobs:

```bash
crontab -l
``` 

## Example

This is what a typical alert will look like:

```bash
File Integrity Alert
Time: 2026-05-15 18:07:51

File modified: /path/to/test-folder/test.txt
```
