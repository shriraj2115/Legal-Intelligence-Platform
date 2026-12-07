import Keycloak from "keycloak-js";
import { type FormEvent, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";

const identity = new Keycloak({
  url: "http://localhost:8080",
  realm: "litigation-local",
  clientId: "litigation-web",
});
const redirectUri = "http://localhost:5173/";
type Organization = { id: string; name: string; role: string };
type Matter = { id: string; title: string };

async function api<T>(path: string, options?: RequestInit): Promise<T> {
  await identity.updateToken(15);
  if (!identity.token) throw new Error("Session unavailable");
  const headers = new Headers(options?.headers);
  headers.set("Authorization", `Bearer ${identity.token}`);
  const response = await fetch(`/api/v1/organizations${path}`, { ...options, headers });
  if (!response.ok) throw new Error("Workspace request failed");
  return response.json() as Promise<T>;
}

function MatterList({ organization }: { organization: Organization }) {
  const [matters, setMatters] = useState<Matter[] | null>(null);
  const [title, setTitle] = useState("");
  const [message, setMessage] = useState("");
  const [saving, setSaving] = useState(false);
  const path = `/${organization.id}/matters`;

  useEffect(() => {
    const controller = new AbortController();
    api<Matter[]>(path, { signal: controller.signal }).then(setMatters).catch(() => {
      if (!controller.signal.aborted) setMessage("Unable to load assigned matters.");
    });
    return () => controller.abort();
  }, [path]);

  async function createMatter(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!title.trim()) return;
    setSaving(true);
    setMessage("");
    try {
      const created = await api<Matter>(path, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
      setMatters((existing) => [created, ...(existing ?? [])]);
      setTitle("");
    } catch {
      setMessage("Unable to create the matter. Refresh before retrying.");
    } finally {
      setSaving(false);
    }
  }

  return (
    <section aria-labelledby="matters-heading">
      <h2 id="matters-heading">Assigned matters</h2>
      {message && <p role="alert">{message}</p>}
      {matters === null && !message && <p role="status">Loading matters…</p>}
      {matters?.length === 0 && <p>No matters are assigned to you in this organization.</p>}
      {!!matters?.length && <ul>{matters.map((matter) => <li key={matter.id}>{matter.title}</li>)}</ul>}
      {organization.role === "advocate" && matters !== null && (
        <form onSubmit={createMatter}>
          <label htmlFor="title">Matter title</label>
          <div className="row">
            <input id="title" required maxLength={150} value={title} onChange={(e) => setTitle(e.target.value)} />
            <button disabled={saving || !title.trim()}>Create matter</button>
          </div>
        </form>
      )}
    </section>
  );
}

function Workspace() {
  const [organizations, setOrganizations] = useState<Organization[] | null>(null);
  const [active, setActive] = useState("");
  const [failed, setFailed] = useState(false);
  useEffect(() => {
    api<Organization[]>("").then((items) => {
      setOrganizations(items);
      setActive(items[0]?.id ?? "");
    }).catch(() => setFailed(true));
  }, []);
  const organization = organizations?.find((item) => item.id === active);

  return <>
    <button className="sign-out" onClick={() => void identity.logout({ redirectUri }).catch(() => setFailed(true))}>Sign out</button>
    {failed && <p role="alert">The workspace request failed. Refresh to reconnect.</p>}
    {!organizations && !failed && <p role="status">Loading organizations…</p>}
    {organizations?.length === 0 && <p>Your account has no organization memberships.</p>}
    {organization && <>
      <label htmlFor="organization">Organization</label>
      <select id="organization" value={active} onChange={(e) => setActive(e.target.value)}>
        {organizations?.map((item) => <option key={item.id} value={item.id}>{item.name}</option>)}
      </select>
      <MatterList key={organization.id} organization={organization} />
    </>}
  </>;
}

function App() {
  const [status, setStatus] = useState("loading");
  useEffect(() => {
    identity.init({ pkceMethod: "S256", checkLoginIframe: false })
      .then((authenticated) => setStatus(authenticated ? "signed-in" : "signed-out"))
      .catch(() => setStatus("error"));
  }, []);

  return <main>
    <header><h1>Litigation Intelligence</h1><p>Synthetic workspace · contract disputes</p></header>
    {status === "loading" && <p role="status">Connecting to local identity…</p>}
    {status === "error" && <p role="alert">Unable to connect to local identity. Check Keycloak and refresh.</p>}
    {status === "signed-out" && <button onClick={() => void identity.login({ redirectUri }).catch(() => setStatus("error"))}>Sign in</button>}
    {status === "signed-in" && <Workspace />}
  </main>;
}

createRoot(document.getElementById("root")!).render(<App />);
