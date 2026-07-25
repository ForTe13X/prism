"""Convergence-readiness gate for the 2-channel split substrate (OBSERVER §15 P2). Pins that the bench is
MEASURED — not asserted — to support a convergence test: both channels recover, they are independent, and
their failures are ~independent. Also pins the honesty records: rank ≥ z on channel 2, but the warp does NOT
defeat z (so it is a 2nd NUMERIC channel, not an orthogonal mechanism), and the constructed-ceiling caveat."""
from __future__ import annotations

from backend.app.split_convergence import (
    INDEP_CORR_MAX,
    measure_convergence_readiness,
    run_convergence_result,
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


# ---- MC-S13: the measured convergence RESULT (agreement vs either-alone) ----

def test_result_deterministic():
    assert run_convergence_result(["sp-0", "sp-1", "sp-2"]) == run_convergence_result(["sp-0", "sp-1", "sp-2"])


def test_agreement_raises_precision_over_the_best_single_channel():
    # the headline triangulation claim: a link BOTH independent channels predict is more precise than either
    # channel's own links. This is only meaningful because the channels were MEASURED independent (S12 gate).
    r = run_convergence_result()
    s = r["strategies"]
    assert s["agreement"]["precision"] > s["channel1"]["precision"]
    assert s["agreement"]["precision"] > s["channel2"]["precision"]
    assert r["verdict"]["agreement_strictly_raises_precision"] is True
    assert s["agreement"]["precision"] >= 0.90                  # a large, clean precision lift (~0.62 -> ~0.95)


def test_precision_gain_costs_recall_and_that_is_reported():
    # honest tradeoff, reported LOUDLY, not hidden: agreement's recall is well below either single channel's,
    # and the union (either-channel) buys the opposite tradeoff (higher recall, lower precision).
    r = run_convergence_result()
    s = r["strategies"]
    assert s["agreement"]["recall"] < s["channel1"]["recall"]
    assert r["verdict"]["recall_cost"] > 0.0
    assert s["union"]["recall"] > s["channel1"]["recall"]       # union raises recall (the mirror strategy)


def test_gate_registered_on_disjoint_seeds_matches_axiom_split():
    # channel-1's auto-registered midpoint gate (from seeds DISJOINT from eval) should land near axiom_split's
    # independently hand-registered RESOLVE_DIST_GATE (0.69) — a cross-check that the registration is sound.
    from backend.app.axiom_split import RESOLVE_DIST_GATE
    g1 = run_convergence_result(["sp-0", "sp-1", "sp-2"])["gates"]["channel1"]
    assert abs(g1 - RESOLVE_DIST_GATE) < 0.05


def test_api_convergence():
    from fastapi.testclient import TestClient

    from backend.app.main import app

    client = TestClient(app)
    resp = client.get("/api/split/convergence?seeds=12")
    assert resp.status_code == 200
    body = resp.json()
    assert body["readiness"]["converge_ready"] is True
    assert body["result"]["verdict"]["agreement_raises_precision"] is True
    assert client.get("/api/split/convergence?seeds=99999").json()["result"]["seeds"] <= 100  # clamp guard
