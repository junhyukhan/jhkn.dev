# jhkn-dev — docs

**Read this first.** The current state of jhkn-dev, plus an index of everything under `docs/`.

## Status — resume here

<!-- What's true right now, and what to pick up next. This is *state*: rewrite it in place,
     don't append history (history lives in decisions/). -->

**Active again since 2026-11-26, in small pieces.** Notes publish on their own: a workstation job
(`ops/publish.sh`, `blog-publish.timer`) syncs `publish: true` notes from the vault nightly, commits
and pushes, and **every push to `main` deploys** through Cloudflare Workers Builds, configured in the
dashboard (settled 2026-12-07, see [`decisions/cloudflare-deployment.md`](decisions/cloudflare-deployment.md)).

Recent site work: an RSS feed of writing only, page descriptions with canonical URLs and Open Graph,
and a home page that leads with recent writing. The `/graph` page was removed on 2026-12-07 because it
isn't needed right now; its last version (restyled to match the site) is commit `4e07b95`.

The Vite 8 / Cloudflare-plugin upgrade is still **deferred**: this repo has no Astro adapter, so it
never touches the Vite/Workers seam (same record).

**Next up:** add oxlint (approved, independent of the upgrade; `npm run build` is still the only
check). Then, if wanted, rebuild the wiki-link side panel. Both in [`backlog.md`](backlog.md).

## Index

- **`decisions/`** — design decisions & specs, one file per topic, each a **verbatim ask +
  Discussion** (copy `decisions/TEMPLATE.md` to start one). The append-only record of *why*
  things are the way they are.
  - [`decisions/cloudflare-deployment.md`](decisions/cloudflare-deployment.md) — no Astro adapter,
    so `@cloudflare/vite-plugin` is absent and the Vite/Workers seam is unreachable from here;
    Vite 8 upgrade deferred 2026-09-21. Pushes to `main` deploy via dashboard-side Workers Builds
    (settled 2026-12-07).
  - [`decisions/content-pipeline.md`](decisions/content-pipeline.md) — notes are committed to git,
    not fetched from R2 at build time; the build fetches nothing.
- **[`backlog.md`](backlog.md)** — deferred, non-blocking work. State, rewritten in place.

<!-- Add state singletons here as the repo grows — one file each, rewritten in place:
- **`roadmap.md`** — phases / what's planned
- **`scope.md`** — what's in and out
- **`data-model.md`** — schema reference
-->
