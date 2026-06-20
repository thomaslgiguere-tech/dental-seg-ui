import streamlit as st
import os
from pathlib import Path
import processing

st.set_page_config(
    page_title="Dental Segmentation",
    page_icon="🦷",
    layout="wide"
)

st.title("🦷 Dental Segmentation Tool")
st.markdown("Segmentation automatique de structures dentaires — DICOM → STL")

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("Options")

    st.subheader("Structures à segmenter")
    seg_teeth    = st.checkbox("Dents individuelles", value=True)
    seg_mandible = st.checkbox("Mandibule",           value=True)
    seg_maxilla  = st.checkbox("Maxillaire",          value=True)
    seg_skull    = st.checkbox("Massif facial",       value=False)

    st.subheader("Paramètres")
    threshold = st.slider("Seuil HU (Hounsfield)", 100, 1000, 400, 50,
                          help="Valeur typique pour l'os : 300-500 HU")
    smoothing = st.slider("Lissage du maillage", 0, 10, 3)

    st.subheader("Sortie")
    output_dir = st.text_input(
        "Dossier de sortie",
        value=str(Path.home() / "Desktop" / "segmentation_output")
    )

# ── Input ─────────────────────────────────────────────────────────────────────
st.subheader("Source DICOM")

input_mode = st.radio(
    "Mode d'entrée",
    ["Uploader un fichier", "Chemin vers un dossier DICOM"],
    horizontal=True
)

dicom_source = None

if input_mode == "Uploader un fichier":
    uploaded = st.file_uploader(
        "Glisser-déposer un fichier DICOM ou une archive ZIP de la série",
        type=["dcm", "dicom", "zip"]
    )
    if uploaded:
        dicom_source = uploaded
        st.success(f"Fichier chargé : **{uploaded.name}** ({uploaded.size / 1e6:.1f} MB)")

else:
    dicom_path = st.text_input(
        "Chemin vers le dossier DICOM",
        placeholder="/Volumes/patient/series/"
    )
    if dicom_path:
        if os.path.exists(dicom_path):
            dcm_count = len(list(Path(dicom_path).glob("**/*.dcm")))
            dicom_source = dicom_path
            st.success(f"Dossier valide — **{dcm_count}** fichiers .dcm trouvés")
        else:
            st.error("Chemin introuvable")

# ── Summary card ──────────────────────────────────────────────────────────────
if dicom_source:
    segments = [s for s, on in [
        ("Dents", seg_teeth), ("Mandibule", seg_mandible),
        ("Maxillaire", seg_maxilla), ("Massif facial", seg_skull)
    ] if on]

    with st.expander("Résumé de la tâche", expanded=True):
        col1, col2, col3 = st.columns(3)
        col1.metric("Structures", len(segments))
        col2.metric("Seuil HU", threshold)
        col3.metric("Lissage", smoothing)
        st.write("**Structures :**", ", ".join(segments) if segments else "—")
        st.write("**Sortie :**", output_dir)

# ── Run ───────────────────────────────────────────────────────────────────────
st.divider()

if not dicom_source:
    st.info("Charger un fichier DICOM pour commencer.")
elif not any([seg_teeth, seg_mandible, seg_maxilla, seg_skull]):
    st.warning("Sélectionner au moins une structure dans la barre latérale.")
else:
    if st.button("▶  Lancer la segmentation", type="primary", use_container_width=True):
        options = {
            "teeth":     seg_teeth,
            "mandible":  seg_mandible,
            "maxilla":   seg_maxilla,
            "skull":     seg_skull,
            "threshold": threshold,
            "smoothing": smoothing,
            "output_dir": output_dir,
        }

        progress_bar = st.progress(0, text="Initialisation...")
        log_box      = st.empty()

        def on_progress(pct: float, msg: str):
            progress_bar.progress(pct, text=msg)
            log_box.info(msg)

        try:
            results = processing.run_segmentation(
                dicom_source, options, progress_callback=on_progress
            )
            st.success("✅ Segmentation terminée !")

            st.subheader("Télécharger les fichiers STL")
            cols = st.columns(len(results))
            for i, (label, path) in enumerate(results.items()):
                with cols[i]:
                    with open(path, "rb") as f:
                        st.download_button(
                            label=f"⬇ {label}.stl",
                            data=f,
                            file_name=f"{label}.stl",
                            mime="application/octet-stream",
                            use_container_width=True,
                        )

        except Exception as err:
            st.error(f"Erreur : {err}")
            st.exception(err)
