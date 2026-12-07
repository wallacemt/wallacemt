// Cloudflare Worker: dispara o workflow do card de música a cada 5 min (o cron do GitHub Actions atrasa horas).
// Segredo necessário: GH_TOKEN (fine-grained PAT, só neste repo, permissão "Actions: Read and write").
export default {
  async scheduled(_event, env) {
    const r = await fetch("https://api.github.com/repos/wallacemt/wallacemt/actions/workflows/music-card.yml/dispatches", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${env.GH_TOKEN}`,
        Accept: "application/vnd.github+json",
        "User-Agent": "profile-music-cron",
        "X-GitHub-Api-Version": "2022-11-28",
      },
      body: JSON.stringify({ ref: "main" }),
    });
    if (r.status !== 204) console.log("dispatch falhou", r.status, await r.text());
  },
};
