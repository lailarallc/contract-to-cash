import { describe, it, expect } from "vitest";
import { formatDollars } from "./chartConstants";

describe("formatDollars", () => {
  it("formats millions", () => {
    expect(formatDollars(1_500_000)).toBe("$1.5M");
    expect(formatDollars(17_400_000)).toBe("$17.4M");
  });

  it("formats thousands", () => {
    expect(formatDollars(1_000)).toBe("$1K");
    expect(formatDollars(55_000)).toBe("$55K");
    expect(formatDollars(999_999)).toBe("$1000K");
  });

  it("formats small values", () => {
    expect(formatDollars(0)).toBe("$0");
    expect(formatDollars(42)).toBe("$42");
    expect(formatDollars(999)).toBe("$999");
  });

  it("handles the million boundary", () => {
    expect(formatDollars(1_000_000)).toBe("$1.0M");
  });
});
