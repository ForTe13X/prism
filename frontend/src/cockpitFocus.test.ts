import { describe, expect, it } from "vitest";
import { mergeFocusLabel, rowIndexOf } from "./cockpitFocus";
import type { CockpitFocus, GraphNode } from "./types";

const node = (id: string, entity_type: string): GraphNode => ({ id, entity_type, row: { _id: id } });

describe("rowIndexOf — exact-instance targeting", () => {
  const nodes = [
    node("station-001", "station"), node("sensor-001", "sensor"),
    node("station-002", "station"), node("station-003", "station"), node("sensor-002", "sensor"),
  ];
  it("returns the node's position AMONG SAME-TYPE nodes (== data row order), not its global index", () => {
    expect(rowIndexOf(nodes, nodes[3])).toBe(2); // station-003 is the 3rd station → row_index 2
    expect(rowIndexOf(nodes, nodes[0])).toBe(0);
    expect(rowIndexOf(nodes, nodes[4])).toBe(1); // sensor-002 is the 2nd sensor → row_index 1
  });
  it("returns -1 for a node not present (stale selection after a graph reload)", () => {
    expect(rowIndexOf(nodes, node("station-999", "station"))).toBe(-1);
  });
});

describe("mergeFocusLabel — keep the instance label across a reverse jump", () => {
  const prev: CockpitFocus = { entityType: "station", rowIndex: 2, label: "STN-003" };
  it("preserves the prior label when the SAME instance is jumped back", () => {
    const next: CockpitFocus = { entityType: "station", rowIndex: 2 }; // reverse jump, no label
    expect(mergeFocusLabel(prev, next)).toEqual({ entityType: "station", rowIndex: 2, label: "STN-003" });
  });
  it("does NOT borrow a label for a different instance", () => {
    expect(mergeFocusLabel(prev, { entityType: "station", rowIndex: 0 }).label).toBeUndefined();
    expect(mergeFocusLabel(prev, { entityType: "sensor", rowIndex: 2 }).label).toBeUndefined();
  });
  it("passes a forward jump (which already has a label) straight through", () => {
    const fwd: CockpitFocus = { entityType: "sensor", rowIndex: 1, label: "SNS-002" };
    expect(mergeFocusLabel(prev, fwd)).toBe(fwd);
  });
  it("handles no prior focus", () => {
    expect(mergeFocusLabel(undefined, { entityType: "station", rowIndex: 0 }).label).toBeUndefined();
  });
});
