const form = document.getElementById("prediction-form");
const modelSelect = document.getElementById("model-select");
const modelExplain = document.getElementById("model-explain");
const button = document.getElementById("predict-button");
const resultCard = document.getElementById("result-card");
const errorMessage = document.getElementById("error-message");

const explanations = {
  "Linear Regression": "Estimates price using relationships between property features and known prices.",
  "Decision Tree": "Uses decision rules to estimate a price from the house details.",
  "KNN": "Looks at similar houses in the training data to estimate the price."
};

modelSelect.addEventListener("change", () => {
  modelExplain.textContent = explanations[modelSelect.value];
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorMessage.hidden = true;
  resultCard.hidden = true;
  button.disabled = true;
  button.querySelector("span").textContent = "Calculating...";

  const formData = new FormData(form);
  const data = Object.fromEntries(formData.entries());

  ["area", "bedrooms", "bathrooms", "stories", "parking"].forEach((key) => {
    data[key] = Number(data[key]);
  });

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    });

    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || "Could not make a prediction.");
    }

    document.getElementById("price-result").textContent =
      new Intl.NumberFormat("en-IN", {
        style: "currency",
        currency: "INR",
        maximumFractionDigits: 0
      }).format(result.prediction);

    document.getElementById("result-model").textContent =
      "Model used: " + result.model;

    resultCard.hidden = false;
    resultCard.scrollIntoView({behavior: "smooth", block: "center"});
  } catch (error) {
    errorMessage.textContent = error.message;
    errorMessage.hidden = false;
  } finally {
    button.disabled = false;
    button.querySelector("span").textContent = "Predict house price";
  }
});
