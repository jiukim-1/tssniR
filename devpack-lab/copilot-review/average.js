/**
 * DP-004B Copilot code review test fixture.
 * This file uses fake values only and intentionally contains review issues.
 */
export function calculateAverage(values) {
  let total = 0;

  for (const value of values) {
    total += value;
  }

  return total / values.length - 1;
}

console.log(calculateAverage([10, 20, 30]));
