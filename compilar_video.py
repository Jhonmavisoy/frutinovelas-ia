import os
import glob
from mutagen.mp3 import MP3
from moviepy import (
    ImageClip,
    AudioFileClip,
    concatenate_videoclips,
    CompositeVideoClip,
    TextClip
)
from PIL import Image, ImageDraw, ImageFont
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(BASE_DIR, "voces_episodio_1")

# Mapeo de audios a imágenes correspondientes del capítulo
# (escena 1: agonía del iphone, escena 2: tentación del cargador, escena 3: descubrimiento y drama)
img_files = glob.glob(os.path.join(BASE_DIR, "escena_*.jpg"))
img_map = {}
for path in img_files:
    if "escena_1" in path:
        img_map["escena_1"] = path
    elif "escena_2" in path:
        img_map["escena_2"] = path
    elif "escena_3" in path:
        img_map["escena_3"] = path

SCENES = [
    {
        "audio": "01_iphone_agonia.mp3",
        "image": img_map.get("escena_1"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡No aguanto más...!\nYa no siento mis circuitos..."
    },
    {
        "audio": "02_cargador_tentacion.mp3",
        "image": img_map.get("escena_2"),
        "character": "EL BRAULIO (CARGADOR PIRATA)",
        "subtitle": "¿Buscando una chispa de vida,\ntitanio hermoso? Conéctate a mí..."
    },
    {
        "audio": "03_iphone_resistencia.mp3",
        "image": img_map.get("escena_1"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡No te me acerques! ¡Tú no eres original!\nLos cables piratas funden la placa..."
    },
    {
        "audio": "04_cargador_seduccion.mp3",
        "image": img_map.get("escena_2"),
        "character": "EL BRAULIO (CARGADOR PIRATA)",
        "subtitle": "¿Don Alejandro? Conmigo serás el 100%\nen minutos... Déjate llevar..."
    },
    {
        "audio": "05_iphone_placer_dolor.mp3",
        "image": img_map.get("escena_3"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡Aaaah! ¡Siento un calor ardiente!\n¡No está bien... pero me llena!"
    },
    {
        "audio": "06_alejandro_descubrimiento.mp3",
        "image": img_map.get("escena_3"),
        "character": "DON ALEJANDRO (CARGADOR ORIGINAL)",
        "subtitle": "¡SEBASTIÁN! ¿Qué significa esto?\n¡¿Quién es ese cable de dos pesos?!"
    },
    {
        "audio": "07_iphone_excusa.mp3",
        "image": img_map.get("escena_3"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡Alejandro! ¡Puedo explicártelo!\n¡Solo necesitaba un cinco por ciento!"
    },
    {
        "audio": "08_narrador_cliffhanger.mp3",
        "image": img_map.get("escena_3"),
        "character": "NARRADOR",
        "subtitle": "¿Sobrevivirá Sebastián?\n¡Síguenos para el Capítulo 2!"
    }
]

def create_overlay_image(width, height, character, subtitle):
    # Crear imagen transparente para subtítulos modernos estilo TikTok/Reels
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Banner superior con el nombre del personaje
    banner_w = int(width * 0.86)
    banner_h = 75
    banner_x = (width - banner_w) // 2
    banner_y = int(height * 0.12)

    # Caja del personaje
    draw.rounded_rectangle(
        [banner_x, banner_y, banner_x + banner_w, banner_y + banner_h],
        radius=20,
        fill=(10, 10, 15, 210),
        outline=(255, 204, 0, 240),
        width=3
    )

    try:
        font_char = ImageFont.truetype("arialbd.ttf", 36)
        font_sub = ImageFont.truetype("arialbd.ttf", 46)
        font_watermark = ImageFont.truetype("arialbd.ttf", 32)
    except Exception:
        font_char = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_watermark = ImageFont.load_default()

    # Título de la Serie (arriba)
    draw.text((width // 2, int(height * 0.06)), "CAPÍTULO 1: EL REEMPLAZO PROHIBIDO", font=font_watermark, fill=(255, 255, 255, 230), anchor="mm")

    # Nombre del personaje
    draw.text((width // 2, banner_y + banner_h // 2), character, font=font_char, fill=(255, 220, 50, 255), anchor="mm")

    # Cuadro inferior de subtítulo dinámico estilo Reels
    sub_w = int(width * 0.92)
    sub_h = 160
    sub_x = (width - sub_w) // 2
    sub_y = int(height * 0.72)

    draw.rounded_rectangle(
        [sub_x, sub_y, sub_x + sub_w, sub_y + sub_h],
        radius=25,
        fill=(0, 0, 0, 195),
        outline=(255, 255, 255, 120),
        width=2
    )

    # Texto del diálogo
    draw.text((width // 2, sub_y + sub_h // 2), subtitle, font=font_sub, fill=(255, 255, 255, 255), anchor="mm", align="center")

    return np.array(img)

def render_episode():
    target_w, target_h = 1080, 1920
    clips = []

    print("Compilando escenas del episodio...")

    for idx, sc in enumerate(SCENES):
        audio_path = os.path.join(AUDIO_DIR, sc["audio"])
        if not os.path.exists(audio_path):
            print(f"Saltando audio no encontrado: {audio_path}")
            continue

        audio_clip = AudioFileClip(audio_path)
        duration = audio_clip.duration + 0.35  # Pausa dramática ligera al final de cada réplica

        # Cargar imagen base
        img = Image.open(sc["image"]).convert("RGB")
        img = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
        base_np = np.array(img)

        # Crear capa de subtítulo
        overlay_np = create_overlay_image(target_w, target_h, sc["character"], sc["subtitle"])

        # Fusionar capa sobre imagen base con alpha compositing
        base_pil = Image.fromarray(base_np).convert("RGBA")
        overlay_pil = Image.fromarray(overlay_np)
        combined = Image.alpha_composite(base_pil, overlay_pil).convert("RGB")
        combined_np = np.array(combined)

        # Crear clip de MoviePy
        clip = ImageClip(combined_np).with_duration(duration)
        clip = clip.with_audio(audio_clip)
        clips.append(clip)
        print(f"Escena {idx+1}/{len(SCENES)} procesada ({sc['character']}) - {duration:.1f}s")

    final_video = concatenate_videoclips(clips, method="compose")
    output_path = os.path.join(BASE_DIR, "Capitulo_1_Cargando_Secretos.mp4")

    print(f"Exportando video final a: {output_path}...")
    final_video.write_videofile(
        output_path,
        fps=24,
        codec="libx264",
        audio_codec="aac",
        preset="fast"
    )
    print("¡Video compilado con éxito!")

if __name__ == "__main__":
    render_episode()
