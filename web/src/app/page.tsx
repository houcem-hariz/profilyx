export default function Home() {
  const apiBase =
    process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";

  return (
    <main
      style={{
        maxWidth: 720,
        margin: "4rem auto",
        padding: "0 1.5rem",
        fontFamily:
          "ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif",
        lineHeight: 1.5,
      }}
    >
      <p style={{ letterSpacing: "0.08em", textTransform: "uppercase", opacity: 0.6 }}>
        Profilyx
      </p>
      <h1 style={{ fontSize: "2rem", margin: "0.5rem 0 1rem" }}>
        Your profile, your matches, and what still separates you from the role.
      </h1>
      <p>
        W1 foundations scaffold. Auth, upload, and offer screens come next.
      </p>
      <ul>
        <li>
          API docs:{" "}
          <a href="http://localhost:8000/docs">http://localhost:8000/docs</a>
        </li>
        <li>
          Health:{" "}
          <a href={`${apiBase}/health`}>{`${apiBase}/health`}</a>
        </li>
        <li>
          Contract: <code>docs/api-contract.md</code>
        </li>
      </ul>
    </main>
  );
}
