# Separate privacy and licensing audit

No history rewrite, tag update, force-push or publication was performed. This report records concerns without reproducing private content or credentials.

The existing project conventions identified interview transcript exposure in historical commits from `07673d4` through its removal at `0ad12d0`, and publisher/course files formerly at `econ499r_starter/reference/Methods_Memo.pdf` and `Zhang_et_al_2026.pdf`. Git history confirms the transcript-removal commit. A November 1 handoff containing interview material was removed from the tracked tree in commit `8e0eacc`. Deletion from a tip does not remove prior public exposure. These files remain historical concerns requiring separate owner decisions; cleanup preserves all history and release tags.

The local `prompt13-final-tests` history also contains pre-squash audit/interview and Nasdaq index-path materials, documented by `3c70f4f` and removal `857d0c5`; the main branch received a squash without those current-tree files (`9efac87`). Do not publish that historical branch without review. The historical filename scan is provided in `historical_sensitive_paths.csv`.

Current `.env`, private interview recordings/transcripts, local-only handoffs, licensed Bloomberg files, Nasdaq raw/index levels, publisher PDFs and private saved chats remain ignored. Only explicitly mapped archive files were selected for the cleanup commit; the whole local archive was not staged. Raw and licensed input directories were not added. No repository-wide redistribution license was invented.

The manifest and receipts describe data access, not blanket redistribution permission. Derived market results are preserved, while daily Nasdaq inputs remain excluded. The team data bundle requires access review before any future public upload. Reports and the workbook were already committed research products and retain their original bytes.

A credential-pattern scan of the current tracked baseline and historical blobs is recorded by path/commit only, without secret values, in the verification records. Pattern scans cannot certify that all sensitive information is absent; known historical documents require explicit consent/licensing assessment. Any history remediation or additional release of restricted material requires separate authorization.
