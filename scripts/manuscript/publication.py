"""Project the existing figure artifacts and formatted evidence for publication."""

from __future__ import annotations

import json
import re
from pathlib import Path

_IMAGE = re.compile(
    r"^!\[(?P<caption>.+)\]\(\.\./\.\./(?P<path>outputs/[^)]+\.png)\)"
    r"\{#(?P<label>fig:[\w-]+)",
    re.M,
)
_NUMBER = re.compile(
    r"(?<![\w.])-?\d+(?:\.\d+)?(?:e[+-]?\d+)?%?(?![\w.]|\.\d)",
    re.I,
)


def write_registries(
    root: Path,
    manuscript: str,
    values: dict[str, str],
    figures: tuple[tuple[Path, Path | None], ...],
) -> None:
    """Write registry entries backed by the copied figures and computed tokens."""
    output = root / "output"
    source_figures = {
        image.relative_to(root).as_posix(): (image, sidecar)
        for image, sidecar in figures
    }
    entries = []
    for match in _IMAGE.finditer(manuscript):
        caption = match["caption"]
        image, sidecar = source_figures[match["path"]]
        metadata = {
            "alt_text": re.sub(r"[*`]", "", caption),
            "source": image.relative_to(root).as_posix(),
        }
        if sidecar is not None:
            metadata["data_source"] = sidecar.relative_to(root).as_posix()
        entries.append(
            {
                "label": match["label"],
                "filename": image.name,
                "caption": caption,
                "metadata": metadata,
            }
        )
    if {row["metadata"]["source"] for row in entries} != source_figures.keys():
        raise ValueError(
            "The registry must cover the manuscript's complete figure inventory"
        )
    _write_json(
        output / "figures" / "figure_registry.json",
        {
            "schema_version": "1.0",
            "figures": entries,
        },
    )

    # Only scalar and table outputs come from the number formatter. Treat
    # narrative strings as prose instead of issuing evidence for arbitrary text.
    numbers = []
    for key, value in values.items():
        if _NUMBER.fullmatch(value):
            tokens = [value]
        elif value.startswith("|"):
            text = re.sub(r"`[^`]+`", "", value)
            tokens = _NUMBER.findall(text)
        else:
            continue
        for index, token in enumerate(dict.fromkeys(tokens)):
            source = "scripts/manuscript/_values.py"
            if key.startswith("WE_"):
                source = _worked_example_votes(root, values["BEST_MODEL_DIR"])
            numbers.append(
                {
                    "id": f"{key}:{index}",
                    "kind": "number",
                    "value": token,
                    "source": f"scripts/manuscript/_values.py:{key}",
                    "source_path": source,
                }
            )
    _write_json(
        output / "data" / "ntqr_claim_ledger.json", {"claims": numbers}
    )


def _worked_example_votes(root: Path, model_dir: str) -> str:
    path = (
        Path("outputs/llm/multi_llm_personas_evaluation/models")
        / model_dir
        / "label_vote_counts.json"
    )
    if not (root / path).is_file():
        raise FileNotFoundError(path)
    return path.as_posix()


def _write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
