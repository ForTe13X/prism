// Pure helpers behind the decision-trilogy stitch (graph ⇄ sim ⇄ policy on ONE instance). Extracted so the
// cross-tab focus logic is unit-testable in isolation — the components just wire these up.
import type { CockpitFocus, GraphNode } from "./types";

/** The row_index the sim/policy API wants for a graph node = its position AMONG SAME-TYPE nodes. The graph's
 *  node order equals the entity's data-row order (verified invariant against /api/data), so this index targets
 *  the exact instance. Returns -1 if the node isn't found (stale selection after a graph reload). */
export function rowIndexOf(nodes: GraphNode[], node: GraphNode): number {
  return nodes.filter((n) => n.entity_type === node.entity_type).findIndex((n) => n.id === node.id);
}

/** Reverse jumps (sim/policy → graph) carry {entityType, rowIndex} but no display label. Keep the previous
 *  instance's label when it's the SAME instance being walked, so the breadcrumb keeps reading e.g. "STN-003"
 *  instead of falling back to the entity label. A forward jump that already has a label passes through. */
export function mergeFocusLabel(prev: CockpitFocus | undefined, next: CockpitFocus): CockpitFocus {
  if (next.label) return next;
  const sameInstance = prev && prev.entityType === next.entityType && prev.rowIndex === next.rowIndex;
  return sameInstance ? { ...next, label: prev.label } : next;
}
