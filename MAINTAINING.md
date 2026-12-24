# Maintaining the site

All content is plain text (YAML / Markdown). You should never need to edit HTML to keep the
site current. Run `bundle exec jekyll serve` while editing and refresh the browser to check.

## Quick reference

| I want to… | Edit |
| --- | --- |
| Change the bio, title line, links, or portrait | `_data/profile.yml` |
| Add a degree, a research position, or an award on the home page | `_data/profile.yml` (`education`, `experience`, `awards`) |
| Add a job, teaching role, volunteer role, skill, or language | `_data/cv.yml` |
| Add a news item | new file in `_news/` |
| Add a paper, abstract, or poster | new file in `_publications/<year>/` |
| Bold a new spelling of Nikita's name, or link a co-author | `_data/authors.yml` |
| Change the menu | `_data/navigation.yml` |
| Show/hide home-page sections, number of news items | `_data/display.yml` |
| Add a CV PDF | put it in `assets/files/`, set `cv_link: /assets/files/<name>.pdf` in `_data/profile.yml` |

## Add a publication

Create `_publications/<year>/<year>-<short-name>.md`, for example
`_publications/2027/2027-ismrm-kpl-uncertainty.md`:

```yaml
---
title:     "Exact title of the paper"
date:      2027-05-10          # used for sorting and the year heading
type:      Conference Abstract # Journal Article | Review | Book Chapter | Conference Abstract | Poster
selected:  true                # true = also shown under "Selected Publications" on the home page
pub_pre:   "Oral presentation, "            # optional text before the venue
pub:       "Venue or journal name"          # shown in italics
pub_post:  ", 12(3), 45–67,"                # optional text after the venue (volume, pages…)
pub_date:  "2027"
authors:
- First Author
- Nikita Mishra      # must match a key in _data/authors.yml to be bold
- Last Author
links:
  DOI: https://doi.org/10.xxxx/xxxxx
  PDF: /assets/files/paper.pdf
# optional:
# abstract: >-
#   One- or two-sentence summary.
# cover: /assets/images/covers/paper.png    # otherwise a generated pattern is shown
# semantic_scholar_id: <id>                  # shows a live citation count
---
```

Author markers: append `*` for equal contribution and `#` for corresponding author
(e.g. `- Nikita Mishra*`).

## Add a news item

Create `_news/<yyyy>-<mm>-<short-name>.md`:

```yaml
---
title: >-
  Short sentence about what happened. <a href="https://…" target="_blank" rel="noopener">Read more <i class="fas fa-angle-double-right"></i></a>
date: 2027-01-15
---
```

Only the newest `num_news` items (set in `_data/display.yml`) appear on the home page.

## Add an experience entry

In `_data/cv.yml`, find the section and add an entry at the top (newest first):

```yaml
  - role: Job title
    org: Organization
    dept: "Lab or department (quote it if it contains a colon, e.g. PI: Name)"
    location: City, ST
    date: Jan. 2027 &ndash; present
    description: >-
      Optional one-line description.
```

YAML tip: wrap a value in double quotes if it contains `: ` (colon + space) or starts with a special
character (`[`, `{`, `&`, `*`, `#`, `!`, `|`, `>`, `%`, `@`).

## Replace the portrait

Overwrite `assets/images/photos/nikita-mishra.jpg` with a higher-resolution headshot
(roughly square, at least 600 px wide), or add a new file and update `portrait_url`.

## Open items to fill in

- `email` in `_data/profile.yml` (left blank on purpose; no current public address was found).
- `gscholar` in `_data/profile.yml` (Google Scholar could not be verified automatically).
- A higher-resolution portrait (the current one is a small lab-page headshot).
- `url` in `_config.yml` once the site has a public address.
- The year of the Cal State LA Outstanding Oral Presentation Award (not stated in the source).
- The ISMRM 2027 submission listed on ORCID ("A simulation-based framework for quantifying kPL
  uncertainty for Hyperpolarized 13C MRI") can be added to `_publications/` once accepted.
