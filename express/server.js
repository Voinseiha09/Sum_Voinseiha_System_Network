const express = require("express");
const cors = require("cors");
const { MongoClient } = require("mongodb");

const PORT = Number(process.env.PORT || 3000);
const MONGO_URL = process.env.MONGO_URL || "mongodb://admin:adminadmin@mongodb:27017";

const app = express();
app.use(cors());
app.use(express.json());

let db = null;

app.get("/", (req, res) => {
  res.json({ message: "Express API is running" });
});

app.get("/health", async (req, res) => {
  try {
    if (db) {
      await db.command({ ping: 1 });
    }
    res.json({ status: "ok", database: db ? "connected" : "disconnected" });
  } catch (err) {
    res.status(500).json({ status: "error", message: err.message });
  }
});

async function connectWithRetry() {
  for (let attempt = 1; attempt <= 15; attempt++) {
    try {
      const client = new MongoClient(MONGO_URL, { serverSelectionTimeoutMS: 3000 });
      await client.connect();
      db = client.db("database");
      await db.command({ ping: 1 });
      console.log("Connected to MongoDB");
      return;
    } catch (err) {
      console.error(`MongoDB connection attempt ${attempt} failed: ${err.message}`);
      if (attempt === 15) throw err;
      await new Promise((resolve) => setTimeout(resolve, 2000));
    }
  }
}

connectWithRetry()
  .then(() => {
    app.listen(PORT, "0.0.0.0", () => {
      console.log(`Express server listening on port ${PORT}`);
    });
  })
  .catch((err) => {
    console.error("Failed to start Express server:", err);
    process.exit(1);
  });
