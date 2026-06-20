"""
Adaptateur entre l'interface Streamlit et le module de segmentation.

Pour intégrer ton projet existant :
  1. Importe ton module en haut de ce fichier
  2. Remplace le contenu de run_segmentation() par tes appels réels
  3. Supprime _placeholder_segment() quand ce n'est plus nécessaire
"""

import time
from pathlib import Path


def run_segmentation(dicom_source, options: dict, progress_callback=None) -> dict:
    """
    Lance la segmentation et retourne les chemins vers les fichiers STL produits.

    Args:
        dicom_source : chemin (str) vers un dossier DICOM, ou objet UploadedFile de Streamlit
        options      : {
            "teeth": bool, "mandible": bool, "maxilla": bool, "skull": bool,
            "threshold": int, "smoothing": int, "output_dir": str
        }
        progress_callback : fonction(pct: float, message: str) — optionnel

    Returns:
        dict  { "teeth": "/chemin/teeth.stl", "mandible": "/chemin/mandible.stl", ... }
    """
    output_dir = Path(options.get("output_dir", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    structures = [s for s, key in [
        ("teeth", "teeth"), ("mandible", "mandible"),
        ("maxilla", "maxilla"), ("skull", "skull")
    ] if options.get(key)]

    results = {}
    total = len(structures)

    for i, structure in enumerate(structures):
        if progress_callback:
            progress_callback(i / total, f"Segmentation : {structure}…")

        # ════════════════════════════════════════════════════════════════════
        # REMPLACER ICI par ton code réel, par exemple :
        #
        #   import mon_module
        #   stl_path = mon_module.segment(
        #       dicom_source, structure,
        #       threshold=options["threshold"],
        #       smoothing=options["smoothing"],
        #       output_dir=output_dir
        #   )
        #
        stl_path = _placeholder_segment(dicom_source, structure, options, output_dir)
        # ════════════════════════════════════════════════════════════════════

        results[structure] = str(stl_path)

        if progress_callback:
            progress_callback((i + 1) / total, f"✓ {structure} terminé")

    if progress_callback:
        progress_callback(1.0, "Terminé !")

    return results


# ── Placeholder (supprimer quand le vrai code est branché) ───────────────────

def _placeholder_segment(dicom_source, structure: str, options: dict, output_dir: Path) -> Path:
    """Génère un fichier STL minimal pour tester l'interface sans le vrai traitement."""
    time.sleep(0.8)
    stl_path = output_dir / f"{structure}.stl"
    stl_path.write_text(
        f"solid {structure}\n"
        "  facet normal 0 0 1\n"
        "    outer loop\n"
        "      vertex 0 0 0\n"
        "      vertex 1 0 0\n"
        "      vertex 0 1 0\n"
        "    endloop\n"
        "  endfacet\n"
        f"endsolid {structure}\n"
    )
    return stl_path
