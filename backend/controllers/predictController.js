const axios = require("axios");

const ML_SERVICE_URL = process.env.ML_SERVICE_URL || "http://localhost:5001";

exports.predict = async (req, res) => {
  try {
    const { N, P, K, pH, rainfall, temperature, area, state, crop_type, crop } =
      req.body;

    // Validate input
    if (
      N === undefined ||
      P === undefined ||
      K === undefined ||
      pH === undefined ||
      rainfall === undefined ||
      temperature === undefined ||
      area === undefined ||
      !state ||
      !crop_type ||
      !crop
    ) {
      return res.status(400).json({ error: "Missing required fields" });
    }

    // Call ML Service
    const response = await axios.post(`${ML_SERVICE_URL}/api/predict`, {
      N,
      P,
      K,
      pH,
      rainfall,
      temperature,
      area,
      state,
      crop_type,
      crop,
    });

    res.json(response.data);
  } catch (error) {
    console.error(
      "Error calling ML service:",
      error.response?.data || error.message
    );

    return res.status(error.response?.status || 500).json({
      error: error.response?.data?.error || "Failed to get prediction",
    });
  }
};
