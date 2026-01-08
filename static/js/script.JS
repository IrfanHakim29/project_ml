function predict() {
    const data = {
        N: Number(document.getElementById("N").value),
        P: Number(document.getElementById("P").value),
        K: Number(document.getElementById("K").value),
        pH: Number(document.getElementById("pH").value),
        rainfall: Number(document.getElementById("rainfall").value),
        temperature: Number(document.getElementById("temperature").value),
        area: Number(document.getElementById("area").value),
        state: document.getElementById("state").value,
        crop_type: document.getElementById("crop_type").value,
        crop: document.getElementById("crop").value
    };

    fetch("/predict_yield", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(res => {
        document.getElementById("result").innerText =
            "Prediksi Yield: " + res.prediction + " ton/ha";
    });
}
