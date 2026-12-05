# lp-deploy-sample

A tiny FastAPI backend + Vite frontend used to test [LogicPacks Deploy](https://logicpacks.io/deploy).

```bash
logicpacks deploy login cloudflare     # token stays on your machine
logicpacks deploy login logicpacks --email you@example.pk --accept-terms
logicpacks deploy                      # frontend -> your Cloudflare Pages, backend -> LogicPacks Deploy
```

The frontend reads the backend URL from `VITE_API_URL`, which `logicpacks deploy` sets at build time.
