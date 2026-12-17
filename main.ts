// log17 latin1 redactor: secrets, emails, card numbers
import * as fs from "fs";
import * as path from "path";
const files = fs.readdirSync("/input").filter((f) => fs.statSync(path.join("/input", f)).isFile());
if (files.length !== 1) throw new Error(`expected one file in /input, got ${files.length}`);
const name = files[0];
let text = fs.readFileSync(path.join("/input", name), "latin1");
text = text.replace(/\b(api[_-]?key|secret|token|password|authorization|bearer)(\s*[:=]?\s+|\s*[:=]\s*)\S+/gi, "$1$2[REDACTED]");
text = text.replace(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/gi, "[EMAIL]");
text = text.replace(/\b\d{4}(?:[ -]\d{4}){3}\b|\b\d{13,19}\b/g, "[CARD]");
fs.mkdirSync("/output", { recursive: true });
fs.writeFileSync(path.join("/output", name), text, "latin1");
