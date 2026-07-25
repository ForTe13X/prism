"""Read API for the split-from-shared-latent substrate (DESIGN_data_package §11). Deterministic/offline.
The public view strips all eval-only latents; the gate proves the substrate is well-posed + non-leaky."""
from __future__ import annotations

from fastapi import APIRouter

from .benchmark_split import run_split_ablation
from .data_package_split import generate_split, public_view
from .split_convergence import measure_convergence_readiness, run_convergence_result
from .split_gate import run_split_gate

split_router = APIRouter(prefix="/api/split", tags=["split"])


@split_router.get("/view")
def split_view(seed: str = "sp-0") -> dict:
    """One split package as a downstream consumer sees it — two domains of records (eval-only latents
    stripped, NO twin map). Same latent entity looks different across domains (variant transform)."""
    return public_view(generate_split(seed))


@split_router.get("/gate")
def split_gate(seeds: int = 40) -> dict:
    """§6c discriminability gate: oracle recovers the true twins, surface/value matchers are ~chance
    (non-leaky), a z-scored semantic matcher recovers (solvable), twins are sparse. Honest: known-truth
    but CONSTRUCTED coupling — external validity raised, not closed."""
    return run_split_gate([f"sp-{i}" for i in range(max(1, min(seeds, 100)))])   # clamp: bounded public GET


@split_router.get("/ablation")
def split_ablation() -> dict:
    """Axiom-gain on the split substrate (§11b): naive-RAG (raw both-domain records) vs axiom-RAG (the
    deterministic twin resolver pre-joined) on a cross-domain coreference task. Fixtures only — the
    resolver accuracy (LLM-free) is reported too (it bounds axiom-RAG quality)."""
    return run_split_ablation()


@split_router.get("/convergence")
def split_convergence(seeds: int = 40) -> dict:
    """Two-channel MEASURED convergence (OBSERVER §15 P2). `readiness` proves the bench supports a convergence
    test (both channels recover, are independent, fail ~independently); `result` resolves twins by channel 1,
    channel 2, and their AGREEMENT, showing independent-channel agreement RAISES precision (recall traded).
    Honest ceiling: known-truth but CONSTRUCTED coupling — does NOT validate nexus / real discovery."""
    ss = [f"sp-{i}" for i in range(max(1, min(seeds, 100)))]   # clamp: bounded public GET
    return {"readiness": measure_convergence_readiness(ss), "result": run_convergence_result(ss)}
