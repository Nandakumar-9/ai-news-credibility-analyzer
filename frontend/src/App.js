import React, { useState } from "react";
import axios from "axios";
import "./App.css";
import { toast } from "sonner";
import {
  Shield,
  Brain,
  AlertTriangle,
  Newspaper,
  Zap,
  Search,
  FileText,
  ChevronRight
} from "lucide-react";
import {
  RadarChart,
  Radar,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
  Tooltip,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Cell
} from "recharts";

// ── Icon map for score cards ───────────────────────
// Based on your current App.js structure :contentReference[oaicite:0]{index=0}
const CARD_META = {
  prediction: { icon: Zap, color: "#f0b429" },
  credibility: { icon: Shield, color: "#22c55e" },
  bias: { icon: Brain, color: "#a78bfa" },
  clickbait: { icon: AlertTriangle, color: "#f97316" },
  source: { icon: Newspaper, color: "#38bdf8" }
};

// ── Custom Radar tooltip ───────────────────────────
const RadarTooltip = ({ active, payload }) => {
  if (active && payload?.length) {
    return (
      <div className="chart-tooltip">
        <span className="ct-label">{payload[0].payload.metric}</span>
        <span className="ct-value">{payload[0].value}</span>
      </div>
    );
  }
  return null;
};

// ── Custom Bar tooltip ─────────────────────────────
const BarTooltip = ({ active, payload, label }) => {
  if (active && payload?.length) {
    return (
      <div className="chart-tooltip">
        <span className="ct-label">{label}</span>
        <span className="ct-value">{payload[0].value}</span>
      </div>
    );
  }
  return null;
};

