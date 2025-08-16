import streamlit as st

st.set_page_config(page_title="Quiz: Villanos de Disney", page_icon="😈")

st.title("😈 Quiz sobre Villanos de Disney")

# Preguntas y respuestas
preguntas = {
    "¿Quién es el villano en 'La Sirenita'?": "Úrsula",
    "¿Quién engaña a Hércules con una poción que lo debilita?": "Hades",
    "¿Quién es la madrastra malvada de Blancanieves?": "Reina Malvada",
    "¿Qué villano quería la piel de los 101 dálmatas?": "Cruella de Vil",
    "¿Quién lanzó una maldición a Aurora en 'La Bella Durmiente'?": "Maléfica"
}

# Opciones para cada pregunta
opciones = {
    "¿Quién es el villano en 'La Sirenita'?": ["Úrsula", "Scar", "Jafar"],
    "¿Quién engaña a Hércules con una poción que lo debilita?": ["Hades", "Úrsula", "Gaston"],
    "¿Quién es la madrastra malvada de Blancanieves?": ["Reina Malvada", "Lady Tremaine", "Madame Medusa"],
    "¿Qué villano quería la piel de los 101 dálmatas?": ["Cruella de Vil", "Yzma", "Capitán Garfio"],
    "¿Quién lanzó una maldición a Aurora en 'La Bella Durmiente'?": ["Maléfica", "Jafar", "Reina de Corazones"]
}

# Guardar respuestas
respuestas_usuario = {}

with st.form("quiz_form"):
    for pregunta, correcta in preguntas.items():
        respuestas_usuario[pregunta] = st.radio(pregunta, opciones[pregunta])
    
    submit = st.form_submit_button("🎯 Verificar puntaje")

if submit:
    puntaje = 0
    for pregunta, correcta in preguntas.items():
        if respuestas_usuario[pregunta] == correcta:
            puntaje += 1

    st.subheader(f"Tu puntaje: {puntaje}/{len(preguntas)}")

    if puntaje == len(preguntas):
        st.success("🎉 ¡Perfecto! Eres un experto en villanos Disney 😈")
        st.balloons()
    elif puntaje >= 3:
        st.info("👍 Buen intento, pero aún puedes mejorar.")
    else:
        st.warning("😅 Necesitas repasar más a los villanos.")
