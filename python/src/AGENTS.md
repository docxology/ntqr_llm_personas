# AGENTS.md — python/src/

Source root for the package (a [src-layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)
project). The only thing here is the `ntqr/` package directory.

- Imports resolve as `ntqr.*`. Don't add top-level modules beside `ntqr/`
  unless you also intend a new importable package.
- All real evaluation logic lives in [`ntqr/`](ntqr/AGENTS.md). Start there.
