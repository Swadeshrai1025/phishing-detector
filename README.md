# Phishing Detector Browser Extension

A Chrome extension that checks if the website you're on is a phishing site. Built with Python, Flask, and a machine learning model trained on real phishing data.

---

## How it works

You click the extension, hit "Check This Site", and it tells you whether the page is safe or not — and if it's not, it shows you exactly why.

Behind the scenes:
1. The extension grabs the current tab's URL
2. Sends it to a local Python server
3. The server extracts features from the URL and runs them through a trained model
4. The result (safe / phishing + reasons) comes back to the popup

```
Browser Extension  →  Flask Server (app.py)  →  ML Model  →  Result
```

---

## Features

- Detects phishing URLs using a Random Forest classifier
- Shows confidence percentage for every scan
- Lists specific red flags when a site is flagged (long URL, IP address, no HTTPS, etc.)
- Clean dark UI that works as a Chrome popup

---

## Tech Stack

| Part | Tech |
|---|---|
| ML Model | Python, scikit-learn (Random Forest) |
| Backend | Flask, flask-cors |
| Extension | HTML, CSS, JavaScript |
| Data | CSV dataset with 11,054 URLs, 30 features |

---

## Project Structure

```
phishing-detector/
├── extension/
│   ├── manifest.json
│   ├── popup.html
│   └── popup.js
├── app.py              # Flask server
├── train_model.py      # Model training script
├── explore.py          # Dataset exploration
├── phishing_model.pkl  # Saved trained model
├── start.bat           # One-click server launcher (Windows)
└── dataset.csv         # Training data
```

---

## Setup & Installation

### Requirements

- Python 3.x
- Google Chrome

### 1. Clone the repo

```bash
git clone https://github.com/Swadeshrai1025/phishing-detector.git
cd phishing-detector
```

### 2. Install dependencies

```bash
pip install pandas scikit-learn flask flask-cors
```

### 3. Train the model

```bash
python train_model.py
```

This generates `phishing_model.pkl` — the trained model file.

### 4. Start the server

```bash
python app.py
```

Or double-click `start.bat` on Windows.

Server runs at `http://127.0.0.1:5000`

### 5. Load the extension in Chrome

1. Go to `chrome://extensions`
2. Turn on **Developer mode** (top right)
3. Click **Load unpacked**
4. Select the `extension/` folder

---

## Usage

1. Make sure `app.py` is running
2. Navigate to any website in Chrome
3. Click the shield icon in your toolbar
4. Hit **Check This Site**

If the site is flagged, you'll see a list of red flags like:
- Uses an IP address instead of a domain name
- URL is unusually long
- Not using a secure HTTPS connection
- Contains suspicious double slash redirect

---

## Model Performance

Trained on 11,054 URLs with 30 URL-based features.

| Metric | Score |
|---|---|
| Accuracy | 96.92% |
| Phishing Precision | 97% |
| Phishing Recall | 98% |
| Legitimate Precision | 97% |

---

## Dataset

The dataset uses 30 features extracted from URLs, each labeled as:
- `1` = Phishing
- `-1` = Legitimate

Features include things like URL length, use of IP address, HTTPS status, number of subdomains, presence of `@` symbols, and more.

---

## Limitations

- The Flask server needs to be running locally for the extension to work
- Some features (page rank, domain age, DNS records) can't be extracted from the URL alone and default to safe values
- Not tested on every edge case — treat it as a helper tool, not a guarantee

---

## Author

**Swadesh Rai**  
[GitHub](https://github.com/Swadeshrai1025)