function App() {
  const [url, setUrl] = useState("");
  const [articleText, setArticleText] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async () => {
    if (!url && !articleText) {
      toast.warning("Please enter a URL or article text.");
      return;
    }

    setLoading(true);

    try {
      const response = await axios.post(
        "http://127.0.0.1:5000/analyze",
        {
          url,
          text: articleText
        }
      );

      setResult(response.data);
      toast.success("Analysis complete.");
    } catch (error) {
      console.error(error);
      toast.error("Failed to analyze article. Is the server running?");
    }

    setLoading(false);
  };

  // ── Radar chart data ─────────────────────────────
  const radarData = result
    ? [
        {
          metric: "Credibility",
          value: result.credibility_score ?? 0
        },
        {
          metric: "Bias",
          value: result.bias_score ?? 0
        },
        {
          metric: "Clickbait",
          value: result.clickbait_score ?? 0
        },
        {
          metric: "Source",
          value: result.source_score ?? 0
        }
      ]
    : [];

  // ── Bar chart data ───────────────────────────────
  const barData = result
    ? [
        {
          name: "Credibility",
          value: result.credibility_score ?? 0,
          color: "#22c55e"
        },
        {
          name: "Bias",
          value: result.bias_score ?? 0,
          color: "#a78bfa"
        },
        {
          name: "Clickbait",
          value: result.clickbait_score ?? 0,
          color: "#f97316"
        },
        {
          name: "Source",
          value: result.source_score ?? 0,
          color: "#38bdf8"
        }
      ]
    : [];

  // ── Score cards ──────────────────────────────────
  const scoreCards = result
    ? [
        {
          label: "Prediction",
          value: result.prediction,
          key: "prediction"
        },
        {
          label: "Credibility",
          value: result.credibility_score,
          key: "credibility"
        },
        {
          label: "Bias Score",
          value: result.bias_score,
          key: "bias"
        },
        {
          label: "Clickbait",
          value: result.clickbait_score,
          key: "clickbait"
        },
        {
          label: "Source Score",
          value: result.source_score,
          key: "source"
        }
      ]
    : [];

  return (
    <div className="page-bg">
      <div className="container">

        {/* ── Header ───────────────────────────── */}
        <header className="site-header">
          <div className="header-badge">INTEL</div>
          <h1>News Credibility Analyzer</h1>
          <p className="header-sub">
            AI-powered fact verification &amp; bias detection
          </p>
        </header>

        {/* ── URL Input ─────────────────────────── */}
        <div className="input-group">
          <label className="input-label">Article URL</label>
          <input
            type="text"
            placeholder="https://example.com/article"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
          />
        </div>

        {/* ── Manual Text Input ─────────────────── */}
        <div className="input-group">
          <label className="input-label">Or paste article text</label>
          <textarea
            placeholder="Paste the full article content here..."
            value={articleText}
            onChange={(e) => setArticleText(e.target.value)}
          />
        </div>

        {/* ── Analyze Button ────────────────────── */}
        <button
          className="analyze-btn"
          onClick={handleAnalyze}
          disabled={loading}
        >
          {loading ? (
            <span className="btn-inner">
              <span className="spinner" />
              Analyzing...
            </span>
          ) : (
            <span className="btn-inner">
              <Zap size={16} strokeWidth={2.5} />
              Analyze Article
            </span>
          )}
        </button>

        {/* ── Results ───────────────────────────── */}
        {result && (
          <div className="result-section">

            {/* ── Final Verdict Card (NEW) ─────── */}
            <div className="final-verdict-card">
              <h2> Final Verdict</h2>
              <p className="final-verdict-text">
                {result.final_verdict}
              </p>
            </div>

            {/* ── Header Row ───────────────────── */}
            <div className="result-header">
              <h2>Analysis Report</h2>

              <div
                className={`verdict-badge ${
                  result.prediction?.toLowerCase().includes("suspicious")
                    ? "verdict-fake"
                    : "verdict-real"
                }`}
              >
                {result.prediction?.toLowerCase().includes("suspicious") ? (
                  <AlertTriangle size={12} strokeWidth={2.5} />
                ) : (
                  <Shield size={12} strokeWidth={2.5} />
                )}

                {result.prediction}
              </div>
            </div>

            {/* ── Score Cards ─────────────────── */}
            <div className="score-grid">
              {scoreCards.map(({ label, value, key }) => {
                const meta = CARD_META[key];
                const Icon = meta.icon;

                const barWidth =
                  typeof value === "number"
                    ? `${Math.min(value, 100)}%`
                    : "60%";

                return (
                  <div className="card" key={key}>
                    <div className="card-header-row">
                      <div
                        className="card-icon-wrap"
                        style={{
                          "--icon-color": meta.color
                        }}
                      >
                        <Icon size={16} strokeWidth={2} />
                      </div>

                      <div className="card-label">{label}</div>
                    </div>

                    <div
                      className="card-value"
                      style={{ color: meta.color }}
                    >
                      {value}
                    </div>

                    <div className="card-bar">
                      <div
                        className="card-bar-fill"
                        style={{
                          width: barWidth,
                          background: `linear-gradient(
                            90deg,
                            ${meta.color},
                            ${meta.color}99
                          )`
                        }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>

            {/* ── Charts ───────────────────────── */}
            <div className="charts-row">

              {/* Radar */}
              <div className="chart-box">
                <div className="box-header">
                  <span className="box-icon-lucide">
                    <Search size={15} strokeWidth={2} />
                  </span>
                  <h3>Score Radar</h3>
                </div>

                <ResponsiveContainer width="100%" height={260}>
                  <RadarChart data={radarData}>
                    <PolarGrid stroke="#1e2d45" />
                    <PolarAngleAxis
                      dataKey="metric"
                      tick={{
                        fill: "#94a3b8",
                        fontSize: 11
                      }}
                    />
                    <PolarRadiusAxis
                      domain={[0, 100]}
                      tick={{
                        fill: "#475569",
                        fontSize: 9
                      }}
                    />
                    <Radar
                      dataKey="value"
                      stroke="#f0b429"
                      fill="#f0b429"
                      fillOpacity={0.18}
                    />
                    <Tooltip content={<RadarTooltip />} />
                  </RadarChart>
                </ResponsiveContainer>
              </div>

              {/* Bar */}
              <div className="chart-box">
                <div className="box-header">
                  <span className="box-icon-lucide">
                    <Brain size={15} strokeWidth={2} />
                  </span>
                  <h3>Score Breakdown</h3>
                </div>

                <ResponsiveContainer width="100%" height={260}>
                  <BarChart data={barData}>
                    <XAxis dataKey="name" />
                    <YAxis domain={[0, 100]} />
                    <Tooltip content={<BarTooltip />} />

                    <Bar dataKey="value">
                      {barData.map((entry, index) => (
                        <Cell
                          key={index}
                          fill={entry.color}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* ── Why Flagged ─────────────────── */}
            <div className="explanation-box">
              <div className="box-header">
                <span className="box-icon-lucide">
                  <AlertTriangle size={15} strokeWidth={2} />
                </span>
                <h3>Why Flagged?</h3>
              </div>

              <ul>
                {result.explanation.map((item, index) => (
                  <li key={index}>
                    <ChevronRight
                      size={13}
                      className="li-icon"
                    />
                    {item}
                  </li>
                ))}
              </ul>
            </div>

            {/* ── Article Preview ─────────────── */}
            <div className="preview-box">
              <div className="box-header">
                <span className="box-icon-lucide">
                  <FileText size={15} strokeWidth={2} />
                </span>
                <h3>Article Preview</h3>
              </div>

              <p>{result.article_preview}</p>
            </div>
          </div>
        )}

        {/* ── Footer ─────────────────────────── */}
        <footer className="site-footer">
          AI analysis — always verify with primary sources
        </footer>
      </div>
    </div>
  );
}

export default App;