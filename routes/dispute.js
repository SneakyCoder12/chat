const express = require("express");
const router = express.Router();

router.post("/", (req, res) => {
  const { user_id, issue } = req.body;

  res.json({
    status: "submitted",
    ticket_id: Math.floor(Math.random() * 999999),
    message: `Dispute for user ${user_id} created for: ${issue}`
  });
});

module.exports = router;
