const SERVER = "http://127.0.0.1:5000";

const reasonsBox  = document.getElementById("reasons-box");
const reasonsList = document.getElementById("reasons-list");
const btn        = document.getElementById("check-btn");
const urlDisplay = document.getElementById("url-display");
const resultBox  = document.getElementById("result-box");
const resultIcon = document.getElementById("result-icon");
const resultLabel= document.getElementById("result-label");
const resultConf = document.getElementById("result-confidence");

let currentURL = "";

chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
  currentURL = tabs[0].url;
  urlDisplay.textContent = currentURL;
});

btn.addEventListener("click", async () => {
  if (!currentURL) return;

  // Show loading state
  btn.disabled = true;
  btn.textContent = "Scanning...";
  resultBox.className = "loading";
  resultIcon.textContent = "⏳";
  resultLabel.textContent = "Checking...";
  resultConf.textContent = "";

  try {
    const response = await fetch(`${SERVER}/check`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: currentURL })
    });

    const data = await response.json();

    if (data.result === "legitimate") {
  resultBox.className = "safe";
  resultIcon.textContent = "✅";
  resultLabel.textContent = "Safe";
  reasonsBox.style.display = "none";
  reasonsList.innerHTML = "";

} else {
  resultBox.className = "danger";
  resultIcon.textContent = "🚨";
  resultLabel.textContent = "Phishing!";

  // Show reasons
  if (data.reasons && data.reasons.length > 0) {
    reasonsList.innerHTML = data.reasons
      .map(r => `<div class="reason-item"><span>⚠</span>${r}</div>`)
      .join("");
    reasonsBox.style.display = "block";
  } else {
    reasonsBox.style.display = "none";
  }
}

    resultConf.textContent = `Confidence: ${data.confidence}%`;

  } catch (err) {
    resultBox.className = "";
    resultIcon.textContent = "⚠️";
    resultLabel.textContent = "Server offline";
    resultConf.textContent = "Make sure app.py is running";
  }

  btn.disabled = false;
  btn.textContent = "Check This Site";
});