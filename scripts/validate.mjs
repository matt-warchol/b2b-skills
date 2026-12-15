// Checks every skill before release. Run: node scripts/validate.mjs
// - each folder in skills/ has SKILL.md with frontmatter name == folder, a description under 1024 chars
// - each skill has at least one example and is listed in skills.json, and the example path exists
import { readFileSync, readdirSync, existsSync, statSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
const catalog = JSON.parse(readFileSync(join(root, "skills.json"), "utf8"));
const listed = new Map(catalog.skills.map((s) => [s.id, s]));
const errors = [];

const dirs = readdirSync(join(root, "skills")).filter((d) => statSync(join(root, "skills", d)).isDirectory());
for (const dir of dirs) {
  const file = join(root, "skills", dir, "SKILL.md");
  if (!existsSync(file)) { errors.push(`${dir}: no SKILL.md`); continue; }
  const text = readFileSync(file, "utf8");
  const fm = text.match(/^---\n([\s\S]*?)\n---\n/);
  if (!fm) { errors.push(`${dir}: no frontmatter`); continue; }
  const name = fm[1].match(/^name:\s*(.+)$/m)?.[1].trim();
  const desc = fm[1].match(/^description:\s*(.+)$/m)?.[1].trim() ?? "";
  if (name !== dir) errors.push(`${dir}: name "${name}" does not match folder`);
  if (!desc) errors.push(`${dir}: empty description`);
  if (desc.length > 1024) errors.push(`${dir}: description ${desc.length} chars (max 1024)`);
  if (/[<>]/.test(desc)) errors.push(`${dir}: description has angle brackets`);
  const ex = join(root, "skills", dir, "examples");
  if (!existsSync(ex) || !readdirSync(ex).some((f) => f.endsWith(".md"))) errors.push(`${dir}: no examples/*.md`);
  if (!listed.has(dir)) errors.push(`${dir}: missing from skills.json`);
  else if (!existsSync(join(root, listed.get(dir).example))) errors.push(`${dir}: example path in skills.json not found`);
  if (text.split("\n").length > 500) errors.push(`${dir}: SKILL.md over 500 lines`);
}
for (const id of listed.keys()) if (!dirs.includes(id)) errors.push(`skills.json lists ${id} but there is no folder`);
const groups = new Set(catalog.groups.map((g) => g.id));
for (const s of catalog.skills) if (!groups.has(s.group)) errors.push(`${s.id}: unknown group ${s.group}`);

if (errors.length) { console.error(errors.join("\n")); process.exit(1); }
console.log(`OK: ${dirs.length} skills, all with examples and catalog entries.`);
