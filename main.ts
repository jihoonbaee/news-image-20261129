import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const encoded = readFileSync(join(root, "entry.png.b64"), "ascii").trim();
const image = Buffer.from(encoded, "base64");
if (image.toString("base64") !== encoded) {
  throw new Error("entry.png.b64 must contain one canonical base64 line");
}
if (image.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
  throw new Error("The shipped image must be a PNG");
}
const output = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(output, { recursive: true });
writeFileSync(join(output, "entry.png"), image);
