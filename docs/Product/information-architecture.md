# Nexy site information architecture

## Why this study exists

The site must answer two questions for a developer: what Nexy is, and where to find one exact answer. The structure below follows what people come to do, not how the framework code is organised.

## References reviewed

| Site | What it does well | What Nexy should take |
|---|---|---|
| Appwrite docs | A docs home that acts as a task launcher, a quick start matrix, grouped sidebar, capability cards, API and advanced sections, on-this-page outline, FAQ | Task-first docs home, one page per question, clear path from quick start to guide to reference |
| Nexios docs | Search, version selector, grouped sidebar, code tabs, previous and next pager | Reader aids and the shape of a documentation page |
| Luilka site | Product storytelling, restrained motion, i18n, tests and repository checks | Quality bar and the habit of checking the site itself |

No text, image, brand or asset is copied from these sites.

## Rules

- One page, one job. If a page has two jobs, split it.
- Three levels is a ceiling for navigation depth.
- The nav label, the page title, the first heading and the URL say the same thing.
- The first sentence answers the title question.
- Group by task: start, understand, build, then look up.
- A reader reaches the quick start from the home page in one click.
- A reader reaches any docs page from `/docs` in at most two clicks.

## Site map

| URL | Job |
|---|---|
| `/` | Say what Nexy is, show the primary action, and give a path into the docs |
| `/docs` | Help the reader choose a path: quick start, concept, guide or reference |
| `/docs/getting-started/what-is-nexy` | Explain what Nexy is and what it is built on |
| `/docs/getting-started/installation` | Install uv and the Nexy CLI, then check the version |
| `/docs/getting-started/quick-start` | Create and run a first project |
| `/docs/core-concepts/project-structure` | Name each folder and file a reader will meet |
| `/docs/core-concepts/rendering` | Choose server rendering, islands or client rendering |
| `/docs/routing/file-based-routing` | Turn a file path into a URL |
| `/docs/routing/dynamic-routes` | Use `[slug]`, `[...path]` and route groups |
| `/docs/views/nexy-pages` | Write a page with Python and Jinja2 |
| `/docs/views/frontend-pages` | Write a page with a frontend framework |
| `/docs/search` | Find a page by the words a person would type |

## Top navigation

- Docs
- Quick start
- Guides
- Reference
- GitHub

The primary action on the home page and in the header is "Read the quick start". The header uses text links and one button. It does not use a decorative glyph as a separator.

## Docs sidebar

| Section | Pages |
|---|---|
| Getting started | What is Nexy, Installation, Quick start |
| Core concepts | Project structure, Rendering |
| Routing | File-based routing, Dynamic routes |
| Views | Nexy pages, Frontend pages |

A future API Reference section will carry generated endpoints. It does not exist yet, so no link points to it.

## Docs page template

- Breadcrumb: Docs, section, page title.
- One `h1` with the page title.
- One summary sentence under the title.
- The answer in small sections with task headings.
- A code block with the language and a copy action where a command is given.
- On-this-page outline on wide screens.
- Previous and next page links at the end.
- A search field in the docs header that submits to `/docs/search`.

## States

| State | Behaviour |
|---|---|
| First visit | The home page shows one primary action and no signup wall |
| Empty search | Say that no page matched and link back to `/docs` |
| Missing page | A 404 page with a link to `/docs` and the search field |
| Slow phone | Server-rendered HTML, no framework needed to read a page |
| Long code | A scrollable code block with a visible language label |
| No JavaScript | Navigation, search and reading all work through links and forms |

## Out of scope

- Fake stars, likes, forks, follows or automated engagement.
- Copying Luilka prose, media, brand or layout.
- Rewriting the canonical docs in this repository.
- Version links before a version archive exists.
