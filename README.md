# 4 legal thing here:

https://github.com/Stormwindsky/YT_Downloader/blob/main/LICENSE_NOTICE.md

# YouTube Video Downloader (Python)

A simple, cross-platform Python script to download YouTube videos in MP4 or MP3 format. This project is licensed under **CC0 1.0 Universal**.

## Prerequisites

Before running the script, ensure you have **FFmpeg** installed on your system. FFmpeg is required for audio conversion (MP3) and merging high-quality video streams.

Open your terminal and run:

```bash
sudo apt update
sudo apt install ffmpeg python3-venv
```

## Installation & Setup (Linux Mint / Ubuntu / Debian)

To keep your system clean, it is highly recommended to use a Python Virtual Environment (`venv`). Follow these steps in your terminal:

### 1. Clone or Create the Project Folder

Go to the directory where you saved `YT_Downloader.py`. For example:

```bash
cd ~/Downloads/ytdownload
```

### 2. Create the Virtual Environment

Create an isolated environment named `venv`:

```bash
python3 -m venv venv
```

### 3. Activate the Environment

You must activate the environment before installing dependencies or running the script:

```bash
source venv/bin/activate
```

> **Note:** Once activated, your terminal prompt should show `(venv)` at the beginning.

### 4. Install Dependencies

Install the required `yt-dlp` library inside the virtual environment:

```bash
pip install yt-dlp
```

## How to Use

**1. Activate the venv** (if not already done):

```bash
source venv/bin/activate
```

**2. Run the script:**

```bash
python3 YT_Downloader.py
```

**3. Follow the prompts:**

- Select your language (English, Spanish, French, or Canadian French).
- Enter the YouTube URL.
- Choose the format (`1` for MP4 Video, `2` for MP3 Audio).
- When prompted for a destination folder, paste the full path (e.g., `/home/username/Videos`).

## License

Dedicated to the public domain under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, modify, and distribute the work, even for commercial purposes, all without asking permission.
