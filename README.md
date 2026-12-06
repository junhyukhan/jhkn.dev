# jhkn.dev

Personal blog and digital garden, built with Astro. Notes are written in Obsidian and published to
<https://jhkn.dev>.

## Deploying

**Every push to `main` deploys.** Cloudflare Workers Builds, connected in the Cloudflare dashboard,
builds and deploys the commit; there is no deploy job in `.github/workflows/`. The build is
stateless: it uses the notes committed under `src/content/notes/` and fetches nothing.

On the workstation, `systemctl --user start blog-publish` syncs `publish: true` notes from the vault,
builds, commits and pushes (`ops/publish.sh`); `blog-publish.timer` runs it nightly.
`npm run deploy` still works as a manual fallback and needs a valid `wrangler login`.

## Project Structure

```text
/
├── ops/                  # Workstation publish job (publish.sh + systemd units)
├── scripts/              # Content sync script (iCloud vault → repo)
├── public/
├── src/
│   ├── components/
│   ├── content/
│   ├── layouts/
│   ├── pages/
│   │   └── index.astro
│   ├── styles/
│   └── utils/
└── package.json
```

## Commands

All commands are run from the root of the project, from a terminal:

| Command | Action |
| :--- | :--- |
| `npm install` | Installs dependencies |
| `npm run dev` | Starts local dev server at `localhost:4321` |
| `npm run sync` | Sync notes from the iCloud Obsidian vault into `src/content/` |
| `npm run build` | Build your production site to `./dist/` |
| `npm run preview` | Preview your build locally, before deploying |
| `npm run astro` | Run Astro CLI commands |
| `npm run clean` | Clean `./dist/` |
| `npm run deploy-preview` | Local preview via `wrangler dev` |
| `npm run deploy` | Deploy to Cloudflare Workers by hand (fallback; pushes to `main` deploy on their own) |
| `npm run publish` | Clean, build, and deploy to Cloudflare Workers |

