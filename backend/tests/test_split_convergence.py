"""Convergence-readiness gate for the 2-channel split substrate (OBSERVER §15 P2). Pins that the bench is
MEASURED — not asserted — to support a convergence test: both channels recover, they are independent, and
their failures are ~independent. Also pins the honesty records: rank ≥ z on channel 2, but the warp does NOT
defeat z (so it is a 2nd NUMERIC channel, not an orthogonal mechanism), and the constructed-ceiling caveat."""
from __future__ import annotations

from backend.app.split_convergence import (
    INDEP_CORR_MAX,
    measure_convergence_readiness,
)


def test_deterministic():
    assert measure_convergence_readiness(["sp-0", "sp-1", "sp-2"]) == measure_convergence_readiness(
        ["sp-0", "sp-1", "sp-2"]
    )


def test_both_channels_recover_and_bench_is_convergence_ready():
    r = measure_convergence_readiness()
    assert r["checks"]["channel1_recovers(>=0.80)"] is True
    assert r["checks"]["channel2_recovers(>=0.80)"] is True
    assert r["checks"]["channels_independent(|corr|<=0.20)"] is True
    assert r["checks"]["failures_approx_independent(joint<=indep+0.05)"] is True
    assert r["converge_ready"] is True


def test_channels_are_measured_independent():
    # the load-bearing property: triangulation only means something if the channels' errors are independent.
    # MEASURED, not assumed — the per-twin cross-channel distance correlation is ~0.
    r = measure_convergence_readiness()
    assert abs(r["cross_channel_corr"]) <= INDEP_CORR_MAX


def test_honest_record_rank_beats_z_but_z_is_not_defeated():
    # channel 2 is best recovered by RANK, but the monotone warp only DEGRADES z-score, it does not defeat it —
    # so channel 2 is a 2nd NUMERIC channel, NOT an orthogonal mechanism. Both facts are kept in the numbers.
    r = measure_convergence_readiness()
    assert r["channel2_rank_auc"] >= r["channel2_zscore_auc"]     # rank is the natural (>=) matcher
    assert r["channel2_zscore_auc"] >= 0.70                       # ...but z still clearly recovers (not ~chance)


def test_failure_disjointness_reported_not_assumed():
    r = measure_convergence_readiness()
    mr = r["miss_rate"]
    # both the observed joint-miss and the independence expectation are reported so the claim is auditable
    assert 0.0 <= mr["joint_observed"] <= 1.0
    assert 0.0 <= mr["joint_if_independent"] <= 1.0
    # channel 2 is a weaker HARD resolver than its AUC suggests (mutual-best is stricter than ranking) — kept honest
    assert mr["channel2"] > mr["channel1"]


def test_constructed_ceiling_caveat_is_present():
    note = measure_convergence_readiness(["sp-0", "sp-1"])["note"]
    assert "CONSTRUCTED" in note and "nexus" in note            # does NOT validate nexus / real discovery
