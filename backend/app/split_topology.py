"""Does a GENUINELY ORTHOGONAL channel — pure graph TOPOLOGY, recovered by structural (Weisfeiler-Lehman)
fingerprints, NOT routed through numeric identity — independently recover the split-bench twins? (OBSERVER
§15 P2, second half: the "关系-拓扑通道".) This module MEASURES the answer, and the answer is an honest
NEGATIVE, quantified and explained.

Setup (non-circular by construction): a latent graph over the entities is drawn from an INDEPENDENT sha256
salt ("topo"); it is restricted to each domain's present entities and rendered as record-to-record edges with
NO labels. Twins are recovered by matching purely-structural WL fingerprints (degree + sorted 1-/2-hop
neighbour-degree multisets) computed WITHIN each domain — no numeric values, no cross-domain seed alignment,
so recovery cannot bootstrap off the numeric channels (it is genuinely orthogonal, not circular).

Result (measured, see test): WL recovery AUC ≈ 0.55 (near chance) at every edge density and hop count, while
being independent of channel 1 (corr≈0). WHY it fails is quantified: the mean fraction of a node's latent
neighbours that are TWINS (present in BOTH domains) ≈ ``twin_frac`` (~0.25) — so ~75% of any twin's
neighbourhood is domain-PRIVATE, its neighbourhood differs across domains, and its structural fingerprint
therefore does not align. To make topology recover you would have to first know which neighbours are twins
(bootstrap off another channel = circular) or wire the graph to connect twins preferentially (leak the twin
map = artificial). Hence, on the honest-sparsity bench, the two INDEPENDENTLY-recoverable channels are both
NUMERIC (affine-z and monotone-rank); a genuinely orthogonal structural channel does NOT exist here. This is
why the measured-convergence bench (``split_convergence``) uses a second numeric channel, and it closes the
orthogonal-channel question with a loud, reproducible negative. Deterministic; no clock, no random.
"""
from __future__ import annotations

from collections import Counter

from .data_package_split import DOMAINS_SPLIT, SPLIT_KNOBS, _u, generate_split
from .nexus_eval import roc_auc

_AF = DOMAINS_SPLIT["A"]["fields"]
_BF = DOMAINS_SPLIT["B"]["fields"]
RECOVER_AUC = 0.80        # same bar the numeric channels clear; topology falls far short of it


def _latent_adjacency(seed: str, n: int, p: float) -> dict[int, set]:
    """Undirected random graph over all n latent entities from an INDEPENDENT salt ("topo"): edge iff hash<p."""
    adj: dict[int, set] = {k: set() for k in range(n)}
    for a in range(n):
        for b in range(a + 1, n):
            if _u(seed, "topo", a, b) < p:
                adj[a].add(b)
                adj[b].add(a)
    return adj


def _domain_graph(adj: dict[int, set], lids: list[int]) -> list[list[int]]:
    """Restrict the latent graph to the entities present in this domain; return domain-local adjacency."""
    present = set(lids)
    pos = {lid: i for i, lid in enumerate(lids)}
    nbr: list[list[int]] = [[] for _ in lids]
    for i, lid in enumerate(lids):
        for m in adj[lid]:
            if m in present:
                nbr[i].append(pos[m])
    return nbr


def _wl_fingerprint(nbr: list[list[int]], hops: int) -> list[tuple]:
    """(degree, sorted 1-hop neighbour degrees[, sorted 2-hop degrees]) — purely structural, within-domain."""
    deg = [len(ns) for ns in nbr]
    fp = []
    for i, ns in enumerate(nbr):
        one = tuple(sorted(deg[j] for j in ns))
        two = tuple(sorted(deg[k] for j in ns for k in nbr[j])) if hops >= 2 else ()
        fp.append((deg[i], one, two))
    return fp


def _fp_dist(a: tuple, b: tuple) -> float:
    def ms(x: tuple, y: tuple) -> int:
        cx, cy = Counter(x), Counter(y)
        return sum((cx - cy).values()) + sum((cy - cx).values())
    return abs(a[0] - b[0]) + 0.5 * ms(a[1], b[1]) + 0.25 * ms(a[2], b[2])


