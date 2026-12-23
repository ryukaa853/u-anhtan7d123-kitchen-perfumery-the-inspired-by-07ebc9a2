#!/usr/bin/env python3
"""Deterministic entry writer (stdlib only)."""
import os
from pathlib import Path

ENTRY = "Santal Bench 33 (inspired-by). 10.00g concentrate; 0.01g scale, gloves.\nTOP 1.20g: cardamom EO 10% in DPG 0.50, bergamot FCF 0.40, violet leaf abs. 10% 0.30.\nHEART 1.40g: orris butter 10% 0.70, rose abs. 10% 0.40, cypriol EO 10% 0.30.\nBASE 7.40g: Javanol 2.00, Ebanol 1.70, Iso E Super 1.60, Virginia cedarwood 0.80, ambroxan 10% 0.60, Galaxolide 50% 0.40, Suederal LT 0.30.\nTotal 10.00g. Creamy sandalwood leads; cardamom/violet lift, orris powders, cypriol/Suederal add smoke-leather.\nMETHOD: base→heart→top, stir 2min, rest 48h. Dilute 2.00g+8.00g perfumer's alcohol=10.00g, 20% EDP. Macerate dark 3–4wk, shake daily wk1; blotter d7/14/28, adjust 0.10g. Chill/filter if cloudy.\nSUBS 1:1: Javanol→Sandalore; orris→iris accord; Suederal→leather accord (never neat birch tar).\nSAFETY: obey lowest IFRA/allergen limit. Patch-test inner elbow 24–48h; stop if red/itchy. Avoid eyes, broken skin, ingestion, flame, children; no sun on fresh spray."

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
