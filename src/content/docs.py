from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DocPage:
    slug: str
    title: str
    summary: str
    section: str
    markdown: str


SECTION_ORDER = ("Getting started", "Core concepts", "Routing", "Views")

PAGES = (
    DocPage(
        slug="getting-started/what-is-nexy",
        title="What is Nexy?",
        summary="A Python framework that serves pages and APIs from one project and one server.",
        section="Getting started",
        markdown="""# What is Nexy?

Nexy is a Python framework that serves pages and APIs from one project and one server.

## One file, one URL

A file under `src/routes/` becomes a URL. A `.nexy` file is a page. A `.py` file is an API endpoint.
The folder path is the URL path, so the project structure reads like the site map.

## Python first

Pages, actions and handlers are Python. A page needs no JavaScript to render. When a part of a page
needs local state, Nexy mounts a React, Vue, Svelte, Solid or Preact component as an island.

## FastAPI underneath

Every API route is a FastAPI route. The schema is available at `/docs`, and an existing FastAPI
router can be mounted when an application grows.

## What to read next

Start with [installation](/docs/getting-started/installation), then follow the
[quick start](/docs/getting-started/quick-start) to create a running project.
""",
    ),
    DocPage(
        slug="getting-started/installation",
        title="Installation",
        summary="Install uv and the Nexy CLI, then check that the CLI is ready.",
        section="Getting started",
        markdown="""# Installation

Install uv, then install the Nexy CLI. No global Python package is needed.

## Check the prerequisites

Use Python 3.13 or later. Check the interpreter uv will use:

```bash
python3 --version
```

## Install uv

On Linux and macOS:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

On Windows:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Install Nexy

Create a project with the CLI:

```bash
uvx nexy new my_app
cd my_app
```

The command writes a runnable project with a pinned lockfile and a local virtual environment.

## Check the installation

Print the CLI version:

```bash
uv run nexy --version
```

Continue with the [quick start](/docs/getting-started/quick-start).
""",
    ),
    DocPage(
        slug="getting-started/quick-start",
        title="Quick start",
        summary="Create a project, run it with live reload, and build it for production.",
        section="Getting started",
        markdown="""# Quick start

Create a project and run it in three commands.

## Create a project

Use the CLI to write the project files:

```bash
uvx nexy new my_app
cd my_app
```

The new directory holds a `src/routes/` folder, a `nexyconfig.py` file and a lockfile.

## Run the project

Start the development server:

```bash
uv run nx dev
```

Open `http://localhost:3000`. The home page is `src/routes/index.nexy`.

## Change a page

Open `src/routes/index.nexy`. The frontmatter between the two bars is Python. The rest is HTML with
Jinja2. Change one heading and save the file: the browser updates without a full restart.

## Add a page

Create `src/routes/about.nexy`. It is served at `/about`. A `.py` file in the same folder serves an
API endpoint at the same path.

## Build for production

Build the project:

```bash
uv run nx build
```

The build writes the generated files under `__nexy__/`. Read
[project structure](/docs/core-concepts/project-structure) to see what each folder is for.
""",
    ),
    DocPage(
        slug="core-concepts/project-structure",
        title="Project structure",
        summary="Know what every folder and file in a Nexy project is for.",
        section="Core concepts",
        markdown="""# Project structure

A Nexy project puts routes, components and configuration in a small, predictable tree.

## The top level

| Path | What it holds |
|---|---|
| `nexyconfig.py` | The settings of the project |
| `pyproject.toml` | Python dependencies and commands |
| `package.json` | Frontend dependencies when a page uses one |
| `src/` | Pages, components, actions and styles |
| `public/` | Static files served from the site root |
| `__nexy__/` | Generated files, never edited by hand |

## Inside src

| Path | What it holds |
|---|---|
| `src/routes/` | Pages and API handlers, one file per URL |
| `src/components/` | Components imported by pages |
| `src/actions/` | Typed functions a page can call |
| `src/globale.css` | Design tokens and base styles |

## One file, one URL

`index.nexy` serves the folder root. `[slug].nexy` serves one variable segment. `[...path].nexy`
serves the remaining segments, slashes included. A name that starts with `_` is ignored.

## What not to edit

Do not edit `__nexy__/`. It is written again on the next build. Change the source under `src/`
instead.
""",
    ),
    DocPage(
        slug="core-concepts/rendering",
        title="Rendering",
        summary="Choose server rendering, islands or client rendering for a page.",
        section="Core concepts",
        markdown="""# Rendering

Nexy renders pages on the server by default and hydrates only the parts that need local state.

## Server pages

A `.nexy` page renders on the server for each request. The browser receives HTML. This is the right
default for content, forms and pages that read data from the server.

## Islands

A component imported into a `.nexy` page can be hydrated in the browser. The `directive` attribute
says when: on load, when visible, when idle or on a media query. The rest of the page stays HTML.

## Client pages

A `.tsx`, `.vue` or `.svelte` file under `src/routes/` is a client route. Set `useCSR = True` in
`nexyconfig.py` when navigation should happen in the browser without a full page load.

## Choose one per project

A project is either server-rendered or client-routed. Mixing the route files of both modes is
rejected before the server starts.
""",
    ),
    DocPage(
        slug="routing/file-based-routing",
        title="File-based routing",
        summary="Turn a file path into a URL without writing a router.",
        section="Routing",
        markdown="""# File-based routing

The file path under `src/routes/` becomes the URL path. No route table is needed.

## Files to URLs

| File | URL |
|---|---|
| `index.nexy` | `/` |
| `about.nexy` | `/about` |
| `blog/index.nexy` | `/blog` |
| `blog/[slug].nexy` | `/blog/a-post` |
| `docs/[...path].nexy` | `/docs/a/page` |

## Pages and handlers

A `.nexy` file is a page. A `.py` file with `GET`, `POST` or another method is an API endpoint. Both
can live in the same folder and share the same path shape.

## Layouts

A `layout.nexy` file wraps every page below it. The root layout owns the `html`, `head` and `body`
tags. A nested layout adds a frame for one part of the site.

## Route groups

A folder in parentheses groups files without appearing in the URL. Use it to share a layout or
dependencies without changing the address.
""",
    ),
    DocPage(
        slug="routing/dynamic-routes",
        title="Dynamic routes",
        summary="Use a variable segment, a catch-all path and route groups.",
        section="Routing",
        markdown="""# Dynamic routes

A variable file name matches one or more URL segments.

## One segment

`blog/[slug].nexy` serves `/blog/a-post`. The value arrives as the `slug` prop of the page. An
annotation such as `int` converts it and rejects a value that cannot be converted.

## Remaining segments

`docs/[...path].nexy` serves `/docs/a/page`. The rest of the URL arrives as one string with the
slashes included.

## Route groups

A folder in parentheses organises files without appearing in the URL. `(marketing)/about.nexy`
still serves `/about`.

## Order of resolution

Nexy reads layouts, dependencies and error pages from the root down to the folder of the page. The
nearest file wins.
""",
    ),
    DocPage(
        slug="views/nexy-pages",
        title="Nexy pages",
        summary="Write a page with Python in the frontmatter and HTML in the template.",
        section="Views",
        markdown="""# Nexy pages

A `.nexy` file holds Python logic, an HTML template and optional styles in one file.

## The three parts

The frontmatter between two `---` lines is Python. Imports resolve at compile time. Declare every
property with `name: prop[type] = default`. The template below uses Jinja2 with `{{ value }}` and
`{% for %}`. A `<style>` block is emitted with the page.

## Components

An imported name that starts with an uppercase letter becomes a tag. Its attributes are passed as
keyword arguments, and children are available as `children` in the component.

## Built-in helpers

`Link`, `Image`, `Audio`, `Video` and `Import` are helper tags. They are always self-closing. Their
content is passed through the `children` argument.

## When to use a page

Use a `.nexy` page for content, form handling and server-rendered views. Add an island only for a
part that needs local state.
""",
    ),
    DocPage(
        slug="views/frontend-pages",
        title="Frontend pages",
        summary="Write a page with React, Vue, Svelte, Solid or Preact.",
        section="Views",
        markdown="""# Frontend pages

A frontend page is a component file under `src/routes/`. One framework is chosen per project.

## Choose a framework

Set `useFF = react()` in `nexyconfig.py`, or use `vue()`, `svelte()`, `solid()` or `preact()`. The
extension of the page follows the framework: `.tsx`, `.vue` or `.svelte`.

## Client routing

Set `useCSR = True` to keep navigation in the browser. The root `layout.tsx` owns the document. A
page is the default export of its file.

## Islands in server mode

With `useCSR = False`, a component imported into a `.nexy` page is an island. Nexy renders it on the
server first, then hydrates it with the directive you choose.

## Shared contracts

Import `Link`, `useAction` and `useFetch` from `@nexy/client`. Use a real `<a>` for an external URL.
Keep server state in props or actions, not in globals.
""",
    ),
)


