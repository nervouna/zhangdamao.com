# Repository Guidelines

## Project Structure & Module Organization

This is a Pelican-powered personal static site.

- `content/posts/`: blog posts in Markdown. Each post should include Pelican metadata such as `Title`, `Lang`, `Date`, `Slug`, `Category`, `Tags`, and `Summary`. `Lang` is `en` or `zh`.
- `content/pages/`: standalone pages such as `about.md`.
- `content/images/` and `content/extra/`: static assets. Favicons and touch icons are mapped through `pelicanconf.py`. The icons are drawn from the site mark by `scripts/build-icons.py`.
- `themes/ignore-the-blueprint/`: active custom theme, including Jinja templates, CSS and the self-hosted Latin web font.
- `plugins/plates/`: gives every article a "plate", three overlapping circles placed by its date (month sets the medium circle's clock position, day sets the small one's). Templates print it as inline SVG via `article.plate`.
- `plugins/og_cards/`: renders a social preview card for every article into `output/og/<slug>.png` at build time, showing its title and plate. Add an `Image:` metadata field (a site-relative path or a full URL) to a post to use its own picture instead. Pages and index pages share `og/default.png`.
- `plugins/title_font/`: subsets Glow Sans SC down to the Chinese characters that appear in headings and writes it to `output/theme/fonts/` as WOFF2. Body text uses system fonts. The subset is cached in `.cache/title_font/`.
- `plugins/i18n/`: splits the site by language. English listings stay on the existing URLs; Chinese listings are written under `/zh/`. The first visit follows the browser language, and the header switch stores a manual choice.
- `plugins/fonts/`: source fonts shared by `og_cards` and `title_font`.
- `output/`: generated site output. Treat as build artifact.
- `scripts/build-pages.sh`: Cloudflare Pages production build entry point.

## Build, Test, and Development Commands

Set up dependencies with:

```bash
mise install
uv sync --locked
```

Common commands:

```bash
make html                 # Build the static site into output/
make devserver PORT=8000  # Rebuild and serve locally with live reload
make serve PORT=8000      # Serve without regeneration
make clean                # Remove output/
```

Use `make publish` only when `publishconf.py` exists and is intentionally configured.

## Coding Style & Naming Conventions

Keep Markdown metadata consistent with existing posts. Use lowercase, hyphenated slugs and filenames, for example `content/posts/optimizing-zsh-config-on-mac.md`.

Bilingual posts are two files with the same `Date`: `<slug>.md` (`Lang: en`) and `<slug>-cn.md` (`Lang: zh`, slug also ends in `-cn`). The header language switch moves between the pair. A post with no translation stays in its own language edition.

Theme edits should follow the style described at the top of `themes/ignore-the-blueprint/static/css/style.css`: cool white ground, straight lines and right angles, heavy rules for real breaks, and vermilion as the only interface colour. Circles (the site mark and the plates) are the one exception, and blue and yellow appear in plates only. Keep templates simple and avoid unrelated formatting churn.

## Writing Style

- Chinese text uses 「」 for quotes, with a space between Chinese and Latin words or numbers.
- State the post's own argument in the opening paragraph; keep background and summaries of other people's writing short and later.
- No parallelism or antithesis built for effect, and no filler transitions. Sharp is fine, ornamental is not.
- Read any cited article in full before paraphrasing it, and check its title, author and date against the source.
- The author edits drafts directly on the PR branch. Fetch and fast-forward before every edit, and keep their wording.
- To turn a voice memo into a post, use the `draft-post-from-recording` skill in `.claude/skills/`.

## Testing Guidelines

There is no dedicated test suite in this repository. For all content, template, or config changes, run:

```bash
make html
```

For visual or layout changes, also run a local server and inspect the affected pages:

```bash
make devserver PORT=8000
```

CI runs a stricter build; run it before pushing:

```bash
uv run pelican content -s publishconf.py -o output --fatal warnings
```

`publishconf.py` disables draft output, so a post with `Status: draft` is not rendered on Cloudflare previews or in production. To preview a post on a PR, leave the draft status off; nothing is published until the PR merges.

## Commit & Pull Request Guidelines

Use concise imperative commit messages with a type prefix, matching recent history:

```text
doc: update about projects
fix: unescape HTML entities in mail post code blocks
chore: switch to custom theme and fix Makefile pelican path
```

Allowed types include `feat`, `fix`, `doc`, `chore`, `refactor`, `test`, and `style`.

Pull requests should include a short summary, verification steps such as `make html`, and screenshots for visual theme changes.

Merging to `main` deploys to production through Cloudflare Pages within a few minutes. Every PR branch gets a preview at `https://<branch-with-slashes-as-dashes>.zhangdamao-com.pages.dev`. Cloudflare cuts the branch part to 28 characters, so take the exact address from its comment on the PR. Preview builds use root-relative URLs (see `publishconf.py`), so they show the branch's own theme. Articles live at `/blog/YYYY/MM/DD/<slug>`. The Chinese blog index is `/zh/`.

Squash-merge PRs with the title `<type>: <summary> (#N)`. Merge only when the author asks.

## Security & Configuration Tips

Do not commit secrets, API keys, or local `.env` files.
