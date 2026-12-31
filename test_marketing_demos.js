"use strict";

// Run with Node.js from the repository root. All inputs are synthetic.
// This runner evaluates only the checked-in, standalone portfolio demos.
// It verifies engine assertions and JS syntax, not browser layout or live integrations.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const demos = [
  "marketing-intelligence.html",
  "marketing-attribution-lab.html",
  "b2b-outbound-automation.html",
  "retention-renewal-analytics.html",
];
let total = 0, failed = 0;
for (const file of demos) {
  console.log("\n" + file);
  try {
    const html = fs.readFileSync(path.join(__dirname, file), "utf8");
    const source = (id) => {
      const marker = new RegExp('<script\\s+id="' + id + '">([\\s\\S]*?)<\\/script>');
      const match = html.match(marker);
      if (!match) throw new Error("Missing script: " + id);
      return match[1];
    };
    const context = vm.createContext({ module: { exports: {} } });
    new vm.Script(source("engine"), { filename: file + "#engine" })
      .runInContext(context, { timeout: 2000 });
    new vm.Script(source("ui"), { filename: file + "#ui" });
    const results = new vm.Script("module.exports.tests()")
      .runInContext(context, { timeout: 5000 });
    if (!Array.isArray(results) || !results.length) throw new Error("No test results");
    for (const result of results) {
      total++;
      if (result.pass === true) console.log("  PASS " + result.name);
      else {
        failed++;
        console.error("  FAIL " + result.name + (result.error ? ": " + result.error : ""));
      }
    }
  } catch (error) {
    total++;
    failed++;
    console.error("  ERROR " + error.message);
  }
}
console.log("\n" + (total - failed) + "/" + total + " engine checks passed (UI scripts compiled).");
if (failed) process.exitCode = 1;
