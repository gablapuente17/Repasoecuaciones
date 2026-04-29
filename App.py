import streamlit as st
import random

st.set_page_config(page_title='Ecuaciones de Primer Grado', page_icon='➗')

st.title('➗ Repaso: Ecuaciones de Primer Grado')
st.write('Resuelve ejercicios aleatorios. La solución de x siempre es un entero entre 1 y 10.')

if 'seed' not in st.session_state:
    st.session_state.seed = 0
if 'correcta' not in st.session_state:
    st.session_state.correcta = None
if 'ejercicio' not in st.session_state:
    st.session_state.ejercicio = ''
if 'respuesta_usuario' not in st.session_state:
    st.session_state.respuesta_usuario = None


def nuevo_ejercicio():
    x = random.randint(1, 10)
    a = random.randint(1, 5)
    b = random.randint(-10, 10)
    c = a * x + b
    st.session_state.correcta = x
    signo = '+' if b >= 0 else '-'
    b_abs = abs(b)
    if b == 0:
        expr = f'{a}x'
    else:
        expr = f'{a}x {signo} {b_abs}'
    st.session_state.ejercicio = f'{expr} = {c}'
    st.session_state.respuesta_usuario = None

if st.session_state.correcta is None:
    nuevo_ejercicio()

st.subheader('Resuelve:')
st.markdown(f"## {st.session_state.ejercicio}")

respuesta = st.number_input('¿Cuánto vale x?', min_value=1, max_value=10, step=1, value=st.session_state.respuesta_usuario or 1)

col1, col2 = st.columns(2)
with col1:
    if st.button('Comprobar'):
        if respuesta == st.session_state.correcta:
            st.success('¡Correcto! 🎉')
            st.snow()
        else:
            st.error(f'Incorrecto. La respuesta correcta era {st.session_state.correcta}.')
with col2:
    if st.button('Nuevo ejercicio'):
        nuevo_ejercicio()
        st.rerun()

st.caption('Tip: presiona "Nuevo ejercicio" para seguir practicando.')
