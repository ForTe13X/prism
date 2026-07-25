import { describe, expect, it } from "vitest";

// OBSERVER §15 P0-3 (zero-dependency fallback): the summary panels are never render-tested, so a "tidy the
// copy" edit could silently delete a load-bearing caveat with CI green. Numbers are API-locked elsewhere;
// this locks the caveat TEXT at the source level — a tripwire against accidental softening, not a proof.
// Uses Vite's import.meta.glob raw import (no node:fs ⇒ no new devDep, type-checked via vite/client).
const SRC = import.meta.glob("./*.tsx", { query: "?raw", import: "default", eager: true }) as Record<string, string>;
const nexus = SRC["./NexusView.tsx"];
const axiom = SRC["./AxiomGainView.tsx"];
// Strip /* */ and whole-line // comments so a caveat that survives only inside a comment can't satisfy the
// tripwire — the strings must appear in RENDERED JSX, not a doc-comment (anchored // avoids eating "https://" etc.)
const stripComments = (s: string) => s.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
const sim = SRC["./SimView.tsx"];
const axiomRendered = stripComments(axiom);
const simRendered = stripComments(sim);

describe("caveat-text tripwire", () => {
  it("NexusView keeps collapse + ceiling + single-view + dual-control caveats", () => {
    expect(nexus).toContain("非生产证据"); // overall honest boundary
    expect(nexus).toContain("塌"); // Track-1 real-calibration collapse
    expect(nexus).toContain("单数据集多视图"); // §8j real-coupling boundary (was dropped — P0-2a)
    expect(nexus).toContain("rewire"); // §14 dual-control disclosure (was a construct-swap — P0-1b)
    expect(nexus).toContain("天花板"); // card ② ceiling banner (P0-2b)
  });

  it("the win card never renders without a ceiling (≥3 is-caveat cards)", () => {
    expect((nexus.match(/is-caveat/g) || []).length).toBeGreaterThanOrEqual(3);
  });

  it("AxiomGainView keeps the synthetic + token-only honest boundary", () => {
    expect(axiom).toContain("合成"); // small-scale synthetic data
    expect(axiom).toContain("token"); // local models $=0 ⇒ token-only cost axis
  });

  it("the H2 money-moment (③) keeps its Tier-2 frontier + structural-flat caveats", () => {
    // the genuine-frontier GPT-5.5 point is a browser-captured, non-reproducible Tier-2 single point — these
    // strings must ride with it where the eye lands, never softened into a clean "law" (OBSERVER P1 audit fix).
    // Asserted against the COMMENT-STRIPPED source so a caveat that survives only in a comment can't pass.
    expect(axiomRendered).toContain("浏览器抓取"); // Tier-2 provenance (chip + verdict)
    expect(axiomRendered).toContain("不可复现"); // not re-runnable against a pinned model
    expect(axiomRendered).toContain("未测 token"); // H2b is UNMEASURED for the frontier point (token not exposed by web UI)
    expect(axiomRendered).toContain("Spearman"); // read the directional rank corr, not the brittle monotone bool
    expect(axiomRendered).toContain("内点、非更强模型"); // qwen3.6 wobble is RENDERED + disclosed, not pruned (DON'T #4)
    expect(axiomRendered).toContain("推断"); // the flat-line's frontier continuation is inference (drawn dashed), not measured
  });

  it("SimView keeps the past-vs-future honesty split (realized history is never blurred into the forecast)", () => {
    // The decision-story 'past' leg (OBSERVER §15 P2) draws one instance's realized history BESIDE its
    // forecast band. §5 honesty: the two must never糊成 a "measured forecast". Lock both labels at the source
    // so a "tidy the copy" edit can't drop the realized-frames tag or soften the not-measured forecast label.
    expect(simRendered).toContain("近况"); // the past leg exists (recent already-happened frames)
    expect(simRendered).toContain("实际"); // past frames tagged REALIZED — distinct from the projected band
    expect(simRendered).toContain("非实测"); // the forecast stays labeled NOT-measured
    expect(simRendered).toContain("确定性合成示意"); // ...deterministic-synthetic projection, never a real prediction
  });

  it("the deepseek API corroboration point discloses its $≠0-freeze + prompt-JSON provenance", () => {
    // deepseek is a REPRODUCIBLE point at gemma-31b's (TIED) capability, produced from a one-time PAID API freeze
    // with prompt-JSON (no strict schema) — those construction differences must ride with it, never silently merged
    expect(axiomRendered).toContain("付费冻结"); // $≠0 to produce (serve-time $0), not a free-local point
    expect(axiomRendered).toContain("prompt-JSON"); // no response_format ⇒ different construction vs strict-schema locals
    expect(axiomRendered).toContain("response_format"); // names WHY (the model supports none)
    expect(axiomRendered).toContain("实测"); // the win: H2b token saving is MEASURED on a real API, not inferred
  });

  it("the ④ convergence panel keeps its triangulation + not-orthogonal + recall-cost caveats", () => {
    // OBSERVER §15 P2: independent-channel AGREEMENT raises precision — but (a) the 2nd channel is still a
    // NUMERIC channel (rank≳z, the warp only degrades z), never an orthogonal mechanism, and (b) the precision
    // lift COSTS recall. Both must ride on-screen so the result can't be softened into "convergence solved".
    expect(axiomRendered).toContain("三角测量"); // agreement = measured triangulation, not an assertion
    expect(axiomRendered).toContain("非正交机制"); // channel 2 honest limit: 2nd numeric channel, not orthogonal
    expect(axiomRendered).toContain("recall 掉"); // the precision lift's recall COST is shown, not hidden
  });
});
