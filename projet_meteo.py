import datetime
import numpy as np
import pandas as pd
import requests
import streamlit as st
import altair as alt
from fpdf import FPDF

st.set_page_config(page_title="Assurance Risque Météorologique", layout="wide")


def appliquer_style_web():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

        :root {
            --nuit: #1b1f4b;
            --framboise: #c41e78;
            --framboise-fonce: #9e1760;
            --turquoise: #0f8f82;
            --fond: #f4f6fc;
            --trait: #d9def0;
            --encre-douce: #4b5278;
            --police-titre: 'Bricolage Grotesque', 'Segoe UI', system-ui, sans-serif;
            --police-texte: 'IBM Plex Sans', 'Segoe UI', system-ui, sans-serif;
        }

        .stApp { background-color: var(--fond); }
        header[data-testid="stHeader"] { background: transparent; }
        footer { visibility: hidden; }
        .block-container { padding-top: 2.5rem !important; max-width: 1180px !important; }
        .stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp button, .stApp textarea {
            font-family: var(--police-texte) !important;
        }
        .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
            font-family: var(--police-titre) !important;
            color: var(--nuit);
            letter-spacing: -0.01em;
        }

        .hero-banner {
            background: var(--nuit);
            border-radius: 18px;
            padding: 1.9rem 2.4rem;
            margin-bottom: 1.75rem;
        }
        .hero-banner h1 {
            margin: 0 !important;
            padding: 0 !important;
            font-size: 2.1rem;
            line-height: 1.1;
            font-weight: 800;
            letter-spacing: -0.02em;
            color: #ffffff !important;
        }
        .hero-banner p {
            margin: 0.7rem 0 0 0;
            max-width: 44rem;
            font-size: 1rem;
            line-height: 1.5;
            color: #c9cef0 !important;
        }

        .section-bubble {
            font-family: var(--police-titre);
            color: var(--nuit);
            font-weight: 800;
            font-size: 2rem;
            letter-spacing: -0.02em;
            margin: 0.2rem 0 1rem 0;
        }

        [data-testid="stWidgetLabel"] p {
            color: var(--encre-douce);
            font-weight: 600;
            font-size: 0.95rem;
        }
        div[data-baseweb="input"], div[data-baseweb="base-input"] { border-radius: 10px !important; }
        div[data-baseweb="input"]:focus-within {
            border-color: var(--framboise) !important;
            box-shadow: 0 0 0 1px var(--framboise);
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #ffffff;
            border-color: var(--trait) !important;
            border-radius: 14px !important;
        }

        div.stButton > button[kind="primary"],
        div.stDownloadButton > button[kind="primary"] {
            background-color: var(--framboise) !important;
            border: none !important;
            color: #ffffff !important;
            border-radius: 999px !important;
            padding: 0.65rem 2rem !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            transition: background-color 0.15s ease;
        }
        div.stButton > button[kind="primary"] p,
        div.stDownloadButton > button[kind="primary"] p { color: #ffffff !important; }
        div.stButton > button[kind="primary"]:hover,
        div.stDownloadButton > button[kind="primary"]:hover { background-color: var(--framboise-fonce) !important; }
        div.stButton > button[kind="primary"]:focus-visible,
        div.stDownloadButton > button[kind="primary"]:focus-visible { outline: 3px solid var(--nuit); outline-offset: 2px; }

        div[data-baseweb="tab-list"] { gap: 0.5rem; }
        button[data-baseweb="tab"] p {
            font-weight: 600;
            font-size: 1rem;
            color: var(--encre-douce);
        }
        button[data-baseweb="tab"][aria-selected="true"] p { color: var(--nuit); }
        div[data-baseweb="tab-highlight"] { background-color: var(--framboise) !important; height: 3px !important; }
        div[data-baseweb="tab-border"] { background-color: var(--trait) !important; }

        div[data-testid="stMetric"] {
            background: #ffffff !important;
            border: 1px solid var(--trait) !important;
            border-left: 6px solid var(--nuit) !important;
            border-radius: 14px !important;
            padding: 18px 22px !important;
        }
        [data-testid="stColumn"]:nth-child(2) div[data-testid="stMetric"],
        [data-testid="column"]:nth-child(2) div[data-testid="stMetric"] {
            border-left-color: var(--framboise) !important;
        }
        [data-testid="stColumn"]:nth-child(3) div[data-testid="stMetric"],
        [data-testid="column"]:nth-child(3) div[data-testid="stMetric"] {
            border-left-color: var(--turquoise) !important;
        }
        [data-testid="stColumn"]:nth-child(4) div[data-testid="stMetric"],
        [data-testid="column"]:nth-child(4) div[data-testid="stMetric"] {
            border-left-color: #6366f1 !important;
        }
        div[data-testid="stMetricLabel"] p {
            color: var(--encre-douce) !important;
            font-weight: 600 !important;
            font-size: 0.95rem !important;
        }
        div[data-testid="stMetricValue"] div {
            font-family: var(--police-titre) !important;
            color: var(--nuit) !important;
            font-size: 2.1rem !important;
            font-weight: 800 !important;
            font-variant-numeric: tabular-nums;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid var(--trait);
            border-radius: 12px;
            overflow: hidden;
        }
        </style>

        <div class="hero-banner">
            <div>
                <h1>Assurance Météo</h1>
                <p>Tarification, devis et analyse rétrospective</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


appliquer_style_web()
st.markdown('<div class="section-bubble">Assurance Météo</div>', unsafe_allow_html=True)

MIN_HISTORIQUE = 5  # nombre minimal d'années d'historique pour calculer une prime


# FONCTIONS
# eur() affiche les montants à la française : espace pour les milliers, virgule pour les décimales
def eur(x, d=0):
    """Format français : 48 165 € ou 48 118,33 €"""
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",") + " €"


