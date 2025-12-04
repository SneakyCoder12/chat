// backend/routes/chat.js
const express = require("express");
const router = express.Router();
const fs = require("fs");

// Gemini Node.js SDK
const genai = require("@google/generativeai");

// Configure Gemini API key from environment variable
genai.configure({ apiKey: process.env.GEMINI_API_KEY });

// Load RAG documents
const billingRules = fs.readFileSync("./rag/billing_rules.md", "utf8");
const bundlePolicies = fs.readFileSync("./rag/bundle_policies.md", "utf8");
const errors = fs.readFileSync("./rag/errors.md", "utf8");

// POST /chat
router.post("/", async (req, res) => {
  const { message } = req.body;

  try {
    // Create prompt with knowledge base
    const prompt = `You are an AI telecom billing assistant.
Use the following knowledge base to help answer the user query:

Billing Rules:
${billingRules}

Bundle Policies:
${bundlePolicies}

Errors:
${errors}

User: ${message}`;

    // Generate response using Gemini model
    const model = new genai.GenerativeModel("gemini-1.5-flash");
    const response = await model.generateContent({
      prompt: prompt,
      maxOutputTokens: 500
    });

    res.json({ reply: response.content });
  } catch (error) {
    console.error(error);
    res.status(500).json({ error: error.toString() });
  }
});

module.exports = router;
