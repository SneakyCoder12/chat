const express = require("express");
const router = express.Router();
const data = require("../db/billing.json");

router.get("/:user_id", (req, res) => {
  const { user_id } = req.params;
  const record = data.find(b => b.user_id === user_id);
  res.json(record?.usage || { error: "Usage not found" });
});

module.exports = router;
