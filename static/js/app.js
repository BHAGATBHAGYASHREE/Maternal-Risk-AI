document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("predictForm");
  const resultPlaceholder = document.getElementById("resultPlaceholder");
  const resultContent = document.getElementById("resultContent");
  const resultBadge = document.getElementById("resultBadge");
  const resultScore = document.getElementById("resultScore");
  const resultNote = document.getElementById("resultNote");
  const riskBarMarker = document.getElementById("riskBarMarker");

  const sliders = form.querySelectorAll('input[type="range"]');

  sliders.forEach((slider) => {
    const valueEl = document.getElementById(`${slider.id}Value`);
    const updateValue = () => {
      const val = parseFloat(slider.value);
      valueEl.textContent = Number.isInteger(val) ? val : val.toFixed(1);
    };
    slider.addEventListener("input", updateValue);
    updateValue();
  });

  function scoreToPercent(score) {
    return ((score - 1) / 2) * 100;
  }

  function updateResult(data) {
    resultPlaceholder.classList.add("hidden");
    resultContent.classList.remove("hidden");

    const levelClass = data.risk_level === 1 ? "low" : data.risk_level === 2 ? "mid" : "high";
    resultBadge.textContent = data.risk_label;
    resultBadge.className = `result-badge ${levelClass}`;
    resultScore.textContent = data.prediction.toFixed(2);
    resultScore.style.color = data.risk_color;
    resultNote.textContent = data.confidence_note;

    const percent = Math.min(100, Math.max(0, scoreToPercent(data.prediction)));
    riskBarMarker.style.left = `${percent}%`;
  }

  async function predict() {
    const payload = {
      age: parseFloat(document.getElementById("age").value),
      systolic_bp: parseFloat(document.getElementById("systolic_bp").value),
      diastolic_bp: parseFloat(document.getElementById("diastolic_bp").value),
      blood_sugar: parseFloat(document.getElementById("blood_sugar").value),
      body_temp: parseFloat(document.getElementById("body_temp").value),
      heart_rate: parseFloat(document.getElementById("heart_rate").value),
    };

    try {
      const response = await fetch("/api/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        throw new Error("Prediction failed");
      }

      const data = await response.json();
      updateResult(data);
    } catch {
      resultNote.textContent = "Something went wrong. Please check your inputs and try again.";
    }
  }

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    predict();
  });

  predict();

  const demoGaugeArc = document.getElementById("demoGaugeArc");
  if (demoGaugeArc) {
    const demoScore = 2.04;
    const offset = 220 - (scoreToPercent(demoScore) / 100) * 220;
    demoGaugeArc.style.strokeDashoffset = offset;
  }
});
