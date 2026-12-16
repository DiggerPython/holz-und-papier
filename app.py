import streamlit as st

st.set_page_config(page_title="Holz & Papier — Nazar 7D", page_icon="🌲", layout="wide")

# Немного стилей для карточек
st.markdown("""
<style>
.card {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E2DDD5;
    margin-bottom: 16px;
}
</style>
""", unsafe_allow_html=True)

# Шапка сайта
st.title("🌲 Holz und Papier — Naturwissenschaften")
st.caption("Herzlich willkommen! • Von Nazar • Klasse 7D • Gesamtschule Nettetal")

# Навигация по разделам (вместо слайдов)
tab1, tab2, tab3, tab4 = st.tabs([
    "🌳 Der Rohstoff Holz",
    "🏭 Vom Baum zum Papier",
    "♻️ Recycling & Umwelt",
    "🧠 Kleines Quiz"
])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="card"><h3>Aufbau des Baumes</h3><p>Ein Baum besteht aus Wurzeln, Stamm, Ästen und Blättern. Im Stamm sorgen Jahresringe und Zellulose für Stabilität.</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card"><h3>Nadelholz vs. Laubholz</h3><p>Für die Papierherstellung nutzt man oft Fichte und Kiefer (lange Fasern), aber auch Buche und Birke.</p></div>', unsafe_allow_html=True)

with tab2:
    st.subheader("Schritte der Papierherstellung")
    st.markdown("""
    1. **Entrinden & Hacken:** Das Holz wird geschält und zu kleinen Hackschnitzeln zerkleinert.
    2. **Zellstoff gewinnen:** Die Holzfasern werden mit Wasser und Wärme herausgelöst.
    3. **Mischen & Pressen:** Der Faserbrei wird auf einem Sieb entwässert und gepresst.
    4. **Trocknen & Glätten:** Große beheizte Walzen trocknen die Papierbahn.
    """)

with tab3:
    st.subheader("Warum Altpapier so wichtig ist")
    trees = st.slider("Wie viele Kilogramm Altpapier sammelt unsere Klasse?", 10, 500, 100)
    water_saved = trees * 50
    st.info(f"Mit **{trees} kg Altpapier** spart man ungefähr **{water_saved} Liter Wasser** und schont viele Bäume!")

with tab4:
    st.subheader("Teste dein Wissen!")
    q = st.radio("Welcher Stoff aus dem Holz bildet die Papierfasern?", ["Zellulose", "Plastik", "Quarzsand"])
    if st.button("Antwort prüfen"):
        if q == "Zellulose":
            st.success("Richtig! Zellulose bildet das Fasergerüst von Papier.")
        else:
            st.error("Nicht ganz — die richtige Antwort ist Zellulose.")