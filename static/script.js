const form = document.getElementById("prediction-form");
const modelRadios = document.querySelectorAll('input[name="model"]');
const modelExplain = document.getElementById("model-explain");
const button = document.getElementById("predict-button");
const buttonLabel = button.querySelector("span");
const resultCard = document.getElementById("result-card");
const resultSummary = document.getElementById("result-summary");
const errorMessage = document.getElementById("error-message");

const explanations = {
  "Linear Regression":
    "Estimates price using weighted linear relationships between property features and known sale prices.",
  "Decision Tree":
    "Follows learned if-then threshold rules across property size, rooms, and amenities.",
  KNN: "Looks at the most similar houses in the training dataset to estimate the market value."
};

function updateModelExplanation() {
  const checked = document.querySelector('input[name="model"]:checked');
  if (checked && explanations[checked.value]) {
    modelExplain.textContent = explanations[checked.value];
  }
}

modelRadios.forEach((radio) => {
  radio.addEventListener("change", updateModelExplanation);
});

function buildSummaryChips(data) {
  const chips = [
    `${Number(data.area).toLocaleString("en-IN")} sq ft`,
    `${data.bedrooms} Bed`,
    `${data.bathrooms} Bath`,
    `${data.stories} ${data.stories === 1 ? "Story" : "Stories"}`,
    `${data.parking} Parking`,
    data.furnishingstatus.replace("-", " ")
  ];

  if (data.airconditioning === "yes") chips.push("AC");
  if (data.prefarea === "yes") chips.push("Preferred area");

  return chips;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorMessage.hidden = true;
  resultCard.hidden = true;
  button.disabled = true;
  buttonLabel.textContent = "Calculating estimate...";

  const formData = new FormData(form);
  const data = Object.fromEntries(formData.entries());

  ["area", "bedrooms", "bathrooms", "stories", "parking"].forEach((key) => {
    data[key] = Number(data[key]);
  });

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || "Could not make a prediction.");
    }

    document.getElementById("price-result").textContent = new Intl.NumberFormat(
      "en-IN",
      {
        style: "currency",
        currency: "INR",
        maximumFractionDigits: 0
      }
    ).format(result.prediction);

    document.getElementById("result-model").textContent = `Model: ${result.model}`;

    resultSummary.replaceChildren(
      ...buildSummaryChips(data).map((text) => {
        const chip = document.createElement("span");
        chip.className = "summary-chip";
        chip.textContent = text;
        return chip;
      })
    );

    resultCard.hidden = false;
    resultCard.scrollIntoView({ behavior: "smooth", block: "center" });
  } catch (error) {
    errorMessage.textContent = error.message;
    errorMessage.hidden = false;
  } finally {
    button.disabled = false;
    buttonLabel.textContent = "Estimate house price";
  }
});