@st.cache_data(ttl=86400)  # garde en mémoire les données pendant 24h pour ne pas retélécharger la météo à chaque clic
def charger_pluie(ville):
    """Pluie journalière (mm) de 1990 à la dernière année complète (Open-Meteo)."""
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": ville, "count": 1, "language": "fr", "format": "json"},
        timeout=30,
    ).json()
    if not geo.get("results"):
        return None
    lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]
    meteo = requests.get(  # on demande la pluie de chaque jour entre le 1er janvier 1990 et le 31 décembre de l'année dernière
        "https://archive-api.open-meteo.com/v1/archive",
        params={"latitude": lat,"longitude": lon,"start_date": "1990-01-01",
            "end_date": f"{datetime.date.today().year - 1}-12-31",
            "daily": "precipitation_sum","timezone": "Europe/Paris"},timeout=60).json()
    df = pd.DataFrame(
        {"date": pd.to_datetime(meteo["daily"]["time"]), "pluie": meteo["daily"]["precipitation_sum"]}
    ).dropna()  # on retire les jours sans mesure qui fausseraient les calculs
    df["annee"] = df["date"].dt.year
    return df


def resultat_journalier(pluie, ca, cf, pivot):  # calcul de R
    """R_t = f_t * CA - Cf, avec f_t = (pivot - pl_t)/pivot borné entre 0 et 1."""
    f = np.clip((pivot - pluie) / pivot, 0.0, 1.0)
    return f * ca - cf


def table_annuelle(df, ca, cf, pivot):
    """Pour chaque année : résultat non assuré, sinistre S_a, résultat assuré (avant prime)."""
    d = df.copy()  # on copie le tableau pour ne pas modifier l'original
    d["R"] = resultat_journalier(d["pluie"].to_numpy(), ca, cf, pivot)  # on calcule le résultat R de chaque jour
    d["S"] = np.maximum(0.0, -d["R"])  # indemnité du jour ; S correspond à ce que l'assureur aurait payé dans l'année
    t = d.groupby("annee").agg(R_nass=("R", "sum"), S=("S", "sum"))
    t["R_ass"] = t["R_nass"] + t["S"]  # R_ass est le résultat annuel assuré (les jours à perte sont ramenés à 0)
    return t


