const express = require("express");
const cors = require("cors");
require("dotenv").config();

const chatRoute = require("./routes/chat");
const billingRoute = require("./routes/billing");
const usageRoute = require("./routes/usage");
const disputeRoute = require("./routes/dispute");

const app = express();
app.use(cors());
app.use(express.json());

app.use("/api/chat", chatRoute);
app.use("/api/billing", billingRoute);
app.use("/api/usage", usageRoute);
app.use("/api/dispute", disputeRoute);

app.listen(5000, () => console.log("Server running on port 5000"));
