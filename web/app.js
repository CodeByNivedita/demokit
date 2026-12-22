// FIXTURE: deliberate JavaScript defects for CodeGuard AI's JS rules.

export function describe(value) {
  // BUG (JS001): typeof never returns "undefiend".
  if (typeof value === "undefiend") {
    return "missing";
  }
  return typeof value;
}

export function isMissing(score) {
  // BUG (JS002): NaN never equals itself.
  return score === NaN;
}

export function pick(options) {
  let chosen;
  // BUG (COND001): assignment inside the condition.
  if (chosen = options.fallback) {
    return chosen;
  }
  return options.first;
}
