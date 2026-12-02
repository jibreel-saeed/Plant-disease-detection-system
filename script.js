 const API_URL = "https://plant-disease-detection-system-ygd5.onrender.com/api/predict";
const USE_MOCK = false;

const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("file-input");
const dropText = document.getElementById("drop-text");
const preview = document.getElementById("preview");
const predictBtn = document.getElementById("predict-btn");
const resetBtn = document.getElementById("reset-btn");
const resultCard = document.getElementById("result-card");
const errorCard = document.getElementById("error-card");
const errorMessage = document.getElementById("error-message");
const errorRetryBtn = document.getElementById("error-retry-btn");
const loader = document.getElementById("loader");
const resultContent = document.getElementById("result-content");
const statusBanner = document.getElementById("status-banner");
const resultPreview = document.getElementById("result-preview");
const predictionTitle = document.getElementById("prediction-title");
const confidenceBar = document.getElementById("confidence-bar");
const confidenceValue = document.getElementById("confidence-value");
const treatmentText = document.getElementById("treatment-text");
const top3List = document.getElementById("top3-list");

let selectedFile = null;

dropZone.addEventListener("click", function() {
  fileInput.click();
});

fileInput.addEventListener("change", function(e) {
  if (e.target.files[0]) handleFile(e.target.files[0]);
});

dropZone.addEventListener("dragover", function(e) {
  e.preventDefault();
  dropZone.classList.add("dragover");
});

dropZone.addEventListener("dragleave", function(e) {
  e.preventDefault();
  dropZone.classList.remove("dragover");
});

dropZone.addEventListener("drop", function(e) {
  e.preventDefault();
  dropZone.classList.remove("dragover");
  const file = e.dataTransfer.files[0];
  if (file) handleFile(file);
});

function handleFile(file) {
  if (!file.type.startsWith("image/")) {
    showError("Please upload a valid image file.");
    return;
  }
  if (file.size > 10 * 1024 * 1024) {
    showError("Image is too large. Maximum size is 10 MB.");
    return;
  }
  selectedFile = file;
  const reader = new FileReader();
  reader.onload = function(e) {
    preview.src = e.target.result;
    preview.hidden = false;
    dropText.hidden = true;
  };
  reader.readAsDataURL(file);
  predictBtn.disabled = false;
  hideError();
  resultCard.hidden = true;
}

predictBtn.addEventListener("click", async function() {
  if (!selectedFile) return;

  resultCard.hidden = false;
  errorCard.hidden = true;
  loader.hidden = false;
  resultContent.hidden = true;
  predictBtn.disabled = true;

  resultCard.scrollIntoView({ behavior: "smooth", block: "start" });

  try {
    let data;
    if (USE_MOCK) {
      data = await mockPrediction();
    } else {
      data = await callAPI(selectedFile);
    }
    displayResult(data);
  } catch (err) {
    console.error(err);
    loader.hidden = true;
    resultCard.hidden = true;
    predictBtn.disabled = false;
    showError(err.message || "Prediction failed. Please try again.");
  }
});

async function callAPI(file) {
  const formData = new FormData();
  formData.append("image", file);
  const res = await fetch(API_URL, { method: "POST", body: formData });
  if (!res.ok) {
    const err = await res.json().catch(function() { return {}; });
    throw new Error(err.error || "Server error " + res.status);
  }
  return await res.json();
}

function mockPrediction() {
  return new Promise(function(resolve) {
    setTimeout(function() {
      resolve({
        predicted_class: "Tomato_Early_blight",
        display_name: "Tomato - Early Blight",
        confidence: 99.88,
        is_healthy: false,
        treatment: "Apply fungicide. Stake plants for airflow. Remove lower infected leaves.",
        top3: [
          { display: "Tomato - Early Blight", confidence: 99.88 },
          { display: "Tomato - Target Spot", confidence: 0.2 },
          { display: "Tomato - Bacterial Spot", confidence: 0.0 }
        ]
      });
    }, 1200);
  });
}
 function displayResult(data) {
  loader.hidden = true;
  resultContent.hidden = false;
  predictBtn.hidden = true;
  resetBtn.hidden = false;

  resultPreview.src = preview.src;

  if (data.is_healthy) {
    statusBanner.className = "status-banner healthy";
    statusBanner.textContent = "✓ Healthy Plant Detected";
  } else {
    statusBanner.className = "status-banner diseased";
    statusBanner.textContent = "⚠ Disease Detected";
  }

  predictionTitle.textContent = data.display_name;
  confidenceValue.textContent = data.confidence.toFixed(2) + "%";
  treatmentText.textContent = data.treatment;

  confidenceBar.style.width = "0%";
  setTimeout(function() {
    confidenceBar.style.width = data.confidence + "%";
    if (data.is_healthy) {
      confidenceBar.style.background = "linear-gradient(90deg, #22c55e, #15803d)";
    } else {
      confidenceBar.style.background = "linear-gradient(90deg, #ef4444, #b91c1c)";
    }
  }, 150);

  top3List.innerHTML = "";
  for (let i = 0; i < data.top3.length; i++) {
    const item = data.top3[i];
    const li = document.createElement("li");
    li.className = "top3-item";
    const rank = i + 1;
    const pct = item.confidence.toFixed(2);
    li.innerHTML =
      '<span class="top3-rank">' + rank + '</span>' +
      '<span class="top3-name">' + item.display + '</span>' +
      '<div class="top3-bar-wrap"><div class="top3-bar" data-pct="' + item.confidence + '"></div></div>' +
      '<span class="top3-pct">' + pct + '%</span>';
    top3List.appendChild(li);
  }

  setTimeout(function() {
    const bars = document.querySelectorAll(".top3-bar");
    for (let i = 0; i < bars.length; i++) {
      bars[i].style.width = bars[i].getAttribute("data-pct") + "%";
    }
  }, 50);
}

resetBtn.addEventListener("click", function() {
  selectedFile = null;
  fileInput.value = "";
  preview.hidden = true;
  preview.src = "";
  dropText.hidden = false;
  predictBtn.hidden = false;
  predictBtn.disabled = true;
  resetBtn.hidden = true;
  resultCard.hidden = true;
  confidenceBar.style.width = "0%";
  top3List.innerHTML = "";
  dropZone.scrollIntoView({ behavior: "smooth", block: "center" });
});

function showError(msg) {
  errorMessage.textContent = msg;
  errorCard.hidden = false;
  errorCard.scrollIntoView({ behavior: "smooth", block: "center" });
}

function hideError() {
  errorCard.hidden = true;
}

errorRetryBtn.addEventListener("click", function() {
  hideError();
  resetBtn.click();
});