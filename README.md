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

## Deploy (GitHub Pages + nikita-mishra.com, HTTPS)

The repository is set up to deploy with GitHub Actions (`.github/workflows/pages.yml`):
every push to `main` builds the site and publishes it. `_config.yml` already has
`url: "https://nikita-mishra.com"`, and `CNAME` contains the domain.

One-time setup:

1. **Verify the domain** (prevents domain takeover): GitHub profile Settings -> Pages -> Add a domain ->
   `nikita-mishra.com`. Add the TXT record it shows (`_github-pages-challenge-nikita-mishra-personal`)
   at the domain registrar, then click Verify.
2. **Create the repository** `nikita-mishra-personal.github.io` (public, empty) and push this folder:
   ```bash
   git remote add origin https://github.com/nikita-mishra-personal/nikita-mishra-personal.github.io.git
   git branch -M main
   git push -u origin main
   ```
3. **Turn on Pages:** repository Settings -> Pages -> Build and deployment -> Source: **GitHub Actions**.
   The first run appears under the Actions tab.
4. **Custom domain:** same page -> Custom domain: `nikita-mishra.com` -> Save.
5. **DNS at the registrar** (delete the registrar's default/parking records for `@` and `www` first):
   | Type | Name | Value |
   | --- | --- | --- |
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | AAAA | @ | 2606:50c0:8000::153 |
   | AAAA | @ | 2606:50c0:8001::153 |
   | AAAA | @ | 2606:50c0:8002::153 |
   | AAAA | @ | 2606:50c0:8003::153 |
   | CNAME | www | nikita-mishra-personal.github.io |
   Do not add a wildcard (`*`) record.
6. **HTTPS:** once DNS has propagated, GitHub issues a Let's Encrypt certificate automatically.
   Then tick **Enforce HTTPS** on the Pages settings page (can take up to 24 hours to become available).

After that, updating the site is: edit, commit, `git push`.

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
- News is grouped by year, with the year and month in columns on the left of each item.
- Page `<meta>` description, Open Graph tags, canonical URL (when `url` is set), and a serif "NM" favicon (`assets/images/favicon*`, `apple-touch-icon.png`).
- `Gemfile`: added stdlib gems so the site runs on Ruby 3.4+.
