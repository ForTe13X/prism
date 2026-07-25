import { useEffect, useMemo, useState } from "react";
import AxiomGainView from "./AxiomGainView";
import { fetchData, fetchTimeline } from "./api";
import NexusView from "./NexusView";
import OntologyGraph from "./OntologyGraph";
import PolicyView from "./PolicyView";
import SimView from "./SimView";
import { frameLabel, stepUnit } from "./time";
import { mergeFocusLabel } from "./cockpitFocus";
import type { CockpitFocus, Entity, Row, Spec, Temporal, View } from "./types";
import { renderWidget } from "./widgets";

// Synthetic tab ids for the built-in graph (P2), simulation (P3) and policy-comparison (P3.5) views.
// Never collide with a spec view id (those are plain slugs), so they live alongside the spec's views.
const GRAPH_TAB = "__prism_graph__";
const SIM_TAB = "__prism_sim__";
const POLICY_TAB = "__prism_policy__";
// A spec-INDEPENDENT lab view: the cross-domain nexus metric runs on its own two domains (INFRA × LIBRARY),
// not the current spec, so this tab shows the same experiment regardless of the selected domain.
const NEXUS_TAB = "__prism_nexus__";
// Another spec-independent lab view: the axiom-gain research result (structured semantic foundation vs RAG).
const AXIOM_TAB = "__prism_axiomgain__";

function EntityCard({ entity, row }: { entity: Entity; row: Row }) {
  const idAttr = entity.attributes.find((a) => a.semantic_type === "identifier");
  const rest = entity.attributes.filter((a) => a !== idAttr);
  return (
    <div className="pr-card">
      <div className="pr-card-head">
        <span className="pr-card-icon">{entity.icon ?? "◆"}</span>
        <span className="pr-card-title">{idAttr ? String(row[idAttr.name]) : String(row._id)}</span>
      </div>
      <dl className="pr-card-body">
        {rest.map((attr) => (
          <div className="pr-field" key={attr.name}>
            <dt>{attr.label}</dt>
            <dd>{renderWidget(attr, row[attr.name])}</dd>
          </div>
        ))}
      </dl>
    </div>
  );
}

