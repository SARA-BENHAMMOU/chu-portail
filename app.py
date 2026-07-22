import streamlit as st
import sqlite3
import datetime
import unicodedata

st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap');
* {font-family: 'Roboto', sans-serif;}
[data-testid="stSidebar"] {background: #1a2942; border-right: 3px solid #0066cc;}
[data-testid="stSidebar"] * {color: white !important;}
.stButton>button {background: #0066cc; color: white; border-radius: 4px; border: none; padding: 10px 25px; font-size: 14px; font-weight: 500;}
.stButton>button:hover {background: #0052a3;}
h1 {color: #1a2942; font-weight: 300; font-size: 28px; border-left: 4px solid #0066cc; padding-left: 15px; border-bottom: none;}
h2 {color: #1a2942; font-weight: 400;}
h3 {color: #0066cc; font-weight: 500;}
div[data-testid="metric-container"] {background: #f8f9fa; border-radius: 4px; padding: 20px; border-top: 3px solid #0066cc; box-shadow: 0 2px 8px rgba(0,0,0,0.08);}
div[data-testid="metric-container"] label {color: #666 !important; font-size: 12px; text-transform: uppercase;}
div[data-testid="metric-container"] [data-testid="metric-value"] {color: #1a2942 !important; font-size: 32px; font-weight: 700;}
.card {background: white; border-radius: 4px; padding: 20px; border: 1px solid #e0e0e0; box-shadow: 0 2px 8px rgba(0,0,0,0.06); margin-bottom: 10px;}
.footer {background: #1a2942; padding: 20px; color: #a0b4cc; text-align: center; margin-top: 40px; font-size: 13px;}
</style>''', unsafe_allow_html=True)


def normaliser(texte):
    """Enleve les accents et met en minuscules pour que la comparaison
    fonctionne peu importe comment l'utilisateur ecrit sa question."""
    texte = texte.lower()
    texte = unicodedata.normalize('NFD', texte)
    texte = ''.join(ch for ch in texte if unicodedata.category(ch) != 'Mn')
    return texte


db_path = "chu.db"
conn = sqlite3.connect(db_path, check_same_thread=False)
c = conn.cursor()
c.execute("CREATE TABLE IF NOT EXISTS specialites (id INTEGER PRIMARY KEY, nom TEXT, description TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS medecins (id INTEGER PRIMARY KEY, nom TEXT, specialite_id INTEGER, disponible INTEGER)")
c.execute("CREATE TABLE IF NOT EXISTS rendez_vous (id INTEGER PRIMARY KEY, patient_nom TEXT, patient_tel TEXT, medecin_id INTEGER, date TEXT, heure TEXT)")

# INSERT OR REPLACE : ecrase les anciennes donnees (ex: sans accents) par les nouvelles
# a chaque demarrage, plutot que de les inserer une seule fois puis ne plus y toucher.
c.executemany("INSERT OR REPLACE INTO specialites VALUES (?,?,?)", [
    (1, "Cardiologie", "Maladies du cœur et des vaisseaux sanguins"),
    (2, "Pédiatrie", "Soins médicaux spécialisés pour les enfants"),
    (3, "Neurologie", "Maladies du cerveau et du système nerveux"),
    (4, "Urgences", "Prise en charge d'urgence 24h/24 - 7j/7"),
    (5, "Gynécologie", "Santé de la femme et suivi de maternité"),
    (6, "Radiologie", "Imagerie médicale et diagnostic radiologique"),
    (7, "Chirurgie", "Interventions chirurgicales générales"),
    (8, "Dermatologie", "Maladies de la peau et des muqueuses"),
    (9, "Ophtalmologie", "Maladies des yeux et de la vision"),
    (10, "Orthopédie", "Maladies des os et des articulations"),
    (11, "Pneumologie", "Maladies des poumons et des voies respiratoires"),
    (12, "Endocrinologie", "Maladies hormonales et métaboliques")
])
c.executemany("INSERT OR REPLACE INTO medecins VALUES (?,?,?,?)", [
    (1, "Dr. Ahmed Benali", 1, 1), (2, "Dr. Fatima Zohra", 2, 1), (3, "Dr. Karim Mansouri", 3, 1),
    (4, "Dr. Salma Idrissi", 5, 1), (5, "Dr. Youssef Alami", 6, 1), (6, "Dr. Nadia Berrada", 7, 1),
    (7, "Dr. Hassan Tazi", 8, 1), (8, "Dr. Meryem Alaoui", 9, 1), (9, "Dr. Omar Benjelloun", 10, 1),
    (10, "Dr. Zineb Chraibi", 11, 1), (11, "Dr. Rachid Filali", 12, 1), (12, "Dr. Houda Bennis", 4, 1),
    (13, "Dr. Khalid Amrani", 1, 1), (14, "Dr. Sanaa Lahlou", 2, 1), (15, "Dr. Tariq Moussaoui", 3, 0)
])
conn.commit()

st.set_page_config(page_title="CHU Mohammed VI - Oujda", page_icon="🏥", layout="wide")

st.markdown('<div style="background:#1a2942;padding:20px 30px;color:white;border-bottom:3px solid #0066cc;display:flex;justify-content:space-between;align-items:center;"><div><h2 style="color:white;margin:0;font-weight:300;font-size:22px;">🏥 CHU Mohammed VI — Oujda</h2><p style="color:#a0b4cc;margin:4px 0 0 0;font-size:13px;">Centre Hospitalier Universitaire · Portail Patient</p></div><div style="text-align:right;"><p style="color:#a0b4cc;margin:0;font-size:13px;">📞 Urgences: <b style="color:white;">15</b></p><p style="color:#a0b4cc;margin:0;font-size:13px;">🕐 Ouvert 24h/24</p></div></div>', unsafe_allow_html=True)

st.sidebar.markdown("### 🏥 CHU Mohammed VI")
st.sidebar.markdown("<p style='color:#a0b4cc;font-size:12px;'>PORTAIL PATIENT</p>", unsafe_allow_html=True)
st.sidebar.markdown("---")
page = st.sidebar.selectbox("MENU", ["🏠 Accueil", "🩺 Spécialités", "👨 Médecins", "📅 Rendez-vous", "🤖 Assistant", "ℹ️ Informations"])
st.sidebar.markdown("---")
st.sidebar.markdown("<p style='color:#a0b4cc;font-size:12px;'>CONTACT RAPIDE</p>", unsafe_allow_html=True)
st.sidebar.markdown("📞 036-XX-XX-XX")
st.sidebar.markdown("🚨 Urgences: 15")
st.sidebar.markdown("📧 contact@chu-oujda.ma")

if page == "🏠 Accueil":
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("Portail Patient")
    st.markdown("<p style='color:#666;font-size:16px;margin-top:-10px;'>Bienvenue au Centre Hospitalier Universitaire Mohammed VI d'Oujda</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Spécialités", "12", "disponibles")
    col2.metric("Médecins", "15", "experts")
    col3.metric("Lits", "500+", "capacité")
    col4.metric("Patients", "200+", "par jour")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("## Nos Services")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="card"><h3>🩺 Consultations</h3><p style="color:#666;font-size:14px;">Prenez rendez-vous avec nos spécialistes rapidement et facilement en ligne.</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card"><h3>🚨 Urgences 24h/24</h3><p style="color:#666;font-size:14px;">Notre équipe d\'urgence est disponible 24h/24 et 7j/7 pour vous prendre en charge.</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="card"><h3>📋 Suivi Médical</h3><p style="color:#666;font-size:14px;">Un suivi personnalisé et rigoureux pour chaque patient du CHU.</p></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("## Témoignages")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="card"><p style="color:#0066cc;">★★★★★</p><p style="color:#444;font-size:14px;font-style:italic;">"Service excellent, personnel très professionnel."</p><p style="color:#999;font-size:13px;">— Fatima B.</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card"><p style="color:#0066cc;">★★★★★</p><p style="color:#444;font-size:14px;font-style:italic;">"Prise en charge rapide aux urgences. Je recommande vivement."</p><p style="color:#999;font-size:13px;">— Mohammed K.</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="card"><p style="color:#0066cc;">★★★★★</p><p style="color:#444;font-size:14px;font-style:italic;">"Les médecins sont très compétents. Mon suivi est parfait."</p><p style="color:#999;font-size:13px;">— Aicha R.</p></div>', unsafe_allow_html=True)
    st.markdown('<div class="footer">© 2026 CHU Mohammed VI — Oujda · Tous droits réservés · contact@chu-oujda.ma</div>', unsafe_allow_html=True)

elif page == "🩺 Spécialités":
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("Spécialités Médicales")
    recherche = st.text_input("🔍 Rechercher une spécialité")
    st.markdown("---")
    icons = ["❤️", "👶", "🧠", "🚨", "🌸", "🔬", "⚕️", "🧴", "👁️", "🦴", "🫁", "⚗️"]
    for i, s in enumerate(c.execute("SELECT * FROM specialites").fetchall()):
        if recherche.lower() in s[1].lower() or recherche == "":
            col1, col2 = st.columns([1, 8])
            col1.markdown(f"## {icons[i]}")
            col2.markdown(f"**{s[1]}**")
            col2.markdown(f"<p style='color:#666;font-size:14px;'>{s[2]}</p>", unsafe_allow_html=True)
            st.markdown("---")

elif page == "👨 Médecins":
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("Notre Équipe Médicale")
    recherche = st.text_input("🔍 Rechercher un médecin")
    st.markdown("<br>", unsafe_allow_html=True)
    avatars = ["👨‍⚕️", "👩‍⚕️", "👨‍⚕️", "👩‍⚕️", "👨‍⚕️", "👩‍⚕️", "👨‍⚕️", "👩‍⚕️", "👨‍⚕️", "👩‍⚕️", "👨‍⚕️", "👩‍⚕️", "👨‍⚕️", "👩‍⚕️", "👨‍⚕️"]
    bureaux = ["Bureau 101", "Bureau 202", "Bureau 303", "Bureau 104", "Bureau 205", "Bureau 306", "Bureau 107", "Bureau 208", "Bureau 309", "Bureau 110", "Bureau 211", "Bureau 312", "Bureau 113", "Bureau 214", "Bureau 315"]
    medecins = c.execute("SELECT m.id,m.nom,s.nom,m.disponible FROM medecins m,specialites s WHERE m.specialite_id=s.id").fetchall()
    col1, col2 = st.columns(2)
    for i, m in enumerate(medecins):
        if recherche.lower() in m[1].lower() or recherche == "":
            dispo = "<span style='background:#e8f5e9;color:#2e7d32;padding:4px 12px;border-radius:20px;font-size:13px;'>● Disponible</span>" if m[3] == 1 else "<span style='background:#ffebee;color:#c62828;padding:4px 12px;border-radius:20px;font-size:13px;'>● Indisponible</span>"
            with (col1 if i % 2 == 0 else col2):
                st.markdown(f'<div class="card"><p style="font-size:24px;margin:0;">{avatars[i]}</p><p style="font-size:16px;font-weight:500;color:#1a2942;margin:5px 0;">{m[1]}</p><p style="font-size:13px;color:#0066cc;margin:0;">🏥 {m[2]}</p><p style="font-size:13px;color:#666;margin:3px 0;">🚪 {bureaux[i]}</p><p style="margin:8px 0 0 0;">{dispo}</p></div>', unsafe_allow_html=True)

elif page == "📅 Rendez-vous":
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("Prise de Rendez-vous")
    st.markdown("---")

    specialites_liste = ["Toutes les spécialités"] + [s[0] for s in c.execute("SELECT nom FROM specialites ORDER BY nom").fetchall()]
    specialite_choisie = st.selectbox("Spécialité", specialites_liste)

    if specialite_choisie == "Toutes les spécialités":
        medecins = c.execute("SELECT id,nom FROM medecins WHERE disponible=1").fetchall()
    else:
        medecins = c.execute(
            "SELECT m.id, m.nom FROM medecins m, specialites s "
            "WHERE m.specialite_id = s.id AND s.nom = ? AND m.disponible = 1",
            (specialite_choisie,)
        ).fetchall()

    noms = {m[1]: m[0] for m in medecins}

    col1, col2 = st.columns(2)
    with col1:
        nom = st.text_input("Nom complet")
        tel = st.text_input("Téléphone")
    with col2:
        if noms:
            med = st.selectbox("Médecin", list(noms.keys()))
        else:
            med = None
            st.warning("Aucun médecin disponible pour cette spécialité.")
        heure = st.selectbox("Heure", ["09:00", "10:00", "11:00", "14:00", "15:00", "16:00"])
    date = st.date_input("Date", min_value=datetime.date.today())
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Confirmer le Rendez-vous"):
        if not med:
            st.error("Veuillez choisir une spécialité qui a un médecin disponible.")
        elif nom and tel:
            c.execute("INSERT INTO rendez_vous VALUES (NULL,?,?,?,?,?)", (nom, tel, noms[med], str(date), heure))
            conn.commit()
            st.success("✅ Rendez-vous confirmé pour " + nom + " le " + str(date) + " à " + heure + " avec " + med)
            st.balloons()
        else:
            st.error("Veuillez remplir tous les champs.")

elif page == "🤖 Assistant":
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("Assistant Virtuel")
    st.markdown("---")

    # Mots-cles (avec ou sans accents, la fonction normaliser gere les deux)
    specialite_mots = {
        "Cardiologie": ["cardiologie", "cardiologue", "coeur", "cardiaque"],
        "Pédiatrie": ["pediatrie", "pediatre", "enfant", "bebe"],
        "Neurologie": ["neurologie", "neurologue", "cerveau", "nerf", "nerveux"],
        "Urgences": ["urgence", "urgent"],
        "Gynécologie": ["gynecologie", "gynecologue", "maternite", "grossesse"],
        "Radiologie": ["radiologie", "radiologue", "imagerie", "scanner", "irm"],
        "Chirurgie": ["chirurgie", "chirurgien", "operation"],
        "Dermatologie": ["dermatologie", "dermatologue", "peau"],
        "Ophtalmologie": ["ophtalmologie", "ophtalmologue", "yeux", "vue", "vision"],
        "Orthopédie": ["orthopedie", "orthopediste", "articulation", "fracture"],
        "Pneumologie": ["pneumologie", "pneumologue", "poumon", "respiratoire"],
        "Endocrinologie": ["endocrinologie", "endocrinologue", "hormone", "diabete", "thyroide"],
    }

    question = st.text_input("Votre question")
    if st.button("Envoyer"):
        if not question.strip():
            st.warning("Veuillez taper une question.")
        else:
            q = normaliser(question)
            veut_rdv = any(mot in q for mot in ["rendez", "rdv", "reserv", "consultation"])

            specialite_trouvee = None
            for nom_bd, mots in specialite_mots.items():
                if any(normaliser(mot) in q for mot in mots):
                    specialite_trouvee = nom_bd
                    break

            if any(mot in q for mot in ["bonjour", "salut", "bonsoir", "hello", "salam"]):
                st.info("Bonjour ! Comment puis-je vous aider ? (rendez-vous, urgences, horaires, médecins, adresse, spécialités)")

            elif specialite_trouvee:
                medecins_spe = c.execute(
                    "SELECT m.nom, m.disponible FROM medecins m, specialites s "
                    "WHERE m.specialite_id = s.id AND s.nom = ?", (specialite_trouvee,)
                ).fetchall()
                dispo_noms = [m[0] for m in medecins_spe if m[1] == 1]
                if dispo_noms:
                    reponse = f"Pour la spécialité **{specialite_trouvee}**, les médecins disponibles sont : {', '.join(dispo_noms)}."
                else:
                    reponse = f"Aucun médecin en {specialite_trouvee} n'est disponible actuellement."
                if veut_rdv:
                    reponse += " Rendez-vous dans la section 📅 Rendez-vous pour réserver directement avec l'un d'eux."
                st.info(reponse)

            elif veut_rdv:
                st.info("Pour prendre un RDV, allez dans la section 📅 Rendez-vous.")
            elif any(mot in q for mot in ["urgence", "urgent"]):
                st.error("Urgences ouvertes 24h/24 — Appelez le 15!")
            elif any(mot in q for mot in ["horaire", "heure", "ouvert", "ferme"]):
                st.info("Lundi-Vendredi: 08h00-17h00 | Urgences: 24h/24")
            elif any(mot in q for mot in ["medecin", "docteur", "specialiste", "praticien"]):
                st.info("Consultez la section 👨 Médecins pour voir nos praticiens.")
            elif any(mot in q for mot in ["adresse", "localisation", "situe"]):
                st.info("CHU Mohammed VI, Avenue de la Marche Verte, Oujda, Maroc")
            elif any(mot in q for mot in ["telephone", "contact", "numero", "appeler"]):
                st.info("Accueil: 036-XX-XX-XX | Urgences: 15")
            elif any(mot in q for mot in ["specialite"]):
                noms_spe = [s[0] for s in c.execute("SELECT nom FROM specialites").fetchall()]
                st.info("Nos spécialités : " + ", ".join(noms_spe))
            elif any(mot in q for mot in ["merci"]):
                st.info("Avec plaisir ! N'hésitez pas si vous avez d'autres questions.")
            else:
                st.warning("Je n'ai pas bien compris. Essayez : rendez-vous, urgences, horaires, médecin, adresse, spécialité (ex: cardiologue, pédiatre...)")

elif page == "ℹ️ Informations":
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("Informations Pratiques")
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="card"><h3>📍 Adresse</h3><p style="color:#666;font-size:14px;">CHU Mohammed VI<br>Avenue de la Marche Verte<br>Oujda, Maroc</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>🕐 Horaires</h3><p style="color:#666;font-size:14px;"><b>Consultations:</b> Lundi-Vendredi 08h00-17h00<br><b>Urgences:</b> 24h/24 - 7j/7</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card"><h3>📞 Contacts</h3><p style="color:#666;font-size:14px;"><b>Accueil:</b> 036-XX-XX-XX<br><b>Urgences:</b> 15<br><b>Email:</b> contact@chu-oujda.ma</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>🚗 Accès</h3><p style="color:#666;font-size:14px;">Bus: Lignes 3, 7, 12<br>Parking disponible sur place</p></div>', unsafe_allow_html=True)
    st.markdown('<div class="footer">© 2026 CHU Mohammed VI — Oujda · Tous droits réservés · contact@chu-oujda.ma</div>', unsafe_allow_html=True)
