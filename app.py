import pickle
import re
import urllib.parse
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  

with open("phishing_model.pkl", "rb") as f:
    model = pickle.load(f)

def extract_features(url):
    try:
        parsed = urllib.parse.urlparse(url)
        hostname = parsed.hostname or ""
        path = parsed.path or ""
        full = url.lower()

        def check(pattern, text):
            return 1 if re.search(pattern, text) else -1

        features = {
            "UsingIP": 1 if re.match(r"^\d+\.\d+\.\d+\.\d+$", hostname) else -1,
            "LongURL": 1 if len(url) >= 75 else (-1 if len(url) < 54 else 0),
            "ShortURL": 1 if any(s in full for s in ["bit.ly","tinyurl","goo.gl","t.co"]) else -1,
            "Symbol@": 1 if "@" in url else -1,
            "Redirecting//": 1 if url.count("//") > 1 else -1,
            "PrefixSuffix-": 1 if "-" in hostname else -1,
            "SubDomains": (1 if hostname.count(".") >= 3 else (0 if hostname.count(".") == 2 else -1)),
            "HTTPS": -1 if parsed.scheme == "https" else 1,
            "DomainRegLen": -1,     # can't check registration date from URL alone
            "Favicon": -1,          # would need to fetch the page
            "NonStdPort": (1 if parsed.port and parsed.port not in [80, 443] else -1),
            "HTTPSDomainURL": 1 if "https" in hostname else -1,
            "RequestURL": -1,       # would need to fetch the page
            "AnchorURL": -1,        # would need to fetch the page
            "LinksInScriptTags": -1,
            "ServerFormHandler": -1,
            "InfoEmail": 1 if "mailto:" in full else -1,
            "AbnormalURL": -1 if hostname in full else 1,
            "WebsiteForwarding": -1,
            "StatusBarCust": -1,
            "DisableRightClick": -1,
            "UsingPopupWindow": -1,
            "IframeRedirection": -1,
            "AgeofDomain": -1,
            "DNSRecording": -1,
            "WebsiteTraffic": -1,
            "PageRank": -1,
            "GoogleIndex": -1,
            "LinksPointingToPage": -1,
            "StatsReport": -1,
        }

        return list(features.values())

    except Exception as e:
        print(f"Feature extraction error: {e}")
        return [-1] * 30 

FEATURE_REASONS = {
    "UsingIP":           "Uses an IP address instead of a domain name",
    "LongURL":           "URL is unusually long",
    "ShortURL":          "Uses a URL shortener to hide destination",
    "Symbol@":           "Contains @ symbol which redirects the URL",
    "Redirecting//":     "Contains suspicious double slash redirect",
    "PrefixSuffix-":     "Domain has a hyphen — common in fake domains",
    "SubDomains":        "Too many subdomains in the URL",
    "HTTPS":             "Not using a secure HTTPS connection",
    "NonStdPort":        "Uses an unusual port number",
    "HTTPSDomainURL":    "HTTPS appears inside the domain name (spoofing)",
    "InfoEmail":         "Contains a mailto: link — unusual for normal sites",
    "AbnormalURL":       "Hostname doesn't match the URL structure",
}

@app.route("/check", methods=["POST"])
def check_url():
    data = request.get_json()
    url = data.get("url", "")

    if not url:
        return jsonify({"error": "No URL provided"}), 400

    features = extract_features(url)
    feature_names = [
        "UsingIP","LongURL","ShortURL","Symbol@","Redirecting//",
        "PrefixSuffix-","SubDomains","HTTPS","DomainRegLen","Favicon",
        "NonStdPort","HTTPSDomainURL","RequestURL","AnchorURL",
        "LinksInScriptTags","ServerFormHandler","InfoEmail","AbnormalURL",
        "WebsiteForwarding","StatusBarCust","DisableRightClick",
        "UsingPopupWindow","IframeRedirection","AgeofDomain","DNSRecording",
        "WebsiteTraffic","PageRank","GoogleIndex","LinksPointingToPage","StatsReport"
    ]

    prediction = model.predict([features])[0]
    confidence = round(max(model.predict_proba([features])[0]) * 100, 1)
    result = "phishing" if prediction == 1 else "legitimate"

    reasons = []
    if result == "phishing":
        for name, value in zip(feature_names, features):
            if value == 1 and name in FEATURE_REASONS:
                reasons.append(FEATURE_REASONS[name])

    print(f"🔍 {url}  →  {result.upper()} ({confidence}%)")

    return jsonify({
        "url": url,
        "result": result,
        "confidence": confidence,
        "reasons": reasons
    })

@app.route("/ping")
def ping():
    return jsonify({"status": "online"})

if __name__ == "__main__":
    app.run(port=5000, debug=True)