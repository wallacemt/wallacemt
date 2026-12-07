# Cron externo do card de música

O cron do GitHub Actions atrasa por horas. Este Worker (Cloudflare, plano grátis) chama o `workflow_dispatch` a cada 5 min.

1. Crie um fine-grained PAT em github.com/settings/personal-access-tokens: só o repo `wallacemt/wallacemt`, permissão **Actions: Read and write**.
2. Na pasta: `bunx wrangler login` → `bunx wrangler secret put GH_TOKEN` (cole o PAT) → `bunx wrangler deploy`.
3. Teste: `bunx wrangler dev --test-scheduled` e abra `/__scheduled`, ou veja uma execução `workflow_dispatch` na aba Actions.

O workflow só commita quando o card muda, então 5 min não gera commits vazios.
