# Frutinovelas IA 🍓📱

Pipeline en Python para generar una serie corta vertical (formato TikTok/Reels) desde cero: guion, voces sintéticas, imágenes de escena y montaje con subtítulos.

El capítulo 1, *Cargando Secretos*, está escrito e incluido.

## Qué hace cada script

| Script | Función |
| --- | --- |
| `generar_voces.py` | Genera los audios de cada personaje a partir del guion. |
| `compilar_video.py` | Une imágenes y audios, añade subtítulos y banner de personaje y exporta el MP4 vertical 1080x1920. |
| `compilar_animaciones.py` | Versión animada del montaje. |

## Documentación incluida

- `BIBLIA_Y_GUION_CAPITULO_1.md` — personajes y diálogos del capítulo 1.
- `COMO_ANIMAR_FRUTINOVELAS.md` — guía de animación.
- `GUIA_OMNIROUTE.md` — notas de configuración del generador de voz.

## Requisitos

```bash
pip install moviepy pillow numpy mutagen
```

## Uso

```bash
python generar_voces.py
python compilar_video.py
```

Los videos exportados (`*.mp4`) no se versionan por tamaño; se regeneran con los scripts.
