const express = require("express");
const router = express.Router();
const data = require("../db/billing.json");

router.get("/:user_id", (req, res) => {
  const { user_id } = req.params;
  const record = data.find(b => b.user_id === user_id);
  res.json(record || { error: "No billing data found" });
});

module.exports = router;
