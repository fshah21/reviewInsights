import { type FormEvent, useState } from "react";
import { useNavigate } from "react-router-dom";
import { uploadCsv } from "./api";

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
      <p className="muted">Upload your reviews, and AI tags each one by theme and sentiment.</p>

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
          Needs these columns: <code>review_id</code>, <code>rating_review</code>, <code>review_full</code>,{" "}
          <code>date</code>
        </p>
        {error && <p role="alert" className="error">{error}</p>}
        <button disabled={!file || busy}>{busy ? "Uploading…" : "Upload and tag"}</button>
      </form>
    </main>
  );
}
