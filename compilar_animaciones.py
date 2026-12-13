import os
import glob
import math
import random
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from mutagen.mp3 import MP3
from moviepy import (
    VideoClip,
    AudioFileClip,
    concatenate_videoclips
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(BASE_DIR, "voces_episodio_1")

img_files = glob.glob(os.path.join(BASE_DIR, "escena_*.jpg"))
img_map = {}
for path in img_files:
    if "escena_1" in path:
        img_map["escena_1"] = path
    elif "escena_2" in path:
        img_map["escena_2"] = path
    elif "escena_3" in path:
        img_map["escena_3"] = path

# Definición de escenas con tipos específicos de animación dinámica:
# - slow_zoom_in: zoom lento dramático
# - telenovela_crash_zoom: triple golpe de zoom rápido estilo novela
# - camera_shake_sparks: temblor de cámara + partículas/chispas eléctricas parpadeantes
# - breathing_pulsing: efecto de agonía palpitante con viñeta roja intermitente
SCENES = [
    {
        "audio": "01_iphone_agonia.mp3",
        "image": img_map.get("escena_1"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡No aguanto más...!\nYa no siento mis circuitos...",
        "effect": "breathing_pulsing"
    },
    {
        "audio": "02_cargador_tentacion.mp3",
        "image": img_map.get("escena_2"),
        "character": "EL BRAULIO (CARGADOR PIRATA)",
        "subtitle": "¿Buscando una chispa de vida,\ntitanio hermoso? Conéctate a mí...",
        "effect": "slow_creep_in"
    },
    {
        "audio": "03_iphone_resistencia.mp3",
        "image": img_map.get("escena_1"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡No te me acerques! ¡Tú no eres original!\nLos cables piratas funden la placa...",
        "effect": "shake_warning"
    },
    {
        "audio": "04_cargador_seduccion.mp3",
        "image": img_map.get("escena_2"),
        "character": "EL BRAULIO (CARGADOR PIRATA)",
        "subtitle": "¿Don Alejandro? Conmigo serás el 100%\nen minutos... Déjate llevar...",
        "effect": "electrical_pulse"
    },
    {
        "audio": "05_iphone_placer_dolor.mp3",
        "image": img_map.get("escena_3"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡Aaaah! ¡Siento un calor ardiente!\n¡No está bien... pero me llena!",
        "effect": "sparks_and_flash"
    },
    {
        "audio": "06_alejandro_descubrimiento.mp3",
        "image": img_map.get("escena_3"),
        "character": "DON ALEJANDRO (CARGADOR ORIGINAL)",
        "subtitle": "¡SEBASTIÁN! ¿Qué significa esto?\n¡¿Quién es ese cable de dos pesos?!",
        "effect": "telenovela_crash_zoom"
    },
    {
        "audio": "07_iphone_excusa.mp3",
        "image": img_map.get("escena_3"),
        "character": "SEBASTIÁN (IPHONE)",
        "subtitle": "¡Alejandro! ¡Puedo explicártelo!\n¡Solo necesitaba un cinco por ciento!",
        "effect": "panic_tremor"
    },
    {
        "audio": "08_narrador_cliffhanger.mp3",
        "image": img_map.get("escena_3"),
        "character": "NARRADOR",
        "subtitle": "¿Sobrevivirá Sebastián?\n¡Síguenos para el Capítulo 2!",
        "effect": "dramatic_pullout"
    }
]

def create_overlay_image(width, height, character, subtitle):
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Banner superior
    banner_w = int(width * 0.88)
    banner_h = 75
    banner_x = (width - banner_w) // 2
    banner_y = int(height * 0.11)

    draw.rounded_rectangle(
        [banner_x, banner_y, banner_x + banner_w, banner_y + banner_h],
        radius=20,
        fill=(10, 10, 20, 220),
        outline=(255, 204, 0, 255),
        width=3
    )

    try:
        font_char = ImageFont.truetype("arialbd.ttf", 34)
        font_sub = ImageFont.truetype("arialbd.ttf", 46)
        font_top = ImageFont.truetype("arialbd.ttf", 32)
    except Exception:
        font_char = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_top = ImageFont.load_default()

    draw.text((width // 2, int(height * 0.06)), "CAPÍTULO 1: EL REEMPLAZO PROHIBIDO", font=font_top, fill=(255, 255, 255, 240), anchor="mm")
    draw.text((width // 2, banner_y + banner_h // 2), character, font=font_char, fill=(255, 220, 50, 255), anchor="mm")

    # Cuadro inferior de subtítulo
    sub_w = int(width * 0.92)
    sub_h = 160
    sub_x = (width - sub_w) // 2
    sub_y = int(height * 0.72)

    draw.rounded_rectangle(
        [sub_x, sub_y, sub_x + sub_w, sub_y + sub_h],
        radius=25,
        fill=(0, 0, 0, 210),
        outline=(255, 255, 255, 140),
        width=2
    )

    draw.text((width // 2, sub_y + sub_h // 2), subtitle, font=font_sub, fill=(255, 255, 255, 255), anchor="mm", align="center")

    return np.array(img)

def apply_camera_animation(base_img_cv, effect, t, duration, target_w=1080, target_h=1920):
    h, w, _ = base_img_cv.shape
    progress = min(max(t / duration, 0.0), 1.0)

    scale = 1.0
    dx, dy = 0, 0
    flash_intensity = 0.0
    sparks = []

    if effect == "breathing_pulsing":
        # Palpitación lenta como respiración agónica del iPhone
        scale = 1.0 + 0.05 * math.sin(progress * 2 * math.pi * 1.5)
        # Sutil viñeta roja parpadeante
        red_tint = int(25 * (math.sin(progress * 2 * math.pi * 2.0) + 1.0) / 2.0)
    elif effect == "slow_creep_in":
        # Acercamiento lento y misterioso del cable
        scale = 1.0 + 0.12 * progress
        dy = int(15 * progress)
        red_tint = 0
    elif effect == "shake_warning":
        # Temblor de advertencia
        scale = 1.05 + 0.03 * progress
        shake_freq = 18.0
        dx = int(12 * math.sin(progress * 2 * math.pi * shake_freq) * (1 - progress * 0.3))
        dy = int(8 * math.cos(progress * 2 * math.pi * shake_freq) * (1 - progress * 0.3))
        red_tint = 0
    elif effect == "electrical_pulse":
        # Pulso con destellos azules
        scale = 1.03 + 0.08 * progress
        flash_intensity = 0.15 if (int(t * 8) % 3 == 0) else 0.0
        red_tint = 0
    elif effect == "sparks_and_flash":
        # Gran sacudida eléctrica y chispazos
        scale = 1.10 + 0.04 * math.sin(progress * 15)
        dx = random.randint(-15, 15)
        dy = random.randint(-12, 12)
        flash_intensity = 0.35 if (int(t * 12) % 4 == 0) else 0.0
        red_tint = int(35 * random.random())
    elif effect == "telenovela_crash_zoom":
        # Crash zoom clásico: 3 escalones de zoom ultra rápidos
        if progress < 0.25:
            scale = 1.0 + (progress / 0.25) * 0.10
        elif progress < 0.55:
            scale = 1.15 + ((progress - 0.25) / 0.30) * 0.15
        else:
            scale = 1.35
            # ligero temblor de impacto
            dx = int(5 * math.sin(progress * 40))
        red_tint = 0
    elif effect == "panic_tremor":
        scale = 1.12
        dx = random.randint(-8, 8)
        dy = random.randint(-8, 8)
        red_tint = 0
    else:  # dramatic_pullout
        # Alejamiento dramático
        scale = 1.25 - 0.15 * progress
        red_tint = 0

    # Aplicar matriz de transformación afín para Zoom y Panorámica suave
    center_x, center_y = w / 2.0, h / 2.0
    M = cv2.getRotationMatrix2D((center_x, center_y), 0, scale)
    M[0, 2] += dx
    M[1, 2] += dy

    frame = cv2.warpAffine(base_img_cv, M, (w, h), borderMode=cv2.BORDER_REFLECT)

    # Redimensionar al tamaño final
    if (w, h) != (target_w, target_h):
        frame = cv2.resize(frame, (target_w, target_h), interpolation=cv2.INTER_LINEAR)

    # Añadir tinte/resplandor o relámpago si aplica
    if flash_intensity > 0.0:
        white_overlay = np.full_like(frame, 255)
        frame = cv2.addWeighted(frame, 1.0 - flash_intensity, white_overlay, flash_intensity, 0)

    if effect in ["sparks_and_flash", "breathing_pulsing"] and red_tint > 0:
        # Tinte rojo en los bordes / alerta
        red_layer = np.zeros_like(frame)
        red_layer[:, :, 2] = red_tint  # canal rojo en BGR
        frame = cv2.add(frame, red_layer)

    return frame

def make_animated_video():
    target_w, target_h = 720, 1280
    clips = []

    print("Generando animación dinámica cuadro por cuadro (720x1280 para fluidez y rendimiento)...")

    for idx, sc in enumerate(SCENES):
        audio_path = os.path.join(AUDIO_DIR, sc["audio"])
        if not os.path.exists(audio_path):
            continue

        audio_clip = AudioFileClip(audio_path)
        duration = audio_clip.duration + 0.35

        # Cargar imagen base con PIL
        pil_base = Image.open(sc["image"]).convert("RGB")
        raw_rgb = np.array(pil_base)
        raw_img = cv2.cvtColor(raw_rgb, cv2.COLOR_RGB2BGR)
        raw_img = cv2.resize(raw_img, (target_w, target_h), interpolation=cv2.INTER_AREA)

        # Generar overlay de subtítulos transparente (RGBA)
        overlay_rgba = create_overlay_image(target_w, target_h, sc["character"], sc["subtitle"])
        overlay_rgb = overlay_rgba[:, :, :3].astype(np.float32)
        overlay_alpha = (overlay_rgba[:, :, 3].astype(np.float32) / 255.0)[:, :, np.newaxis]
        inv_alpha = 1.0 - overlay_alpha

        effect_name = sc["effect"]

        def make_frame(t, current_raw=raw_img, eff=effect_name, dur=duration, o_rgb=overlay_rgb, o_inv=inv_alpha, o_a=overlay_alpha):
            frame_bgr = apply_camera_animation(current_raw, eff, t, dur, target_w, target_h)
            frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB).astype(np.float32)
            frame_rgb *= o_inv
            frame_rgb += o_a * o_rgb
            return np.clip(frame_rgb, 0, 255).astype(np.uint8)

        vclip = VideoClip(make_frame, duration=duration)
        vclip = vclip.with_audio(audio_clip)
        clips.append(vclip)
        print(f"Escena animada {idx+1}/{len(SCENES)} lista ({sc['character']} -> {sc['effect']})")

    final_video = concatenate_videoclips(clips, method="compose")
    output_path = os.path.join(BASE_DIR, "Capitulo_1_Cargando_Secretos_ANIMADO.mp4")

    print(f"Renderizando video con animaciones a: {output_path}...")
    final_video.write_videofile(
        output_path,
        fps=24,
        codec="libx264",
        audio_codec="aac",
        preset="fast"
    )
    print("¡Video con animaciones terminado exitosamente!")

if __name__ == "__main__":
    make_animated_video()
