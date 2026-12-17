import { type FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { uploadCsv } from "./api";

const EXAMPLE_ID = "d47ea268-5e33-4039-8a74-d652899d79e3";

export default function UploadPage() {
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (!file) return;
    setBusy(true);
    setError("");
    try {
      const { upload_id } = await uploadCsv(file);
      navigate(`/uploads/${upload_id}`);
    } catch (err) {
      setError((err as Error).message);
      setBusy(false);
    }
  }

  return (
    <main className="narrow">
      <h1>See what your customers are saying</h1>
      <p>AI reads your restaurant reviews, then shows what customers complain about and what to fix first.</p>
      <Link className="button" to={`/uploads/${EXAMPLE_ID}`}>See an example</Link>

      <form onSubmit={submit} className="card">
        <label htmlFor="file">Reviews file (CSV)</label>
        <input
          id="file"
          type="file"
          accept=".csv,text/csv"
          onChange={(e) => {
            setFile(e.target.files?.[0] ?? null);
            setError("");
          }}
        />
        <p className="muted">
          Needs these columns: <code>review_id</code>, <code>review</code>, <code>rating</code>, <code>date</code>. Uses the
          first 50 reviews.
        </p>
        <p className="muted">Your reviews are saved, so don't upload anything private.</p>
        {error && <p role="alert" className="error">{error}</p>}
        <button disabled={!file || busy}>{busy ? "Uploading…" : "Upload and tag"}</button>
      </form>
    </main>
  );
}
