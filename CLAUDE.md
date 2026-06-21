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

## Architecture de distribution choisie

**Option A : Wrapper Qt + micromamba installer**

### Fenêtre desktop
Un petit programme PySide6 (~50 lignes) sert de lanceur :
1. Lance Streamlit en subprocess (en arrière-plan)
2. Affiche l'UI dans une `QWebEngineView` — fenêtre native sans barre d'URL, sans onglets, rien qui ressemble à un navigateur
3. L'utilisateur double-clique sur l'icône → la fenêtre s'ouvre

L'UI Streamlit existante (`app.py`) est réutilisée intacte.

### Distribution
Pas PyInstaller (incompatible avec PyTorch/gros modèles).  
À la place : installateur qui embarque **micromamba** + l'environnement Python complet.

- **Mac** : `.pkg` ou `.dmg` avec icône dans le Dock
- **Windows** : `.exe` classique (Inno Setup)

Après installation (~3-8 GB selon les modèles), un double-clic suffit. Aucune connexion Internet requise au runtime. Modèle de distribution identique à 3D Slicer / MeshLab.

### Prochaines étapes
1. Brancher le vrai pipeline dans [processing.py](processing.py)
2. Valider avec de vraies données DICOM
3. Coder le wrapper PySide6 (`launcher.py`)
4. Créer l'installateur micromamba

## Repo GitHub

https://github.com/thomaslgiguere-tech/dental-seg-ui