def all_pages() -> tuple[DocPage, ...]:
    return PAGES


def find_page(slug: str) -> DocPage | None:
    return next((page for page in PAGES if page.slug == slug), None)


def sections() -> tuple[tuple[str, tuple[DocPage, ...]], ...]:
    return tuple(
        (name, tuple(page for page in PAGES if page.section == name))
        for name in SECTION_ORDER
    )


def page_href(page: DocPage) -> str:
    return f"/docs/{page.slug}"


def neighbours(slug: str) -> tuple[DocPage | None, DocPage | None]:
    index = next(
        (position for position, page in enumerate(PAGES) if page.slug == slug), -1
    )
    if index < 0:
        return None, None
    previous = PAGES[index - 1] if index > 0 else None
    following = PAGES[index + 1] if index < len(PAGES) - 1 else None
    return previous, following


def search_pages(query: str) -> tuple[DocPage, ...]:
    words = query.strip().lower().split()
    if not words:
        return ()
    return tuple(
        page
        for page in PAGES
        if all(
            word in f"{page.title} {page.summary} {page.section}".lower()
            for word in words
        )
    )


def heading_id(title: str) -> str:
    return "-".join(title.lower().replace("`", "").split())


def headings(page: DocPage) -> tuple[tuple[str, str], ...]:
    return tuple(
        (heading_id(line[3:].strip()), line[3:].strip())
        for line in page.markdown.splitlines()
        if line.startswith("## ")
    )
