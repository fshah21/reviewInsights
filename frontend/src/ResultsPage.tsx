import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { type Action, type ReviewPage, SENTIMENTS, type Tag, THEMES, type ThemeCount, type Upload, getActions, getReviews, getSummary, getUpload } from "./api";

const PAGE_SIZE = 25; // the backend must use the same number
const SYMBOL = { positive: "+", negative: "−", neutral: "○" };
const capitalise = (s: string) => s[0].toUpperCase() + s.slice(1);

export default function ResultsPage() {
  const { id = "" } = useParams();
  const [upload, setUpload] = useState<Upload | null>(null);
  const [data, setData] = useState<ReviewPage | null>(null);
  const [theme, setTheme] = useState("");
  const [sentiment, setSentiment] = useState("");
  const [page, setPage] = useState(1);
  const [error, setError] = useState("");
  const [summary, setSummary] = useState<ThemeCount[]>([]);
  const [actions, setActions] = useState<Action[]>([]);

  // Load now, then every 2 seconds until the backend says it has finished.
  useEffect(() => {
    let cancelled = false;
    let timer: number | undefined;

    async function load() {
      try {
        // Status first: if it says "done", the reviews fetched next are complete.
        const status = await getUpload(id);
        const reviews = await getReviews(id, { theme, sentiment, page });
        const { themes } = await getSummary(id);
        const suggested = await getActions(id);
        if (cancelled) return;
        setUpload(status);
        setData(reviews);
        setSummary(themes);
        setActions(suggested.actions);
        setError("");
        if (status.status === "processing") timer = window.setTimeout(load, 2000);
      } catch (err) {
        if (!cancelled) setError((err as Error).message);
      }
    }

    load();
    return () => {
      cancelled = true;
      window.clearTimeout(timer);
    };
  }, [id, theme, sentiment, page]);

  const pages = data ? Math.max(1, Math.ceil(data.total / PAGE_SIZE)) : 1;

  return (
    <main>
      <Link to="/">← Upload another file</Link>
      <h1>Tagged reviews</h1>

      {error && <p role="alert" className="error">{error}</p>}
      {upload?.status === "failed" && (
        <p role="alert" className="error">Tagging stopped: {upload.error ?? "unknown error"}</p>
      )}
      {upload?.status === "processing" && (
        <div className="progress">
          <label htmlFor="progress">Tagged {upload.done} of {upload.total} reviews</label>
          <progress id="progress" value={upload.done} max={upload.total || 1} />
        </div>
      )}
      {!data && !error && <p className="muted">Loading…</p>}

      {data && (
        <>
          {actions.length > 0 && <Actions actions={actions} />}
          {summary.length > 0 && <Summary themes={summary} />}
          <div className="filters">
            <label>
              Theme
              <select value={theme} onChange={(e) => { setTheme(e.target.value); setPage(1); }}>
                <option value="">All</option>
                {THEMES.map((t) => <option key={t} value={t}>{capitalise(t)}</option>)}
              </select>
            </label>
            <label>
              Sentiment
              <select value={sentiment} onChange={(e) => { setSentiment(e.target.value); setPage(1); }}>
                <option value="">All</option>
                {SENTIMENTS.map((s) => <option key={s} value={s}>{capitalise(s)}</option>)}
              </select>
            </label>
            <span className="muted">{data.total.toLocaleString()} {data.total === 1 ? "review" : "reviews"}</span>
          </div>

          <div className="card table">
            <table>
              <thead>
                <tr><th>Date</th><th>Rating</th><th>Review</th><th>Tags</th></tr>
              </thead>
              <tbody>
                {data.items.map((review) => (
                  <tr key={review.review_id}>
                    <td className="nowrap">{review.date}</td>
                    <td className="nowrap">{review.rating} / 5</td>
                    <td>{review.text}</td>
                    <td>{review.tags?.length ? <Tags tags={review.tags} /> : <span className="muted">No tags</span>}</td>
                  </tr>
                ))}
                {data.items.length === 0 && (
                  <tr><td colSpan={4} className="muted">No reviews to show.</td></tr>
                )}
              </tbody>
            </table>
          </div>

          {pages > 1 && (
            <div className="pager">
              <button disabled={page <= 1} onClick={() => setPage(page - 1)}>Previous</button>
              <span>Page {page} of {pages}</span>
              <button disabled={page >= pages} onClick={() => setPage(page + 1)}>Next</button>
            </div>
          )}
        </>
      )}

      <br/>
      <p className="muted">
        The example uses reviews from{" "}
        <a href="https://zenodo.org/records/6583422">A TripAdvisor Dataset for Dyadic Context Analysis</a>{" "}
        (<a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a>), tagged by AI.
      </p>
    </main>
  );
}

function Tags({ tags }: { tags: Tag[] }) {
  return (
    <ul className="tags">
      {tags.map((tag) => (
        <li key={tag.theme + tag.sentiment}>
          <span className={`tag ${tag.sentiment}`}>
            <span aria-hidden="true">{SYMBOL[tag.sentiment]}</span> {capitalise(tag.theme)}
            <span className="sr-only"> {tag.sentiment}</span>
          </span>
          {tag.evidence && <span className="muted">“{tag.evidence}”</span>}
        </li>
      ))}
    </ul>
  );
}

function Summary({ themes }: { themes: ThemeCount[] }) {
  const max = Math.max(...themes.flatMap((t) => [t.negative, t.positive]), 1);
  return (
    <section className="card summary">
      <h2>What customers talk about</h2>
      <p className="muted">Number of reviews, with the most complaints first</p>
      <table>
        <thead>
          <tr><th>Theme</th><th>Complaints</th><th>Praise</th></tr>
        </thead>
        <tbody>
          {themes.map((t) => (
            <tr key={t.theme}>
              <td>{capitalise(t.theme)}</td>
              <td><Bar count={t.negative} max={max} kind="negative" /></td>
              <td><Bar count={t.positive} max={max} kind="positive" /></td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function Bar({ count, max, kind }: { count: number; max: number; kind: "negative" | "positive" }) {
  return (
    <div className="bar-cell">
      <div className={`bar ${kind}`} style={{ width: `${(count / max) * 80}%` }} />
      <span>{count}</span>
    </div>
  );
}

function Actions({ actions }: { actions: Action[] }) {
  return (
    <section className="card actions">
      <h2>Fix these first</h2>
      <p className="muted">Suggested by AI from your reviews. Check the quotes before acting on them.</p>
      <ol>
        {actions.map((a) => (
          <li key={a.theme}>
            <strong>{capitalise(a.theme)}</strong>{" "}
            <span className="muted">{a.complaints} {a.complaints === 1 ? "complaint" : "complaints"}</span>
            <p>{a.action}</p>
            <p className="muted">{a.quotes.map((q) => `“${q}”`).join(" · ")}</p>
          </li>
        ))}
      </ol>
    </section>
  );
}
