# Drohne360 – Haus (Gaussian Splat)

**Ansehen im Browser: https://benjamin-bleske.github.io/drohne360-haus/**

Gaussian Splat eines Hauses mit Grundstück, aufgenommen mit einer DJI-Drohne (2 Flüge) und einer 360°-Kamera am Boden (5 Wege) (Datensatz `drohne360_dataset_20261206-100154`, Trainingsstand Schritt 45 000).
Der Viewer (Spark.js + three.js) lädt `splat.sog` mit Fortschrittsbalken und zeigt die Kameratrajektorie aus der SfM-Rekonstruktion.

## Bedienung

| Maus / Touch | Wirkung |
|---|---|
| Linke Maustaste ziehen / ein Finger | drehen |
| Rechte Maustaste ziehen / zwei Finger | verschieben |
| Mausrad / zwei Finger zusammenziehen | zoomen |

Im Panel oben links lassen sich die 7 Aufnahmesequenzen (2 Drohnenflüge, 5 Wege mit der 360°-Kamera) einzeln ein- und ausblenden.
„Flug abspielen“ fährt die Kamera die rekonstruierte Bahn mit der Blickrichtung der Aufnahme ab; Klick, Mausrad oder Esc beendet.

## Daten

| Datei | Inhalt |
|---|---|
| `splat.sog` | `a.ply`, gleichmäßig auf 50 % ausgedünnt: 2 294 516 Gaussians, SH-Grad 3, 34 MB (PlayCanvas SOG v2) |
| `index.html` | Viewer |
| `trajectory.json` | 1536 Kamerapositionen und Blickrichtungen aus COLMAP (`sparse/0/images.bin`), im Koordinatensystem von `a.ply` |
| `tools/opacity_to_logit.py` | wandelt die Deckkraft nach dem Ausdünnen ins Standardformat um |
| `tools/sfm_trajectory.py` | erzeugt `trajectory.json` |
| `tools/a_from_splat.json` | Transformation Trainingsframe (`splat.ply`, = SfM-Welt) → `a.ply` |

Quelle ist `a.ply` (1,08 GB, nicht im Repo).

## Erzeugen

    npx @playcanvas/splat-transform@3.13.1 a.ply -d 50% half.ply           # ausdünnen (behält SH)
    python3 tools/opacity_to_logit.py half.ply half_std.ply
    npx @playcanvas/splat-transform@3.9.0 --webp-effort 9 half_std.ply splat.sog

Größe und Qualität: alle Gaussians 66 MB, 50 % 34 MB, 25 % 18 MB. Bei 50 % bleiben Solarmodule, Dachziegel und
Fenster in der Nahansicht klar, feines Laub wird etwas weicher; bei 25 % verwischt das Modulraster.
Verlustfrei ist die SOG kaum kleiner zu bekommen (`--webp-effort 9`: −0,1 %), ohne SH-Bänder wären es nur −16 %.

    python3 tools/sfm_trajectory.py sparse/0/images.bin tools/a_from_splat.json trajectory.json

`a.ply` ist gegenüber dem Trainingsergebnis `splat.ply` zugeschnitten, um 10 skaliert, gedreht und verschoben.
Die Transformation in `tools/a_from_splat.json` wurde aus 70 908 identischen Gaussians beider Dateien bestimmt (Restfehler < 10⁻⁶).
Laut `scene_transform.json` ist der Trainingsframe identisch mit dem SfM-Weltsystem.

**Wichtig: splat-transform 3.9.0 verwenden.** Neuere Versionen (geprüft: 3.13.1) schreiben SOG v3, das Spark 2.3.1 falsch liest
(das Bild zerfällt in Nadelrauschen, feine Details wie Solarmodule und Dachziegel verschwinden). SOG v2 aus 3.9.0 wird korrekt dargestellt.

Die Szene ist im Trainingsframe Y-unten gespeichert; der Viewer dreht sie um 180° um X.
Spark rendert mit `blurAmount: 0.1`, dem Filter, mit dem Spirula (Mip-Splatting) trainiert.
