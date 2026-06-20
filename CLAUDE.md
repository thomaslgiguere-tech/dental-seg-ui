# Dental Segmentation UI

Interface Streamlit pour segmenter des fichiers DICOM en maillages STL (dents, mandibule, maxillaire, massif facial).

## État du projet

L'interface est complète et fonctionnelle. Ce qui reste à faire :
- **Brancher le vrai code de segmentation** dans [processing.py](processing.py)
- Tester avec de vraies données DICOM
- Ajuster les options de l'interface selon les paramètres réels du pipeline

## Architecture

```
app.py          Interface Streamlit (ne pas toucher sauf pour l'UI)
processing.py   Adaptateur entre l'UI et le vrai pipeline — C'EST ICI qu'on travaille
requirements.txt
run.sh          Lancer l'app : bash run.sh
```

## Lancer l'app

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Prochaine tâche : brancher le vrai pipeline

Ouvrir [processing.py](processing.py) et remplacer la section `REMPLACER ICI` dans `run_segmentation()` par les vraies commandes Python du projet de segmentation.

La fonction doit retourner un dict `{ "teeth": "/chemin/fichier.stl", ... }`.

L'interface s'attend à recevoir :
- `dicom_source` : chemin (str) vers un dossier DICOM, ou un objet `UploadedFile` de Streamlit
- `options` : dict avec clés `teeth`, `mandible`, `maxilla`, `skull` (bool), `threshold` (int), `smoothing` (int), `output_dir` (str)

## Repo GitHub

https://github.com/thomaslgiguere-tech/dental-seg-ui
