import streamlit as st

# Настройка страницы
st.set_page_config(
    page_title="Holz und Papier | Naturwissenschaften 7D",
    page_icon="🌲",
    layout="wide"
)

# Строгий академический дизайн и стили карточек
st.markdown("""
<style>
    .stApp {
        background-color: #F7F8FA;
        color: #1A1D20;
    }
    .hero-box {
        background-color: #FFFFFF;
        padding: 32px 36px;
        border-radius: 12px;
        border-left: 6px solid #1E4D2B;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.04);
        margin-bottom: 24px;
    }
    .hero-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #14361E;
        margin-bottom: 8px;
    }
    .hero-subtitle {
        font-size: 1.1rem;
        color: #4A5568;
        margin-bottom: 12px;
    }
    .author-badge {
        display: inline-block;
        background-color: #E6F0E9;
        color: #1E4D2B;
        font-weight: 600;
        padding: 6px 14px;
        border-radius: 6px;
        font-size: 0.95rem;
    }
    .info-card {
        background-color: #FFFFFF;
        padding: 24px;
        border-radius: 10px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.03);
        height: 100%;
        margin-bottom: 16px;
    }
    .info-card h3 {
        color: #1E4D2B;
        font-size: 1.25rem;
        margin-top: 0;
        border-bottom: 2px solid #EDF2F7;
        padding-bottom: 8px;
        margin-bottom: 12px;
    }
    .step-box {
        background-color: #FFFFFF;
        padding: 18px 22px;
        border-radius: 8px;
        border-left: 4px solid #2B6CB0;
        border-top: 1px solid #E2E8F0;
        border-right: 1px solid #E2E8F0;
        border-bottom: 1px solid #E2E8F0;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Титульный блок (Приветствие + Назар 7D)
st.markdown("""
<div class="hero-box">
    <div class="hero-title">Holz und Papier – Von natürlichen Rohstoff zum modernen Werkstoff</div>
    <div class="hero-subtitle">Herzlich willkommen zu meine digitalen Präsentation im Fach <b>Naturwissenschaften</b>!</div>
    <div class="author-badge">Von Nazar • Klasse 7D • Naturwissenschaft</div>
</div>
""", unsafe_allow_html=True)

# Навигация по разделам проекта
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Rohstoff Holz & Aufbau",
    "2. Holzarten im Vergleich",
    "3. Papierherstellung",
    "4. Recycling & Umweltschutz",
    "5. Wissenstest (Quiz)"
])

# --- ВКЛАДКА 1: СЫРЬЁ И СТРОЕНИЕ ДЕРЕВА ---
with tab1:
    st.header("Der Rohstoff Holz: Aufbau und chemische Bestandteile")
    
    col_text, col_img = st.columns([3, 2], gap="large")
    
    with col_text:
        st.markdown("""
        Holz ist einer der ältesten und wichtigsten nachwachsenden Rohstoffe der Menschheit. 
        Es entsteht durch die **Fotosynthese** der Bäume: Mithilfe von Sonnenlicht wandeln Blätter 
        Kohlenstoffdioxid ($CO_2$) aus der Luft und Wasser ($H_2O$) aus dem Boden in Traubenzucker (Glukose) 
        und Sauerstoff ($O_2$) um. Aus der Glukose bildet der Baum anschließend komplexe Gerüststoffe.
        """)
        
        st.markdown("""
        <div class="info-card">
            <h3>Chemische Hauptbestandteile des Holzes</h3>
            <ul>
                <li><b>Zellulose (ca. 45–50 %):</b> Lange, reißfeste Faserketten. Sie bilden das wichtigste Grundgerüst für die Papierherstellung.</li>
                <li><b>Lignin (ca. 20–30 %):</b> Der sogenannte „Holzstoff“. Lignin verkittet die Zellulosefasern miteinander und macht das Holz hart und druckfest. Für weißes Papier muss es jedoch entfernt werden, da es sonst durch Sonnenlicht vergilbt.</li>
                <li><b>Hemizellulose & Begleitstoffe (ca. 20–30 %):</b> Harze, Öle, Mineralstoffe und Wasser, die das Holz vor Schädlingen und Pilzen schützen.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_img:
        st.image(
            "https://cdn.pixabay.com/photo/2016/11/29/04/19/logs-1867281_1280.jpg",
            caption="Gestapelte Baumstämme: Deutlich erkennbar sind Rinde, Splintholz und Jahresringe (Quelle: Pixabay)",
            use_container_width=True
        )
        st.info(
            "**Wusstest du schon?** Ein Kubikmeter Holz speichert rund eine Tonne Kohlenstoffdioxid ($CO_2$) "
            "und entlastet dadurch aktiv unser Klima."
        )

    st.subheader("Der Querschnitt eines Baumstammes")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="info-card"><h3>1. Borke & Bast</h3><p>Die äußere Rinde schützt den Baum vor Kälte, Hitze und Insekten. Im inneren Bast wird der in den Blättern gebildete Zucker nach unten transportiert.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="info-card"><h3>2. Kambium</h3><p>Eine hauchdünne Wachstumsschicht zwischen Bast und Holz. Hier teilt sich das Gewebe und lässt den Stamm jedes Jahr dicker werden.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="info-card"><h3>3. Splintholz</h3><p>Der äußere, hellere Bereich des Holzes. Durch feine Leitungsbahnen wird hier Wasser mit gelösten Mineralstoffen von den Wurzeln bis in die Krone geleitet.</p></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="info-card"><h3>4. Kernholz & Jahresringe</h3><p>Das dunklere, abgestorbene Innere verleiht dem Baum maximale Stabilität. An den Jahresringen lässt sich das Alter sowie das damalige Wetter ablesen.</p></div>', unsafe_allow_html=True)

# --- ВКЛАДКА 2: ВИДЫ ДРЕВЕСИНЫ ---
with tab2:
    st.header("Nadelholz und Laubholz im Vergleich")
    st.write("Je nachdem, welches Produkt hergestellt werden soll, benötigt die Industrie unterschiedliche Holzarten mit spezifischen Fasereigenschaften.")

    col_a, col_b = st.columns(2, gap="large")
    with col_a:
        st.image(
            "https://cdn.pixabay.com/photo/2015/06/19/21/24/avenue-815297_1280.jpg",
            caption="Nadelwald (Fichte und Kiefer) als Hauptlieferant für lange Zellulosefasern (Quelle: Pixabay)",
            use_container_width=True
        )
        st.markdown("""
        <div class="info-card">
            <h3>Nadelholz (z. B. Fichte, Kiefer, Tanne)</h3>
            <p>Nadelbäume wachsen relativ schnell und haben gerade Stämme. Ihre Zellulosefasern sind mit <b>3 bis 4 Millimetern</b> besonders lang. 
            Dadurch verhaken sie sich beim Verfilzen sehr gut und sorgen für <b>reißfestes Papier</b> (z. B. Zeitungspapier, Verpackungskartons).</p>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.image(
            "https://cdn.pixabay.com/photo/2017/09/12/13/21/forest-2742322_1280.jpg",
            caption="Laubwald (Buche und Birke) liefert dichte, kurze Fasern für glatte Papiersorten (Quelle: Pixabay)",
            use_container_width=True
        )
        st.markdown("""
        <div class="info-card">
            <h3>Laubholz (z. B. Buche, Birke, Eiche)</h3>
            <p>Laubbäume wachsen langsamer und bilden oft ein dichteres, schwereres Holz. Ihre Fasern sind nur etwa <b>1 Millimeter</b> lang. 
            In der Papierindustrie wird Laubholz beigemischt, um eine <b>glatte, gleichmäßige Oberfläche</b> für Schreib- und Druckpapier zu erzielen.</p>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("Übersicht der Eigenschaften")
    st.table({
        "Merkmal": ["Wachstumsgeschwindigkeit", "Faserlänge", "Holzdichte", "Typische Verwendung"],
        "Nadelholz (Fichte, Kiefer)": ["Schnell", "Lang (3–4 mm)", "Eher gering (weich)", "Bauholz, Karton, Zeitungspapier"],
        "Laubholz (Buche, Birke, Eiche)": ["Langsam", "Kurz (ca. 1 mm)", "Hoch (hart)", "Möbel, Parkett, feines Schreibpapier"]
    })

# --- ВКЛАДКА 3: ПРОИЗВОДСТВО БУМАГИ ---
with tab3:
    st.header("Industrielle Papierherstellung: Vom Stamm zum Blatt")
    
    c_left, c_right = st.columns([3, 2], gap="large")
    with c_left:
        st.markdown("""
        <div class="step-box">
            <b>Schritt 1: Entrinden und Zerkleinern (Hackschnitzel)</b><br>
            Die Baumstämme werden in großen rotierenden Trommeln von der Rinde befreit, da Rinde das Papier dunkel färben würde. Anschließend zerhacken Maschinen das Holz in daumengroße Stücke, die sogenannten Hackschnitzel.
        </div>
        <div class="step-box">
            <b>Schritt 2: Zellstoffgewinnung (Chemisch oder Mechanisch)</b><br>
            Um die Zellulosefasern vom Lignin zu trennen, werden die Hackschnitzel unter Druck und Hitze mit Chemikalien gekocht (Zellstoff) oder auf großen Schleifsteinen zerrieben (Holzschliff). Danach wird der Faserbrei oft umweltschonend mit Sauerstoff gebleicht.
        </div>
        <div class="step-box">
            <b>Schritt 3: Stoffauflauf und Siebpartie</b><br>
            Der Faserbrei besteht zu etwa <b>99 % aus Wasser</b> und nur zu <b>1 % aus Fasern</b>. Diese Suspension wird gleichmäßig auf ein schnell laufendes, feinmaschiges Sieb gespritzt. Das Wasser tropft ab und die Fasern verfilzen zu einer dünnen Papierbahn.
        </div>
        <div class="step-box">
            <b>Schritt 4: Pressen, Trocknen und Glätten</b><br>
            Schwere Walzen pressen das restliche Wasser heraus. Danach läuft die Bahn über beheizte Trockenzylinder, wird mit Stärke geleimt (damit Tinte nicht verläuft) und auf riesige Rollen (Tamboure) aufgewickelt.
        </div>
        """, unsafe_allow_html=True)

    with c_right:
        st.image(
            "https://cdn.pixabay.com/photo/2017/08/06/22/01/books-2596809_1280.jpg",
            caption="Fertige Papierprodukte: Bücher, Hefte und Drucksachen aus Zellulosefasern (Quelle: Pixabay)",
            use_container_width=True
        )
        st.warning(
            "**Wichtiger Unterschied:** Papier aus **Holzschliff** enthält noch viel Lignin. Es ist günstig, vergilbt aber schnell (z. B. Tageszeitungen). "
            "Papier aus reinem **Zellstoff** ist frei von Lignin, deutlich alterungsbeständiger und strahlend weiß (z. B. Schulhefte)."
        )

# --- ВКЛАДКА 4: ПЕРЕРАБОТКА И ЭКОЛОГИЯ ---
with tab4:
    st.header("Altpapier-Recycling und Ressourcenschonung")
    
    r1, r2 = st.columns([2, 3], gap="large")
    with r1:
        st.image(
            "https://cdn.pixabay.com/photo/2016/11/29/09/16/cardboard-1868658_1280.jpg",
            caption="Gesammeltes Altpapier und Kartonagen für den Recyclingkreislauf (Quelle: Pixabay)",
            use_container_width=True
        )
    with r2:
        st.markdown("""
        Deutschland gehört weltweit zu den Spitzenreitern beim Papierrecycling: Über **75 % des verbrauchten Papiers** 
        werden über die Blaue Tonne gesammelt und wiederverwertet. Im sogenannten **Pulper** (einer Art riesigem Mixer) 
        wird das Altpapier mit Wasser aufgelöst. Durch das **Deinking-Verfahren** werden Druckfarben mithilfe von 
        Seifenlauge und Luftblasen herausgewaschen.
        
        Da Papierfasern bei jedem Recyclingvorgang mechanisch beansprucht werden und kürzer werden, lässt sich eine 
        Faser etwa **5- bis 7-mal** wiederverwenden, bevor frische Primärfasern aus Holz beigemischt werden müssen.
        """)

    st.subheader("Interaktiver Umwelt-Rechner für unsere Schule")
    st.write("Berechne, wie viel Energie und Wasser gespart werden, wenn statt Frischfaserpapier konsequent Recyclingpapier genutzt wird:")
    
    kg_paper = st.slider("Menge an verwendetem Recyclingpapier (in Kilogramm):", min_value=10, max_value=1000, value=250, step=10)
    
    m1, m2, m3 = st.columns(3)
    m1.metric("Eingespartes Wasser", f"{kg_paper * 45:,} Liter".replace(",", "."), "ca. 60 % weniger Wasserverbrauch")
    m2.metric("Eingesparte Energie", f"{kg_paper * 3:,} kWh".replace(",", "."), "ca. 50 % weniger Strom & Wärme")
    m3.metric("Geschontes Holz", f"{round(kg_paper * 2.2, 1)} kg", "Kein frischer Holzeinschlag nötig")

# --- ВКЛАДКА 5: ПРОВЕРКА ЗНАНИЙ ---
with tab5:
    st.header("Wissenstest: Bist du fit für den Naturwissenschaften-Test?")
    st.write("Beantworte die folgenden vier Fragen zu den Inhalten dieser Präsentation:")

    with st.form("quiz_form"):
        q1 = st.radio(
            "1. Welcher Bestandteil des Holzes sorgt für die Reißfestigkeit von Papier?",
            ["Zellulose", "Lignin", "Harz", "Stärke"]
        )
        q2 = st.radio(
            "2. Warum vergilbt Zeitungspapier im Sonnenlicht besonders schnell?",
            ["Weil es zu viel Wasser enthält", "Weil es noch Lignin (Holzstoff) enthält", "Weil es aus Eichenholz besteht"]
        )
        q3 = st.radio(
            "3. Wie hoch ist der Wasseranteil im Faserbrei zu Beginn der Siebpartie?",
            ["Etwa 50 %", "Etwa 75 %", "Etwa 99 %"]
        )
        q4 = st.radio(
            "4. Wie oft kann eine Papierfaser im Durchschnitt recycelt werden?",
            ["Unendlich oft", "Etwa 5- bis 7-mal", "Maximal 1-mal"]
        )

        submitted = st.form_submit_button("Ergebnisse auswerten")

        if submitted:
            score = 0
            if q1 == "Zellulose":
                score += 1
            if q2 == "Weil es noch Lignin (Holzstoff) enthält":
                score += 1
            if q3 == "Etwa 99 %":
                score += 1
            if q4 == "Etwa 5- bis 7-mal":
                score += 1

            st.divider()
            if score == 4:
                st.success(f"Hervorragend! Du hast {score} von 4 Punkten erreicht – perfekt vorbereitet!")
            elif score >= 2:
                st.info(f"Gut gemacht! Du hast {score} von 4 Punkten erreicht. Schau dir die anderen Abschnitte noch einmal kurz an.")
            else:
                st.warning(f"Du hast {score} von 4 Punkten erreicht. Lies dir die Informationen in den Tabs 1 bis 4 noch einmal durch!")
