export function ArtifactCard({ type, content }: { type: string; content: string }) {
  return (
    <article style={{ border: "1px solid #ddd", borderRadius: 8, padding: 12, marginBottom: 12 }}>
      <h3 style={{ textTransform: "capitalize" }}>{type}</h3>
      <pre style={{ whiteSpace: "pre-wrap" }}>{content}</pre>
    </article>
  );
}
