// TODO(block 2): fetch a single project's artifacts by id.
export default function ProjectDetail({ params }: { params: { id: string } }) {
  return (
    <main style={{ maxWidth: 720, margin: "60px auto", padding: 16 }}>
      <h1>Project {params.id}</h1>
      <p>Artifacts for this project will render here.</p>
    </main>
  );
}
