# Changelog

All notable changes to `ntqr_llm_personas` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Development uses [calendar versions](docs/guides/versioning-and-releases.md).

## [Unreleased]

## [2026.12.31] (planned)

### Changed

- Separate development metadata from the published study and its Zenodo records.
- Declare the generated article and supplement as the manuscript sources.
  Preparation lists the rendered sections in reading order and resolves
  their links from the output tree.

### Fixed

- Fixed repeated frequency and response queries in `ObservedVoteCounts` for arbitrary binary ensembles, including pairs supplied as iterators.
- Kept the full verification routine at `docs/verification.md` so a checkout has a single, portable path.
- Documented how to run the coverage and manuscript checks locally when hosted workflows are unavailable.

## [1.0.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
