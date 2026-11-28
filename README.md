# Nexy site

This repository is the public site for Nexy. It holds the home page, a documentation reader, task-based navigation, server search and the design tokens for the site.

The full canonical documentation still lives in `NexyPy/nexy/docs`. The first version of this site uses a curated content model in `src/content/docs.py` for its reader. A later step will read the canonical Markdown and its generated translations through a sync script. Documentation prose is proposed in the framework repo, not here.

## Goal

Give Nexy a site at the same quality bar as a studio product site, with the credibility expected from a framework documentation: clear navigation, fast pages, examples that run, accessible UI and measurable quality gates.

The references for documentation structure are `https://appwrite.io/docs` and `https://nexioslabs.com/`: a docs home that acts as a task launcher, a grouped sidebar, search, code examples, an on-this-page outline and a page pager.

The reference for craft is `https://luilka.vercel.app/fr` and its source `Luilka/site`: product storytelling, restrained motion, responsive layout and tests that check the repository itself. Nothing from that site is copied: no text, image, brand or asset.

## What is running now

- A home page built around one promise, one primary action and three ideas.
- A docs home organised by task: start, understand, build, look up.
- Nine documentation pages in four sections, each with one job.
- A server-side search form that works without JavaScript.
- A grouped sidebar, breadcrumb, on-this-page outline and previous and next links.
- A 404 page with search.
- Server-rendered `.nexy` pages with Tailwind CSS tokens in `src/globale.css`.

## Stack

- Nexy 2.12.0, pinned in `pyproject.toml`.
- Python 3.13, pinned in `.python-version`.
- Tailwind CSS and Vite, pinned in `package.json`.
- pnpm as the recommended JavaScript package manager.
- Server rendering by default. No frontend framework is needed to read the site.

## Structure

- `docs/Product/information-architecture.md`: the IA study and site map.
- `docs/UX/audit-accueil.md`: the UX audit done before the views were written.
- `src/content/docs.py`: the curated docs pages and their navigation data.
- `src/components/`: layout, header, footer, sidebar, search form, outline and pager.
- `src/routes/`: home page, root layout, docs layout, docs pages, search and 404.
- `src/globale.css`: design tokens and base styles for rendered Markdown.
- `tests/`: content contract and route behaviour tests.

## Local work

Clone this repository in an isolated directory, never inside the Nexy framework checkout.

```bash
uv sync
pnpm install
uv run nx dev
```

The site answers on `http://localhost:3000`.

## Quality gates

The commands below are the ones the project runs now:

```bash
uv run ruff check src tests nexyconfig.py
uv run ruff format --check src tests nexyconfig.py
uv run nx check
uv run nx test
uv run nx build
```

Current result: 21 tests pass, `nx check` passes and `nx build` passes in 2.1s.

## Roadmap

The open issues in this repo cover the next units: generated translation routes, version selector, code tabs, i18n and locale routing, Vercel deployment, CI checks and sync from the canonical docs.

## Rules

- The maintainer validates. A contributor does not approve or merge their own pull request.
- Every pull request names one issue on its own line with `Closes #N`, `Fixes #N` or `Resolves #N`.
- No fake stars, likes, forks, follows, automated engagement or paid promotion.
- No copied Luilka text, image, brand or asset.
- Documentation prose is proposed in `NexyPy/nexy`, not here.
- One file, one commit, one unit of work.
- Plain ASCII punctuation in code, docs, logs, UI and commit messages.
