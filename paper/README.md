# Working paper and supplementary materials

The author-designated final manuscript and supplement will be added later. The existing [explanatory research report](../results/main_results/research_explained.pdf) and [Fang replication report](../results/main_results/fang_replication_report.pdf) are research reports, not the final manuscript. Untracked local December drafts have not been selected or moved.

Upload the final paper as `paper/paper.pdf` and supplement as `paper/supplement.pdf`. Create `paper/source/` when source is available, containing `paper.tex`, `supplement.tex`, `references.bib`, `figures/` and `tables/`. No fabricated source or empty placeholders are supplied.

Copy the approved LaTeX source into that directory; resolve its local figure/table paths there. Copy only graphics actually needed to compile the manuscript (or reference canonical files by relative path). Record the result file, row/tag and originating script for each new table or figure in the numerical index. Preserve the existing research results and release tags. Compile from `paper/source/`, check both PDFs, and add direct links from the root README once the author designates these materials as final. Commit only the selected final versions; do not add local drafts, interview material, publisher PDFs or data bundles.

Commands after the files exist:

```bash
git add -f paper/paper.pdf paper/supplement.pdf
git add paper/source paper/README.md README.md
```

The `-f` applies only to the two approved PDFs because the repository generally ignores PDFs. Inspect the staged diff before committing. No publication or push is part of this reorganization.
