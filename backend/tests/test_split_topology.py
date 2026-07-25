"""Locks the HONEST NEGATIVE (OBSERVER §15 P2, second half): a genuinely orthogonal topology channel — pure
graph structure recovered by Weisfeiler-Lehman fingerprints, NOT routed through numeric identity — does NOT
independently recover the split-bench twins, because a twin's neighbourhood is mostly domain-private. This is
why the measured-convergence bench uses a second NUMERIC channel; a negative worth pinning so it can't quietly
be re-spun as a win."""
from __future__ import annotations

from backend.app.split_topology import RECOVER_AUC, measure_topology_recovery


def test_deterministic():
    assert measure_topology_recovery(["sp-0", "sp-1"]) == measure_topology_recovery(["sp-0", "sp-1"])


def test_topology_channel_does_not_recover_it_is_near_chance():
    r = measure_topology_recovery()
    assert 0.45 <= r["topology_wl_auc"] <= 0.65      # near chance — far below the RECOVER_AUC bar
    assert r["topology_wl_auc"] < RECOVER_AUC
    assert r["recovers"] is False


def test_the_negative_is_explained_by_domain_private_neighbourhoods():
    # the measured REASON: a node's neighbours are twins only ~twin_frac of the time ⇒ ~75% domain-private ⇒
    # the structural fingerprint can't align across domains. Pin that the explanation tracks twin_frac.
    r = measure_topology_recovery()
    assert abs(r["twin_neighbourhood_fraction"] - r["twin_frac"]) < 0.06


def test_topology_is_orthogonal_independent_just_not_recoverable():
    # it IS genuinely orthogonal (independent of the numeric channel) — the point is that orthogonal-but-
    # independent is not enough: it also has to RECOVER, and here it doesn't.
    r = measure_topology_recovery()
    assert abs(r["cross_channel_corr_vs_ch1"]) <= 0.20


def test_verdict_states_the_negative_and_the_circularity_trap():
    v = measure_topology_recovery(["sp-0", "sp-1"])["verdict"]
    assert "NEGATIVE" in v and "circular" in v       # names the trap that a "fix" would fall into