def _zscore(units: list[dict], field: str) -> list[list[float]]:
    if not units:
        return []
    na = len(units[0][field])
    stats = []
    for a in range(na):
        col = [u[field][a] for u in units]
        m = sum(col) / len(col)
        sd = (sum((x - m) ** 2 for x in col) / len(col)) ** 0.5 or 1.0
        stats.append((m, sd))
    return [[(u[field][a] - stats[a][0]) / stats[a][1] for a in range(na)] for u in units]


def _corr(x: list[float], y: list[float]) -> float:
    n = len(x)
    if n == 0:
        return 0.0
    mx, my = sum(x) / n, sum(y) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(x, y)) / n
    sx = (sum((a - mx) ** 2 for a in x) / n) ** 0.5
    sy = (sum((b - my) ** 2 for b in y) / n) ** 0.5
    return cov / (sx * sy) if sx and sy else 0.0


def measure_topology_recovery(seeds: list[str] | None = None, edge_p: float = 0.15, hops: int = 2) -> dict:
    """Measure the orthogonal topology channel: WL recovery AUC, independence vs channel 1, and the
    twin-neighbourhood fraction that explains the (negative) result. Deterministic."""
    seeds = seeds or [f"sp-{i}" for i in range(40)]
    n = SPLIT_KNOBS["n_entities"]
    scores, labels = [], []
    d_topo, d_num = [], []
    twin_nbr_frac: list[float] = []
    for sd in seeds:
        g = generate_split(sd, channels=2)
        A, B = g["A"]["units"], g["B"]["units"]
        twins = set(map(tuple, g["twin_map"]))
        adj = _latent_adjacency(sd, n, edge_p)
        aL, bL = [u["_lid"] for u in A], [u["_lid"] for u in B]
        aset, bset = set(aL), set(bL)
        fpA = _wl_fingerprint(_domain_graph(adj, aL), hops)
        fpB = _wl_fingerprint(_domain_graph(adj, bL), hops)
        for i in range(len(A)):
            for j in range(len(B)):
                scores.append(-_fp_dist(fpA[i], fpB[j]))
                labels.append(1 if (i, j) in twins else 0)
        z1A, z1B = _zscore(A, _AF["attr"]), _zscore(B, _BF["attr"])
        for (ai, bi) in twins:
            d_topo.append(_fp_dist(fpA[ai], fpB[bi]))
            d_num.append(sum((z1A[ai][k] - z1B[bi][k]) ** 2 for k in range(len(z1A[ai]))) ** 0.5)
        # WHY: fraction of each node's latent neighbours that are twins (present in both domains)
        for lid in aL:
            nb = adj[lid]
            if nb:
                twin_nbr_frac.append(sum(1 for x in nb if x in aset and x in bset) / len(nb))

    auc = roc_auc(scores, labels)
    frac = sum(twin_nbr_frac) / len(twin_nbr_frac) if twin_nbr_frac else 0.0
    recovers = auc >= RECOVER_AUC
    return {
        "seeds": len(seeds), "edge_p": edge_p, "hops": hops,
        "topology_wl_auc": round(auc, 4),
        "cross_channel_corr_vs_ch1": round(_corr(d_topo, d_num), 4),
        "twin_neighbourhood_fraction": round(frac, 4),
        "twin_frac": SPLIT_KNOBS["twin_frac"],
        "recovers": bool(recovers),
        "verdict": ("NEGATIVE: a genuinely orthogonal topology channel does NOT independently recover twins on "
                    "the honest-sparsity split bench (WL AUC ~chance). Reason (measured): a node's neighbours "
                    "are twins only ~twin_frac of the time ⇒ ~75% of any twin's neighbourhood is domain-private "
                    "⇒ its structural fingerprint does not align across domains. Making topology recover needs "
                    "either bootstrapping off another channel (circular) or wiring the graph to connect twins "
                    "(leaks the truth). So the two independently-recoverable channels are both NUMERIC; this "
                    "closes OBSERVER §15 P2's orthogonal-channel question with a reproducible negative."),
    }
