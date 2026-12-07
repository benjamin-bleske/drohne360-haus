# Drohne360 – Haus (Gaussian Splat)

**Ansehen im Browser: https://benjamin-bleske.github.io/drohne360-haus/**

Gaussian Splat eines Hauses mit Grundstück, aufgenommen mit einer 360°-Kamera an der Drohne (Datensatz `drohne360_dataset_20261206-100154`, Trainingsstand Schritt 45 000).
Der Viewer (Spark.js + three.js) lädt `splat.sog` und läuft über GitHub Pages.

## Bedienung

| Maus / Touch | Wirkung |
|---|---|
| Linke Maustaste ziehen / ein Finger | drehen |
| Rechte Maustaste ziehen / zwei Finger | verschieben |
| Mausrad / zwei Finger zusammenziehen | zoomen |

## Daten

| Datei | Inhalt |
|---|---|
| `splat.sog` | 4,57 Mio. Gaussians, SH-Grad 3, 72 MB (PlayCanvas SOG, komprimiert) |
| `index.html` | Viewer |
| `tools/edge_filter.py` | entfernt große Gaussians am Szenenrand (Himmelsschlieren) |

Quelle ist `a.ply` (4,59 Mio. Gaussians, 1,08 GB, nicht im Repo).

## Erzeugen

    python3 tools/edge_filter.py a.ply edge.ply 6 0.1      # 18 750 Rand-Gaussians > 0,1 entfernt (Radius > 6)
    npx @playcanvas/splat-transform edge.ply -F splat.sog  # Floater-Filter + SOG-Kompression

Die Szene ist im Trainingsframe Y-unten gespeichert; der Viewer dreht sie um 180° um X.
