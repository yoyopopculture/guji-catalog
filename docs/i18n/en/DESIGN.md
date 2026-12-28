<!-- doc:DESIGN:en -->
[简体中文](../zh-Hans/DESIGN.md) · [繁體中文](../../../DESIGN.md) · [日本語](../ja/DESIGN.md) · [한국어](../ko/DESIGN.md) · **English** · [Français](../fr/DESIGN.md) · **[Compare six languages](../../parallel/DESIGN.md)**

[Guide](README.md) · **Design** · [Data dictionary](DATA.md) · [Data licence](RIGHTS.md) · [MIT licence](MIT.md) · [Original licence](../../../LICENSE)

<!-- content -->
# YoyoPop · Guji Catalog

## REQ-590 · Public records and edition matching

Identify sources by the canonical URL of each public detail page on either Shuge site. Keep publication records, works, editions and digital items separate. Never merge by title alone or expose unapproved originals. Compare each public record with local metadata, periods and approved items. Preserve differences and uncertainties. Maintain public data and tools in a separate repository.

## REQ-590 · Revised publication scope

YoyoPop publishes open projects on GitHub and Gitee only, replacing the original three-platform plan. Internal GitLab supports development and CI/CD.

The repositories are `yoyopopculture/guji-catalog` on GitHub and `YoyoPop/guji-catalog` on Gitee. After each release verify anonymous access to both and identical Git commits on `main`.

## REQ-598 · Automatic synchronisation and verification

On each main branch update, check every new commit, snapshot checksums, relationships and item approvals before publishing to both hosts. Success requires matching default branch IDs and anonymous access to that commit on both hosts. After an outage retry only the lagging host. Stop on divergence and preserve history for review.

Run both commands and compare the commit IDs in the first column.

```sh
git ls-remote https://github.com/yoyopopculture/guji-catalog.git HEAD refs/heads/main
git ls-remote https://gitee.com/YoyoPop/guji-catalog.git HEAD refs/heads/main
```

## REQ-599 · Publication source and translations

The private GitLab repository on HomeLab is the sole publication source. Merging into protected `main` triggers validation and release by GitLab CI/CD independently of personal computers. Only GitHub and Gitee are public. Each document offers six languages and paragraph-by-paragraph comparison. Identifiers, quotations, queries and data values retain their original form.

## REQ-606　Record notes and sources

Credit the writer and link to the full Shuge entry. Add searchable Chinese notes, the first approval round for each item and aggregate exclusions. Verify each batch against public items and compare each record with its offline page snapshot. All six guides refer to the same data.

## REQ-608　New items and sources

Reconcile evidence for each item with the live index and report only aggregates for excluded files.

## REQ-622　Round seven · Earlier editions and attachments

The earlier cotton illustrations record has three separate groups for black rubbings, blue rubbings and rubbings with woodblock prints. The painted edition remains separate. A Naturalist in Western China gains 13 images of Wilson’s papers.

## REQ-623　Round eight · Library copies and supplements

Six titles gain 31 PDFs totalling 9,720 pages. The 25 Tianjin Library files for Gu Yi Cong Shu exclude Ji Jiu Pian, already catalogued separately. Each of the 100 images in the separate illustration volume matches an image in the text volumes.

## REQ-657　Shared records and item access

All three projects use the same records. Keep the source catalogue and its review history separate from current site totals. Check dates, descriptions and access per item. Each edition may carry different restrictions. Offline exports include public fields and aggregates only.
