# cosima-cookbook-paper

Paper on the [COSIMA Cookbook](https://cosima-recipes.readthedocs.io) for submission as an Article to the *Bulletin of the American Meteorological Society* (BAMS).

- `cosima-cookbook-bams.tex`: manuscript (main file)
- `references.bib`: bibliography
- `website.png`: Figure 1
- `ametsocV6.2.cls`, `ametsocV6.bst`: AMS LaTeX package v6.2 (do not edit)

Build with `latexmk -pdf cosima-cookbook-bams.tex`, or set `cosima-cookbook-bams.tex` as the main document in Overleaf.

For a two-column preview (author use only, not for submission), switch to `\documentclass[twocol]{ametsocV6.2}`.
