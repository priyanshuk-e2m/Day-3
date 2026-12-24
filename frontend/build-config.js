const fs = require("fs");

const base = process.env.API_BASE || "http://127.0.0.1:8000";
fs.writeFileSync("config.js", `window.API_BASE = ${JSON.stringify(base)};\n`);
