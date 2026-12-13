import asyncio
import edge_tts
import os

# Asignación de voces distintas con personalidades contrastantes:
# 1. Sebastián (iPhone): Agonizante, joven, dramático -> es-MX-JorgeNeural (tono ligeramente más alto y agitado)
# 2. El Braulio (Cargador Genérico): Seductor, barriobajero, peligroso -> es-ES-AlvaroNeural (tono grave, pausado)
# 3. Don Alejandro (Cargador Original): Desengaño, traicionado, dramático -> es-CO-GonzaloNeural (o es-AR-TomasNeural)
# 4. Narrador / Locutor de Novela: Épico, promocional, grave -> es-MX-CecilioNeural

DIALOGUES = [
    {
        "id": "01_iphone_agonia",
        "voice": "es-MX-JorgeNeural",
        "rate": "+5%",
        "pitch": "+8Hz",
        "character": "Sebastián (iPhone)",
        "text": "¡No aguanto más...! Ya no siento mis circuitos... Si nadie me conecta antes de medianoche... me apagaré para siempre..."
    },
    {
        "id": "02_cargador_tentacion",
        "voice": "es-ES-AlvaroNeural",
        "rate": "-5%",
        "pitch": "-10Hz",
        "character": "El Braulio (Cargador Barato)",
        "text": "¿Buscando una chispa de vida, titanio hermoso?... No tienes por qué morir en la oscuridad. Conéctame a mí... te daré carga turbo sin preguntas."
    },
    {
        "id": "03_iphone_resistencia",
        "voice": "es-MX-JorgeNeural",
        "rate": "+5%",
        "pitch": "+10Hz",
        "character": "Sebastián (iPhone)",
        "text": "¡No te me acerques! ¡Tú no eres original! Don Alejandro me dijo que los cables sin certificado funden la placa madre..."
    },
    {
        "id": "04_cargador_seduccion",
        "voice": "es-ES-AlvaroNeural",
        "rate": "-3%",
        "pitch": "-12Hz",
        "character": "El Braulio (Cargador Barato)",
        "text": "¿Don Alejandro? Ese viejo adaptador ni siquiera te llena la barra... Conmigo serás el cien por ciento en minutos. Déjate llevar..."
    },
    {
        "id": "05_iphone_placer_dolor",
        "voice": "es-MX-JorgeNeural",
        "rate": "+8%",
        "pitch": "+12Hz",
        "character": "Sebastián (iPhone)",
        "text": "¡Aaaah! ¡Dios mío! ¡Siento... siento un calor ardiente! ¡No está bien... pero me llena de energía!"
    },
    {
        "id": "06_alejandro_descubrimiento",
        "voice": "es-CO-GonzaloNeural",
        "rate": "-2%",
        "pitch": "-5Hz",
        "character": "Don Alejandro (Cargador Original)",
        "text": "¡Sebastián!... ¿Qué significa esto? ¡¿Quién es ese cable de dos pesos que tienes enchufado?!"
    },
    {
        "id": "07_iphone_excusa",
        "voice": "es-MX-JorgeNeural",
        "rate": "+10%",
        "pitch": "+15Hz",
        "character": "Sebastián (iPhone)",
        "text": "¡Alejandro! ¡Puedo explicártelo! ¡Solo necesitaba un cinco por ciento!"
    },
    {
        "id": "08_narrador_cliffhanger",
        "voice": "es-US-AlonsoNeural",
        "rate": "+0%",
        "pitch": "+0Hz",
        "character": "Narrador Telenovela",
        "text": "¿Podrá Sebastián sobrevivir al sobrecalentamiento? ¿O morirá su batería en este amor pirata? Descúbrelo mañana en el Capítulo dos de... CARGANDO SECRETOS. ¡Dale like y síguenos para ver el siguiente capítulo!"
    }
]

async def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voces_episodio_1")
    os.makedirs(out_dir, exist_ok=True)
    print(f"Generando voces en {out_dir}...")
    
    for item in DIALOGUES:
        filename = os.path.join(out_dir, f"{item['id']}.mp3")
        print(f"Generando [{item['character']}]: {item['id']}...")
        communicate = edge_tts.Communicate(
            text=item["text"],
            voice=item["voice"],
            rate=item["rate"],
            pitch=item["pitch"]
        )
        await communicate.save(filename)
        print(f"Guardado: {filename}")

if __name__ == "__main__":
    asyncio.run(main())