def generer_devis_pdf(client, entreprise, ville, date_souscr, ca, cf, pivot, charg, prime):
    """Devis en PDF : bandeau de titre, tableau des paramètres, encadré du tarif."""
    fin = date_souscr + datetime.timedelta(days=364)
    pdf_eur = lambda x: eur(x, 2).replace("€", "EUR")  # la police de base du PDF n'affiche pas toujours le symbole €

    pdf = FPDF()
    pdf.add_page()

    # bandeau de titre
    pdf.set_fill_color(27, 31, 75)
    pdf.rect(0, 0, 210, 32, "F")
    pdf.set_y(11)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 10, "DEVIS - ASSURANCE METEO", align="C", new_x="LMARGIN", new_y="NEXT")

    # informations client
    pdf.set_y(42)
    pdf.set_text_color(40, 40, 40)
    pdf.set_font("Helvetica", "", 11)
    for label, val in [("Date d'édition", f"{datetime.date.today():%d/%m/%Y}"),("Client", client),
        ("Nom du restaurant", entreprise),("Localisation", ville)]:
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(40, 7, label)
        pdf.set_font("Helvetica", "", 11)
        pdf.cell(0, 7, val, new_x="LMARGIN", new_y="NEXT")

    # tableau des paramètres (lignes alternées gris clair / blanc)
    pdf.ln(8)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(27, 31, 75)
    pdf.cell(0, 8, "Paramètres de souscription", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(40, 40, 40)
    lignes = [
        ("Chiffre d'affaires max journalier (CA)", pdf_eur(ca)),
        ("Coûts fixes journaliers (Cf)", pdf_eur(cf)),
        ("Seuil de pluie pivot", f"{pivot} mm/jour"),
        ("Chargement de sécurité", f"{charg} %"),
        ("Garantie", "Résultat journalier positif ou nul"),
        ("Période couverte", f"du {date_souscr:%d/%m/%Y} au {fin:%d/%m/%Y}"),
    ]
    pdf.set_font("Helvetica", "", 11)
    for i, (label, val) in enumerate(lignes):
        if i % 2 == 0:
            pdf.set_fill_color(244, 246, 252)
        else:
            pdf.set_fill_color(255, 255, 255)
        pdf.cell(110, 8, " " + label, fill=True)
        pdf.cell(0, 8, val, fill=True, new_x="LMARGIN", new_y="NEXT")

    pdf.ln(10)
    pdf.set_fill_color(196, 30, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(110, 14, "  Tarif annuel TTC", fill=True)
    pdf.cell(0, 14, pdf_eur(prime), fill=True, align="R", new_x="LMARGIN", new_y="NEXT")

    return bytes(pdf.output())


# SAISIE
with st.container(border=True):
    st.subheader("Paramètres du client")
    c1, c2 = st.columns(2)
    client_nom = c1.text_input("Nom du client", "Les totally spies")
    entreprise = c2.text_input("Nom du restaurant", "Polytech Nice")
    ville = c1.text_input("Ville du commerce", "Nice")
    date_souscr = c2.date_input("Date de souscription", datetime.date.today(), format="DD/MM/YYYY")

    c3, c4, c5, c6 = st.columns(4)
    ca_max = c3.number_input("CA max journalier (€)", value=1000.0, step=50.0)
    cf = c4.number_input("Coûts fixes journaliers (€)", value=300.0, step=20.0)
    pivot = c5.number_input("Pluie pivot (mm/jour)", value=10.0, min_value=0.1, step=1.0)  # min_value = 0.1 empêche un pivot de 0, pour ne pas faire une division par 0
    chargement = c6.slider("Marge de sécurité (%)", 0, 30, 0)

    if st.button("Calculer", type="primary"):
        st.session_state["calcule"] = True

if not st.session_state.get("calcule"):
    st.stop()

if ca_max <= cf:
    st.error("Le CA max doit être strictement supérieur aux coûts fixes (CA > Cf).")
    st.stop()

with st.spinner(f"Récupération des données météo pour {ville}..."):
    df = charger_pluie(ville)
if df is None:
    st.error(f"Ville '{ville}' introuvable.")
    st.stop()

t = table_annuelle(df, ca_max, cf, pivot)
k = 1 + chargement / 100

prime_pure = t["S"].mean()  # On estime E[S] par la moyenne historique
prime = prime_pure * k
seuil = pivot * (1 - cf / ca_max)  # seuil de pluie au-delà duquel la journée est à perte

# Prime a priori de l'année a = moyenne des sinistres des années < a
t["P"] = [t.loc[t.index < a, "S"].mean() * k if (t.index < a).sum() >= MIN_HISTORIQUE else np.nan for a in t.index]

retro = t.dropna(subset=["P"]).copy()  # on garde uniquement les années pour lesquelles une prime a pu être calculée
retro["R_net"] = retro["R_ass"] - retro["P"]  # résultat assuré net de la prime
retro["gain"] = retro["S"] - retro["P"]  # gain de l'assurance (= R_net - R_nass) : pertes évitées - prime payée

st.markdown("")

tab1, tab2, tab3 = st.tabs([
    "Tarification et devis",
    "Analyse rétrospective par année",
    "Vue d'ensemble historique",
])

# TARIF + DEVIS
with tab1:
    m1, m2, m3 = st.columns(3)
    m1.metric("Seuil critique de pluie (pl*)", f"{seuil:.2f} mm/jour")
    m2.metric("Prime pure espérée E[S]", eur(prime_pure, 2))
    m3.metric("Tarif Annuel TTC", eur(prime, 2))
    st.caption(f"Estimation sur {len(t)} années ({t.index.min()}–{t.index.max()}) à {ville}.")

    fin_devis = date_souscr + datetime.timedelta(days=364)
    with st.container(border=True):
        st.subheader("Devis")
        st.write(f"**Client :** {client_nom} — {entreprise} ({ville})")
        st.write(f"**Période couverte :** du {date_souscr:%d/%m/%Y} au {fin_devis:%d/%m/%Y}")
        st.write(f"**Garantie :** résultat journalier positif ou nul (seuil critique de pluie : {seuil:.2f} mm/jour).")

        pdf_devis = generer_devis_pdf(
            client_nom, entreprise, ville, date_souscr, ca_max, cf, pivot, chargement, round(prime, 2)
        )
        st.download_button(
            "Télécharger le devis (PDF)",
            pdf_devis,
            file_name=f"devis_{ville.lower()}_meteo.pdf",
            mime="application/pdf",
            type="primary",
        )

# RÉTROSPECTIVE PAR ANNÉE
with tab2:
    st.write(
        "Pour une année *a*, la prime est calculée **à partir des seules années précédentes** "
        "(information disponible à la souscription), puis comparée à ce qui s'est réellement passé."
    )

    st.write("**Les 3 années où s'assurer aurait été le plus favorable :**")
    st.dataframe(retro.nlargest(3, "gain")[["R_nass", "P", "R_ass", "R_net", "gain"]].round(0), use_container_width=True)

    a = st.selectbox("Année a", list(retro.index[::-1]))  # année "a" choisie par l'utilisateur sur le site
    r = retro.loc[a]

    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Résultat non assuré", eur(r["R_nass"]))
    r2.metric("Prime a priori P", eur(r["P"]))
    r3.metric("Résultat assuré", eur(r["R_ass"]))
    r4.metric("Résultat assuré net de P", eur(r["R_net"]), delta=eur(r["R_net"] - r["R_nass"]))

    df_bar = pd.DataFrame({
        "Catégorie": ["Non assuré", "Assuré (brut)", "Prime P", "Assuré net (R_ass − P)"],
        "Montant": [r["R_nass"], r["R_ass"], r["P"], r["R_net"]],
        "Couleur": ["#1b1f4b", "#0f8f82", "#c41e78", "#0f8f82" if r["gain"] > 0 else "#c41e78"]})
    bar_chart = (alt.Chart(df_bar).mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6, size=56)
        .encode(x=alt.X("Catégorie:N", sort=None, title="", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Montant:Q", title="Montant (€)"),color=alt.Color("Couleur:N", scale=None),
            tooltip=["Catégorie", alt.Tooltip("Montant:Q", format=",.0f")]).properties(height=320))
    st.altair_chart(bar_chart, use_container_width=True)

    if r["S"] > r["P"]:
        st.success(f"En {a}, s'assurer aurait été favorable : prime {eur(r['P'])} < pertes évitées {eur(r['S'])}.")
    else:
        st.info(f"En {a}, s'assurer n'aurait pas été rentable ex post : prime {eur(r['P'])} ≥ pertes évitées {eur(r['S'])}.")

# VUE D'ENSEMBLE HISTORIQUE
with tab3:
    st.subheader(f"Vue d'ensemble ({retro.index.min()}–{retro.index.max()})")
    courbes = retro[["R_nass", "R_net"]].rename(columns={"R_nass": "Non assuré", "R_net": "Assuré (net de la prime)"})
    courbes.index = courbes.index.astype(str)  # évite l'affichage « 1,992 »
    courbes_long = courbes.reset_index().melt(id_vars="annee", var_name="Série", value_name="Résultat")

    palette = alt.Scale(domain=["Non assuré", "Assuré (net de la prime)"],range=["#1b1f4b", "#c41e78"])

    graphe = (alt.Chart(courbes_long).mark_line(point=True, strokeWidth=2.5).encode(
            x=alt.X("annee:O", title="Année", axis=alt.Axis(labelAngle=-45)),
            y=alt.Y("Résultat:Q", title="Résultat annuel (€)", scale=alt.Scale(zero=False)),
            color=alt.Color("Série:N", title="", scale=palette, legend=alt.Legend(orient="top")),
            tooltip=["annee", "Série", alt.Tooltip("Résultat:Q", format=",.0f")]).properties(height=400))
    st.altair_chart(graphe, use_container_width=True)
