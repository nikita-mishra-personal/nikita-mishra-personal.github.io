# Nikita Mishra — academic homepage

Personal academic website for Nikita Mishra (MD/PhD student, Baylor College of Medicine & Rice University).
Built with [Jekyll](https://jekyllrb.com/) on the
[luost26/academic-homepage](https://github.com/luost26/academic-homepage) template
(based on commit `69f6589`, Oct 2026).

Pages:

| URL | What it shows | Edit |
| --- | --- | --- |
| `/` | Portrait, links, About Me, Education / Research Experience, News, Selected Publications | `_data/profile.yml`, `_news/`, `_publications/` |
| `/publications` | All publications grouped by year | `_publications/` |
| `/cv` | Embedded CV PDF with a download button | replace `assets/files/Nikita_Mishra_CV.pdf` |
| `/experience` | Research, honors & awards, professional, teaching, service, volunteering, skills, languages | `_data/cv.yml` |

**How to update the content:** see [MAINTAINING.md](MAINTAINING.md).
**Where each fact came from:** see [SOURCES.md](SOURCES.md).

## Preview it (quickest)

Double-click **`Preview Site.command`** in Finder (or run `python3 scripts/preview.py`).
It opens <http://localhost:4000> using the already-built copy in `_site/`. Needs only Python 3.
macOS may ask the first time: right-click the file and choose **Open**.

## Run it locally (live editing)

Prerequisites (once): Ruby 3.x and Bundler. On a Mac with Homebrew:

```bash
brew install ruby          # then follow Homebrew's note to put its ruby first on your PATH
gem install bundler
```

Then, from this folder:

```bash
bundle config set --local path vendor/bundle   # keep gems inside the project (once)
bundle install                                   # once, and after editing the Gemfile
bundle exec jekyll serve --livereload            # or simply: ./scripts/serve.sh
```

Open <http://127.0.0.1:4000>. Changes to content files appear automatically; restart the
server after editing `_config.yml`.

## Deploy (not done yet)

Nothing has been pushed anywhere. When ready:

1. Create a GitHub repository named `<github-username>.github.io` and push this folder to it.
2. In the repository settings, enable GitHub Pages (deploy from the `main` branch).
3. In `_config.yml`, set `url` to the final address (e.g. `https://<github-username>.github.io`).
   Keep `baseurl: ""` unless the site will live under a sub-path.

## Changes from the template

- Removed the template's demo content (sample news, publications, blog posts, showcase, cat photos).
- Navigation limited to Home, Publications and Experience; the blog is kept but switched off
  (see the `exclude` list in `_config.yml`).
- New data-driven **Experience** page (`experience.html` + `_data/cv.yml`).
- Publication entries can carry a `type` (Journal Article, Review, Book Chapter, Conference Abstract, Poster),
  shown as a small badge.
- Profile card: optional pronouns, ORCID link, empty links/email are hidden instead of rendered blank,
  accessible labels on icon links.
- Education / experience entries no longer require a logo image (an icon is shown instead).
- News dates show the month only.
- Page `<meta>` description, Open Graph tags, canonical URL (when `url` is set) and an SVG favicon.
- `Gemfile`: added stdlib gems so the site runs on Ruby 3.4+.
