# Research repository conventions

This is a student empirical research replication package. Use the [landing page](README.md), [code index](code/README.md), [experiment catalog](experiments/README.md) and [replication guide](replication/README.md).

- Treat `data/raw/` as read-only. Preserve input values, vintages, manifests, provenance and licensed-data exclusions.
- Numerical `results/<date>/` records are immutable. Run validation in `replication/work/` using a new date; never overwrite historical results.
- Use `code/utilities/load_panel.R` for the established baseline panel transformations. Drivers run from the repository root.
- Preserve internal identifiers, failed models, null results, uncertainty and original-versus-post-hoc distinctions. Record substantive methodological deviations in the specification register before running them.
- This reorganization introduces no new analysis. Do not change specifications, samples, estimates or findings as part of path maintenance.
- Describe associations accurately and retain timing/measurement limitations. The published +0.0531 benchmark is not an achieved replication.
- Preserve `v1.1-final`, all other existing tags and Git history. Do not merge, push or rewrite history without owner authorization.
- Keep interview materials, credentials, raw Nasdaq/Bloomberg inputs, publisher PDFs and saved chats out of Git.
- Recalculate workbook copies only; do not save final workbooks through LibreOffice.

The [historical conventions and project-status record](archive/development_logs/project_conventions_original.md) retain the previous detailed instructions, their original timeline and limitations. See [file mapping](replication/verification/file_mapping.csv) to resolve original paths. Some historical instructions are superseded by the current layout and isolated verification workflow.
