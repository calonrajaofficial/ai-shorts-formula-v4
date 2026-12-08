// AI Shorts Formula v4 — Lock Hook, Caption & Retention.
// A compact, repeatable formula for making AI Shorts of 60 seconds or
// under, applied beat by beat to the example Short "I Let My AI Farm a
// Testnet While I Slept". Writes the formula to /output/entry.txt.
// Runs on Node 22, no dependencies.
//
// The hook is a template, not a filled-in example: bracketed slots such
// as [alarm HH:MM] and $[a]->$[b] are filled fresh for each new Short.
// Beat-map numbers are video seconds; the @HH:MM marks after swap, stake
// and claim are the overnight clock times the agent acted, not video
// minutes. The three locks (hook, caption, retention) repeat into the
// next Short in the series.

import { mkdirSync, writeFileSync } from "node:fs";

export const FORMULA =
  "HOOK 0-2s: [alarm HH:MM] $[a]->$[b]; '[claim]' Loop:'[Q]?' " +
  "Caps: word-by-word Anton bold low; $/time yellow=money/time. " +
  "Beats 30s: 3 swap@02:00, 9 stake@03:30, 15 claim@05:00, 20 fail: gas ate it, " +
  "25 balance, 28 ask->loop. " +
  "Tools: Pika+11Labs+CapCut 9:16 cut/2s. Locks repeat.";

export function buildFormula(): string {
  if (FORMULA.length < 1 || FORMULA.length > 280) {
    throw new Error(
      `formula is ${FORMULA.length} characters, must be 1-280`,
    );
  }
  return FORMULA;
}

const invokedAsScript = process.argv[1]?.endsWith("main.ts") ?? false;
if (invokedAsScript) {
  const formula = buildFormula();
  mkdirSync("/output", { recursive: true });
  writeFileSync("/output/entry.txt", formula, "utf8");
  console.log(`wrote /output/entry.txt (${formula.length} characters)`);
}