function EntityTable({ entity, rows }: { entity: Entity; rows: Row[] }) {
  return (
    <div className="pr-table-wrap">
      <table className="pr-table">
        <thead>
          <tr>
            {entity.attributes.map((a) => (
              <th key={a.name}>{a.label}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={String(row._id)}>
              {entity.attributes.map((a) => (
                <td key={a.name}>{renderWidget(a, row[a.name])}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

// The replay slider: one shared frame across every widget. Domain-agnostic — it only knows the
// {frames, now, step} axis the spec declared, never anything about the domain itself.
function ReplaySlider({
  timeline,
  frame,
  onFrame,
  playing,
  onTogglePlay,
}: {
  timeline: Temporal;
  frame: number;
  onFrame: (f: number) => void;
  playing: boolean;
  onTogglePlay: () => void;
}) {
  const { frames, now, step } = timeline;
  const max = frames - 1;
  const nowPct = max > 0 ? (now / max) * 100 : 0;
  return (
    <div className="pr-replay">
      <button
        className="pr-play"
        onClick={onTogglePlay}
        aria-label={playing ? "暂停" : "播放"}
        title={playing ? "暂停" : "逐帧播放"}
      >
        {playing ? "⏸" : "▶"}
      </button>
      <div className="pr-replay-track">
        <input
          className="pr-range"
          type="range"
          min={0}
          max={max}
          step={1}
          value={frame}
          aria-label="回放帧"
          onChange={(e) => onFrame(Number(e.target.value))}
        />
        <span className="pr-now-mark" style={{ left: `${nowPct}%` }} title="现在" />
      </div>
      <div className="pr-replay-meta">
        <span className="pr-frame-label">{frameLabel(frame, now, step)}</span>
        <span className="pr-frame-count">
          帧 {frame} / {max} · 每帧 1 {stepUnit(step)}
        </span>
      </div>
    </div>
  );
}

function ViewPanel({ spec, view, frame }: { spec: Spec; view: View; frame?: number }) {
  const entity = useMemo(() => spec.entities.find((e) => e.type === view.entity), [spec, view]);
  const [rows, setRows] = useState<Row[] | null>(null);
  const [error, setError] = useState<string>("");

  // Show the loader only when the dataset itself changes (domain / entity). Frame changes keep the
  // previous rows on screen and swap them in when the new frame arrives — no flicker while scrubbing.
  useEffect(() => {
    setRows(null);
    setError("");
  }, [spec.id, view.entity]);

  useEffect(() => {
    let cancelled = false;
    fetchData(spec.id, view.entity, frame)
      // clear any prior error on success — otherwise one transient failure mid-scrub would latch
      // the error screen even as later frames fetch fine.
      .then((r) => {
        if (cancelled) return;
        setError("");
        setRows(r);
      })
      .catch((e) => !cancelled && setError(String(e)));
    return () => {
      cancelled = true;
    };
  }, [spec.id, view.entity, frame]);

  if (!entity) return <p className="pr-muted">spec 中无实体 “{view.entity}”。</p>;
  if (error) return <p className="pr-error">加载失败:{error}</p>;
  if (!rows) return <p className="pr-muted">加载中…</p>;

  return (
    <>
      <p className="pr-view-meta">
        {entity.icon} {entity.label} · {rows.length} 行 · 布局 <code>{view.layout}</code> · 控件由各属性的
        <code> semantic_type </code>自动决定
      </p>
      {view.layout === "table" ? (
        <EntityTable entity={entity} rows={rows} />
      ) : (
        <div className="pr-grid">
          {rows.map((row) => (
            <EntityCard key={String(row._id)} entity={entity} row={row} />
          ))}
        </div>
      )}
    </>
  );
}

export default function Cockpit({ spec }: { spec: Spec }) {
  const [activeId, setActiveId] = useState(spec.views[0]?.id);
  const [timeline, setTimeline] = useState<Temporal | null>(null);
  const [frame, setFrame] = useState(0);
  const [playing, setPlaying] = useState(false);
  // cross-tab deep link: an entity picked in the ontology graph can jump into the sim/policy tab preselected
  const [simFocus, setSimFocus] = useState<CockpitFocus | undefined>(undefined);
  const [policyFocus, setPolicyFocus] = useState<CockpitFocus | undefined>(undefined);
  const [graphFocus, setGraphFocus] = useState<CockpitFocus | undefined>(undefined);
  // the specific instance currently being "walked" across why/future/compare — drives the breadcrumb
  const [focusInstance, setFocusInstance] = useState<CockpitFocus | undefined>(undefined);
  // reverse jumps (from sim/policy) may omit the display label — keep the prior one if the instance matches
  const withLabel = (f: CockpitFocus): CockpitFocus => mergeFocusLabel(focusInstance, f);
  const jumpToGraph = (f: CockpitFocus) => { const g = withLabel(f); setFocusInstance(g); setGraphFocus(g); setActiveId(GRAPH_TAB); };
  const jumpToSim = (f: CockpitFocus) => { const g = withLabel(f); setFocusInstance(g); setSimFocus(g); setActiveId(SIM_TAB); };
  const jumpToPolicy = (f: CockpitFocus) => { const g = withLabel(f); setFocusInstance(g); setPolicyFocus(g); setActiveId(POLICY_TAB); };

  // reset to the first view whenever the domain (spec) changes
  useEffect(() => setActiveId(spec.views[0]?.id), [spec.id]);

  // load the replay axis for this domain; park the slider at `now` and stop any playback
  useEffect(() => {
    let cancelled = false;
    setPlaying(false);
    setTimeline(null);
    fetchTimeline(spec.id)
      .then((t) => {
        if (cancelled) return;
        setTimeline(t);
        setFrame(t.now);
      })
      .catch(() => !cancelled && setTimeline(null));
    return () => {
      cancelled = true;
    };
  }, [spec.id]);

  // playback: advance one frame at a time, looping back to the start at the end
  const frames = timeline?.frames ?? 1;
  useEffect(() => {
    if (!playing || frames <= 1) return;
    const id = setInterval(() => setFrame((f) => (f + 1 >= frames ? 0 : f + 1)), 700);
    return () => clearInterval(id);
  }, [playing, frames]);

  const isGraph = activeId === GRAPH_TAB;
  const isSim = activeId === SIM_TAB;
  const isPolicy = activeId === POLICY_TAB;
  const isNexus = activeId === NEXUS_TAB;
  const isAxiom = activeId === AXIOM_TAB;
  const view = isGraph || isSim || isPolicy || isNexus || isAxiom ? undefined : spec.views.find((v) => v.id === activeId) ?? spec.views[0];
  const hasAxis = !!timeline && timeline.frames > 1;
  const showGraphTab = spec.entities.length > 0;
  const showSimTab = spec.entities.some((e) =>
    e.attributes.some((a) => a.semantic_type === "metric" || a.semantic_type === "gauge" || a.semantic_type === "timeseries"),
  );

  return (
    <section className="pr-cockpit">
      {/* the replay slider scrubs the PAST; the sim/policy views are about the FUTURE, so hide it there */}
      {hasAxis && !isSim && !isPolicy && (
        <ReplaySlider
          timeline={timeline}
          frame={frame}
          onFrame={(f) => {
            setPlaying(false);
            setFrame(f);
          }}
          playing={playing}
          onTogglePlay={() => setPlaying((p) => !p)}
        />
      )}
      <nav className="pr-tabs">
        {spec.views.map((v) => (
          <button
            key={v.id}
            className={v.id === view?.id ? "pr-tab is-active" : "pr-tab"}
            onClick={() => setActiveId(v.id)}
          >
            {v.title}
          </button>
        ))}
        {showGraphTab && (
          <button key={GRAPH_TAB} className={isGraph ? "pr-tab is-active" : "pr-tab"} onClick={() => setActiveId(GRAPH_TAB)}>
            🕸 本体图谱
          </button>
        )}
        {showSimTab && (
          <button key={SIM_TAB} className={isSim ? "pr-tab is-active" : "pr-tab"} onClick={() => setActiveId(SIM_TAB)}>
            🔮 预测·仿真
          </button>
        )}
        {showSimTab && (
          <button key={POLICY_TAB} className={isPolicy ? "pr-tab is-active" : "pr-tab"} onClick={() => setActiveId(POLICY_TAB)}>
            🧭 策略对比
          </button>
        )}
        <button key={NEXUS_TAB} className={isNexus ? "pr-tab is-active" : "pr-tab"} onClick={() => setActiveId(NEXUS_TAB)}>
          ✦ 跨域 nexus
        </button>
        <button key={AXIOM_TAB} className={isAxiom ? "pr-tab is-active" : "pr-tab"} onClick={() => setActiveId(AXIOM_TAB)}>
          ⚖ axiom-gain
        </button>
      </nav>
      {focusInstance && (isGraph || isSim || isPolicy) && (() => {
        const fe = spec.entities.find((e) => e.type === focusInstance.entityType);
        if (!fe) return null;
        const name = focusInstance.label ?? fe.label;   // the exact instance (e.g. STN-001), else the entity label
        return (
          <div className="pr-breadcrumb">
            <span className="pr-bc-label">走查 <b>{fe.icon} {name}</b>:</span>
            {showGraphTab && (
              <button className={isGraph ? "pr-bc-chip is-active" : "pr-bc-chip"} aria-current={isGraph ? "page" : undefined} onClick={() => jumpToGraph(focusInstance)}>🕸 关系</button>
            )}
            {showSimTab && (
              <button className={isSim ? "pr-bc-chip is-active" : "pr-bc-chip"} aria-current={isSim ? "page" : undefined} onClick={() => jumpToSim(focusInstance)}>🔮 未来</button>
            )}
            {showSimTab && (
              <button className={isPolicy ? "pr-bc-chip is-active" : "pr-bc-chip"} aria-current={isPolicy ? "page" : undefined} onClick={() => jumpToPolicy(focusInstance)}>🧭 对比</button>
            )}
            <button className="pr-bc-clear" onClick={() => setFocusInstance(undefined)} title="清除聚焦">✕</button>
          </div>
        );
      })()}
      {isAxiom ? (
        <AxiomGainView />
      ) : isNexus ? (
        <NexusView />
      ) : isPolicy && showSimTab ? (
        <PolicyView spec={spec} entityFocus={policyFocus} onJumpToGraph={jumpToGraph} />
      ) : isSim && showSimTab ? (
        <SimView spec={spec} entityFocus={simFocus} onJumpToGraph={jumpToGraph} />
      ) : isGraph && showGraphTab ? (
        <OntologyGraph
          spec={spec}
          frame={hasAxis ? frame : undefined}
          focus={graphFocus}
          onJumpToSim={jumpToSim}
          onJumpToPolicy={jumpToPolicy}
        />
      ) : view ? (
        <ViewPanel spec={spec} view={view} frame={hasAxis ? frame : undefined} />
      ) : (
        <p className="pr-muted">该 spec 未定义视图。</p>
      )}
    </section>
  );
}
