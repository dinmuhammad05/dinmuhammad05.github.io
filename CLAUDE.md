# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Personal portfolio for Dinmuhammad, a static site served by GitHub Pages (`.nojekyll`, custom domain in `CNAME`). The site is in four languages: **Uzbek (Latin script)** is the primary one and lives at the root (`/`); Russian, English and Tajik (Cyrillic) live under `/ru/`, `/en/`, `/tg/` with the same paths and slugs. Commit messages and code comments are in Uzbek — keep them in Uzbek and use the typographic apostrophe `‘` / `’` as the existing text does (e.g. `Qo‘llab-quvvatlash`, `sun’iy`).

## Build

```sh
python3 build.py
```

No dependencies (standard library only), no tests, no linter. The script prints `tayyor: N sahifa` on success. There is no dev server; to preview, serve the repo root with any static server (e.g. `python3 -m http.server`) — pages use root-absolute paths (`/style.min.css`, `/assets/...`), so opening files directly from disk won't render correctly.

## Architecture

The site is generated, and **the generated output is committed** (GitHub Pages serves the repo root as-is):

- `data.py` — all content: `SITE` (name, URLs, contact handles, SEO `keywords`, search-console verification codes), `SERVICES`, `SUPPORT`, `SKILLS`/`SKILL_LEVELS` (the `/konikmalar/` page; also feeds `Person.knowsAbout`), `FAQ`, `PROJECTS`, `POSTS`, `RESUME` (the `/rezyume/` page: experience, education, languages, and `more` — projects that have no page of their own; it also lists every entry of `PROJECTS` and feeds `Person.worksFor`/`alumniOf`).
- `build.py` — renders `data.py` into HTML with f-strings. `page()` is the shared layout (head/meta/OG tags, nav, footer, theme toggle, and the "nudge" contact popup JS); `build_index`, `build_project`, `build_skills`, `build_resume`, `build_blog_index`, `build_post`, `build_404` produce page bodies.
- `i18n/` — translations. `uz.py` holds the Uzbek interface strings (`UI`); `ru.py`, `en.py`, `tg.py` each hold the same `UI` keys plus `CONTENT`, a translation of `data.py` keyed by position (services, skills, FAQ) or slug (projects, posts). `i18n/__init__.py` merges `CONTENT` onto a copy of `data.py`; a missing or structurally different piece (other list lengths) falls back to Uzbek and `build.py` prints an `ogohlantirish:` line. `build.py` renders every language with the same functions: `use(lang)` rebinds the globals (`SITE`, `PROJECTS`, `T`...), `L(path)` adds the language prefix to internal links, `t(key)` formats a UI string.
- `style.css` — the only hand-written stylesheet. `build.py` minifies it into `style.min.css`, which is what pages link. The link carries a content hash (`style.min.css?v=…`) so browsers and the Pages CDN never pair new HTML with a cached old stylesheet.

Generated files — **never edit by hand**; change `data.py`/`build.py`/`style.css` and rebuild, then commit source and output together:
`index.html`, `404.html`, `konikmalar/index.html`, `rezyume/index.html`, `loyihalar/<slug>/index.html`, `blog/index.html`, `blog/<slug>/index.html`, the same tree under `ru/`, `en/`, `tg/`, `sitemap.xml`, `robots.txt`, `llms.txt`, `llms-full.txt`, `style.min.css`.

When you add or change Uzbek content in `data.py` or a string in `i18n/uz.py`, add the same change to `ru.py`, `en.py` and `tg.py` (same list lengths and order), then rebuild and make sure no `ogohlantirish:` lines are printed. In translations keep `{placeholders}` and the HTML tags (`<b>` in project summaries, `<strong>`/`<a>` in `hero_lead`/`skills_where`). The blog courses themselves are Uzbek-only; translated post pages say so (`course_lang_note`).

Header on small screens: at ≤960px the six nav links collapse into a hamburger button (`.burger`) that opens them as a full-width list under the header; the language button and theme toggle stay in the header row. The collapse applies only under `html.js` (the head script adds the class), so without JavaScript the links stay in a horizontally scrollable row. The header must fit on one row down to 320px in all four languages; re-check that after adding or renaming a nav item.

Language plumbing: every page gets `hreflang` alternates (+ `x-default` = Uzbek) and a language switcher (`lang_menu()`, `.lang`) linking to the same page in the other languages — four always-visible buttons on wide screens, a globe button with a popover at ≤1040px. Switching keeps the reading position: the page script stores "which structural block is under the header, and how far into it" in `sessionStorage` (`lang-pos`) and restores it on the target page, which works because every language renders the same DOM structure (keep it that way: language-only blocks must not match the `SEL` selector list in that script). `sitemap.xml` lists every URL with `xhtml:link` alternates. GitHub Pages serves one `/404.html` for all paths, so it is Uzbek with links to the other homepages. `llms.txt` stays Uzbek and lists the other language homepages.

Discoverability (search engines and AI assistants): every page gets schema.org JSON-LD via `ld()` (a shared `Person` node plus page-specific `WebSite`/`ProfilePage`, `CreativeWork`, `Blog`/`BlogPosting`, `BreadcrumbList`); `llms.txt`/`llms-full.txt` are markdown summaries built from `data.py`; `robots.txt` explicitly allows the AI crawlers in `AI_BOTS`.

Things to know when editing content:

- Most strings are HTML-escaped via `E()`, but project `summary` is inserted raw (it intentionally contains `<b>` tags); it's also stripped to plain text for the meta description.
- A project's `site` is either `(href, label)` or `None`; when `None`, `site_label` is shown as plain text instead.
- `SERVICES[*].examples` are project slugs and must exist in `PROJECTS`. `SERVICES[*].icon` must be a key in `SERVICE_ICONS` in `build.py`.
- Project pages link prev/next cyclically in `PROJECTS` order; the homepage shows the first 3 `POSTS`.
- Blog "posts" are summary pages; each links out via `url` to a separate course site hosted elsewhere under the same GitHub Pages account.
- If `SITE["whatsapp"]` is empty, WhatsApp buttons fall back to GitHub (`second_contact()`).
- Renaming or removing a slug leaves the old generated directory behind — delete it manually.
- The resume page has an outline (`.cv-toc`): a sticky left column on wide screens, a sticky horizontal chip bar at ≤1040px; the page script highlights the section in view. `html` already has `scroll-padding-top: 80px`, so section `scroll-margin-top` values are small corrections, not the full header height.
- The resume PDFs in `assets/rezyume/` (one per language, linked from the "download PDF" button) are printed from the built `/rezyume/` pages with the `@media print` rules in `style.css`. `build.py` does not produce them: after changing anything the resume shows (`RESUME`, `PROJECTS`, `SKILLS`, contacts, print CSS), run `python3 build.py && node tools/rezyume-pdf.js` (needs Node + Playwright) and commit the PDFs. The WhatsApp number is shown as text only in print (`.print-only`); on screen it is just a link.
- A `RESUME["more"]` entry may have an empty `stack` (when the technologies are not confirmed yet); the resume then omits that entry's technology line instead of printing an empty one. Translations must keep the same number of `more` entries, in the same order.
- Image variants in `assets/` (`-480`/`-760` JPG+WebP, `avatar-96.webp`) are pre-generated and committed; `build.py` does not produce them.
