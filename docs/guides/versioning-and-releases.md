# Versioning and releases

The research harness uses calendar versions in `YYYY.MM.DD` form.
The planned development version is `2026.12.31`. Local builds have no
assigned DOI. Record the commit to identify the source of a render.

Set the version in `pyproject.toml`, run `uv lock` and check that only the
editable project version changed. Align `CITATION.cff`, `codemeta.json`,
`.zenodo.json`, `docs/manuscript/config.yaml` and the first numbered
[changelog heading](../../CHANGELOG.md). Keep the heading marked
`(planned)` until release. The vendored NTQR library has its own version.

## Published study

The [archived software and manuscript](https://zenodo.org/records/20498700)
retain version `1.0.0` and the citation date 2026-06-01. The
[version DOI](https://doi.org/10.5281/zenodo.20498700) identifies that
deposit. The [concept DOI](https://doi.org/10.5281/zenodo.20498699)
resolves to the latest deposit. See the preferred citation in
[CITATION.cff](../../CITATION.cff) and the separate
[repository standardization notes](../releases/v1.0.0.md) dated 2026-12-26.

The current render uses the generated article and supplement listed in
[the source configuration](../manuscript/config.yaml). The older numbered
summaries in that folder are historical. [Preparation](../rendering_pipeline.md)
builds the ordered sections under `output/manuscript/` from the recorded study.

Before release, run the [checks](../verification.md) and update the release
notes. Tags and deposits require maintainer authorization. Never move an
existing tag or reassign a DOI.
