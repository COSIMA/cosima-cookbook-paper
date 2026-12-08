# cosima-cookbook-paper

Manuscript on the [COSIMA Cookbook](https://cosima-recipes.readthedocs.io) ([COSIMA/cosima-recipes](https://github.com/COSIMA/cosima-recipes)), for submission as an Article to the *Bulletin of the American Meteorological Society* (BAMS).

**Title:** *COSIMA Cookbook: A community-driven resource for ocean and sea ice modeling science*

The manuscript started as a paper for the *Journal of Open Source Education* (JOSE) and was converted to the AMS LaTeX template (v6.2) for BAMS.

## Repository layout

| Path | Contents |
| --- | --- |
| `cosima-cookbook-bams.tex` | Manuscript (main LaTeX file) |
| `references.bib` | Bibliography |
| `website.png` | Figure 1: screenshot of the Cookbook website |
| `recipe-gallery.png` | Figure 2: gallery of four recipe outputs |
| `growth.pdf` | Figure 3: growth of contributors, notebooks and merged pull requests (generated, see below) |
| `ametsocV6.2.cls`, `ametsocV6.bst` | AMS LaTeX class and bibliography style v6.2 (do not edit) |
| `scripts/growth_figure.py` | Makes `growth.pdf` from the data in `scripts/data/` |
| `scripts/contributors.py` | Deduplicates cosima-recipes contributors (git authors, co-authors, PR logins) into people, excluding bots |
| `scripts/data/` | Snapshot of cosima-recipes history and GitHub data (commits, merged PRs, forks, stars, notebook counts) |

## Building the PDF

Locally:

```bash
latexmk -pdf cosima-cookbook-bams.tex
```

The manuscript currently builds in the two-column journal layout (`\documentclass[twocol]{ametsocV6.2}`), which is for author use only.
For submission, switch to the 1.5-spaced peer-review format by using `\documentclass{ametsocV6.2}` instead (both lines are near the top of the `.tex` file).

## Overleaf

The repository is synced with an Overleaf project through Overleaf's GitHub integration, with `cosima-cookbook-bams.tex` as the main document.
Edits made in Overleaf arrive on `main` as "Updates from Overleaf" commits.
Before editing in Overleaf, pull the latest changes from GitHub (Menu → GitHub → Pull GitHub changes into Overleaf); push your Overleaf edits back to GitHub soon after making them, to avoid merge conflicts.

## Regenerating Figure 3

From the repository root:

```bash
python scripts/growth_figure.py   # writes growth.pdf
```

The script needs only `matplotlib`.
`scripts/contributors.py` documents how `scripts/data/contributors_dedup.tsv` was built from the raw git and GitHub exports.

## Conventions

- **One sentence per line** in the `.tex` file.
  This keeps diffs and reviews line-by-line readable; please keep to it when editing, including in Overleaf.
- Make changes through pull requests on GitHub, or directly in Overleaf for quick text edits.
- Do not edit the AMS template files (`ametsocV6.2.cls`, `ametsocV6.bst`).

## License

[Apache License 2.0](LICENSE).
