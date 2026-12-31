# Changelog

All notable changes to `ntqr_llm_personas` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Fixed repeated frequency and response queries in `ObservedVoteCounts` for arbitrary binary ensembles, including pairs supplied as iterators.
- Kept the full verification routine at `docs/verification.md` so a checkout has a single, portable path.
- Documented how to run the coverage and manuscript checks locally when hosted workflows are unavailable.

## [1.0.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
