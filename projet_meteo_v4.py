import datetime
import zlib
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


def convergence(t):
    """Prime pure estimée avec les n premières années + intervalle de confiance à 95 % (± 1,96 erreur-type)."""
    S = t["S"]
    n = np.arange(1, len(S) + 1)
    moy = S.expanding().mean()
    se = S.expanding().std() / np.sqrt(n)
    out = pd.DataFrame({"n": n, "Prime pure": moy.values, "bas": (moy - 1.96 * se).values, "haut": (moy + 1.96 * se).values})
    return out.iloc[MIN_HISTORIQUE - 1:]


def backtest_fenetres(t, fenetres):
    """Compare plusieurs longueurs d'historique sur les mêmes années de test : prime estimée vs sinistre réel."""
    S = t["S"]
    test = [a for a in t.index if a >= t.index.min() + max(fenetres)]
    if len(test) < 3:
        return None, test
    reel = S.loc[test].to_numpy()
    lignes = []
    for nom, f in [(f"{n} ans", n) for n in fenetres] + [("Toutes les années précédentes (méthode retenue)", None)]:
        P = np.array([S.loc[a - f:a - 1].mean() if f else S.loc[:a - 1].mean() for a in test])
        lignes.append({"Historique": nom, "Erreur absolue moyenne (€)": np.abs(P - reel).mean(),
                       "Biais moyen (€)": (P - reel).mean(), "Sinistres / primes": reel.sum() / P.sum()})
    return pd.DataFrame(lignes).set_index("Historique"), test


def tendance(S):
    """Pente (€ par an) de la droite de régression des sinistres annuels, et sa statistique t."""
    x = S.index.to_numpy(dtype=float)
    y = S.to_numpy()
    pente, origine = np.polyfit(x, y, 1)
    res = y - (pente * x + origine)
    se = np.sqrt((res ** 2).sum() / (len(x) - 2) / ((x - x.mean()) ** 2).sum())
    return pente, pente / se


def l1(txt):
    """La police de base du PDF ne gère que le latin-1 : on remplace les caractères non supportés."""
    return str(txt).encode("latin-1", "replace").decode("latin-1")


def generer_devis_pdf(client, entreprise, ville, date_souscr, ca, cf, pivot, charg, prime_pure, prime, seuil, n_annees):
    """Devis en PDF : bandeau de titre, client, garantie en clair, paramètres, tarif détaillé, conditions, signatures."""
    fin = date_souscr + datetime.timedelta(days=364)
    aujourdhui = datetime.date.today()
    numero = f"MET-{aujourdhui:%Y%m%d}-{zlib.crc32((client + ville).encode()) % 10000:04d}"  # numéro de devis
    pdf_eur = lambda x: eur(x, 2).replace("€", "EUR")  # la police de base du PDF n'affiche pas toujours le symbole €

    pdf = FPDF()
    pdf.set_auto_page_break(False)
    pdf.add_page()

    def titre(texte):  # titre de section avec un filet fin dessous
        pdf.ln(4)
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(27, 31, 75)
        pdf.cell(0, 8, l1(texte), new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(217, 222, 240)
        pdf.line(pdf.l_margin, pdf.get_y(), 210 - pdf.r_margin, pdf.get_y())
        pdf.ln(2)
        pdf.set_text_color(40, 40, 40)

    def tableau(lignes):  # lignes alternées gris clair / blanc
        pdf.set_font("Helvetica", "", 11)
        for k, (label, val) in enumerate(lignes):
            if k % 2 == 0:
                pdf.set_fill_color(244, 246, 252)
            else:
                pdf.set_fill_color(255, 255, 255)
            pdf.cell(105, 8, l1(" " + label), fill=True)
            pdf.cell(0, 8, l1(val), fill=True, align="R", new_x="LMARGIN", new_y="NEXT")

    # bandeau de titre
    pdf.set_fill_color(27, 31, 75)
    pdf.rect(0, 0, 210, 34, "F")
    pdf.set_xy(10, 9)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 9, "DEVIS - ASSURANCE METEO", new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(10)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, l1(f"Devis n° {numero}  |  édité le {aujourdhui:%d/%m/%Y}"))
    pdf.set_y(38)

    titre("Le client")
    tableau([("Client", client), ("Nom du restaurant", entreprise), ("Localisation", ville)])

    titre("Votre garantie")
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(0, 5, l1(
        f"Chaque jour où la pluie dépasse {seuil:.2f} mm, votre commerce perd de l'argent. "
        "L'assurance vous verse alors la différence : votre résultat du jour est ramené à 0 EUR au lieu d'être négatif. "
        "Les jours sans perte, aucune indemnité n'est versée."), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    tableau([
        ("Garantie", "Résultat journalier positif ou nul"),
        ("Période couverte", f"du {date_souscr:%d/%m/%Y} au {fin:%d/%m/%Y}"),
        ("Chiffre d'affaires max journalier (CA)", pdf_eur(ca)),
        ("Coûts fixes journaliers (Cf)", pdf_eur(cf)),
        ("Seuil de pluie pivot", f"{pivot:g} mm/jour"),
        ("Seuil critique (perte au-delà)", f"{seuil:.2f} mm/jour"),
    ])

    titre("Votre tarif")
    tableau([
        ("Prime pure (sinistre annuel moyen)", pdf_eur(prime_pure)),
        (f"Chargement de sécurité ({charg} %)", pdf_eur(prime - prime_pure)),
    ])
    pdf.ln(3)
    pdf.set_fill_color(196, 30, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(105, 14, "  Prime annuelle à payer", fill=True)
    pdf.cell(0, 14, pdf_eur(prime) + "  ", fill=True, align="R", new_x="LMARGIN", new_y="NEXT")

    titre("Conditions")
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(90, 90, 90)
    pdf.multi_cell(0, 4.5, l1(
        f"- Prime payable en une fois à la date de souscription ({date_souscr:%d/%m/%Y}).\n"
        f"- Tarif estimé à partir de {n_annees} années de relevés de pluie à {ville} (Open-Meteo).\n"
        "- Devis valable 30 jours à compter de sa date d'édition."), new_x="LMARGIN", new_y="NEXT")

    # cases de signature
    y = max(pdf.get_y() + 8, 232)
    pdf.set_draw_color(27, 31, 75)
    pdf.set_text_color(27, 31, 75)
    for x, nom, consigne in [(10, "Le client", 'Date, mention "Bon pour accord" et signature'),
                             (110, "L'assureur", "Date, cachet et signature")]:
        pdf.rect(x, y, 90, 42)
        pdf.set_xy(x + 3, y + 2)
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(84, 5, l1(nom))
        pdf.set_xy(x + 3, y + 8)
        pdf.set_font("Helvetica", "", 8)
        pdf.set_text_color(90, 90, 90)
        pdf.cell(84, 4, l1(consigne))
        pdf.set_text_color(27, 31, 75)

    return bytes(pdf.output())


GUIDE = """
**À quoi ça sert ?** Si votre commerce vend moins quand il pleut, cette assurance vous garantit un **résultat journalier jamais négatif** pendant 365 jours, en échange d'une **prime annuelle** payée à la souscription.

**Comment fonctionne la garantie ?**
- Plus il pleut, moins vous vendez : le chiffre d'affaires du jour est proportionnel à `(pluie pivot − pluie du jour) / pluie pivot`.
- À partir du **seuil critique** de pluie, vos ventes ne couvrent plus vos coûts fixes : la journée est à perte.
- Ces jours-là, l'assurance vous verse exactement la perte, donc votre résultat du jour est ramené à 0 €.
- Les jours sans perte, rien n'est versé.

**Comment l'utiliser ?**
1. Renseignez votre **nom**, le **nom de votre restaurant**, sa **ville** et la **date de souscription**.
2. Indiquez votre **CA maximum d'une journée** (journée sans pluie) et vos **coûts fixes journaliers** (électricité, abonnements...). Le CA max doit être supérieur aux coûts fixes.
3. Choisissez la **pluie pivot** : la quantité de pluie (mm/jour) à partir de laquelle vous ne vendez plus rien.
4. Cliquez sur **Calculer**, puis téléchargez votre **devis en PDF** dans l'onglet « Tarification et devis ».
5. Pour souscrire, **imprimez le devis, datez-le et signez-le** dans la case « Le client ».

**Exemple :** CA max 1 000 €, coûts fixes 300 €, pluie pivot 10 mm. Le seuil critique est 10 × (1 − 300/1 000) = **7 mm** : au-delà de 7 mm de pluie, vos ventes (moins de 300 €) ne couvrent plus vos coûts fixes et l'assurance complète.

**Comment lire les résultats ?**
- **Tarification et devis** : la prime annuelle à payer et le devis téléchargeable.
- **Analyse rétrospective par année** : ce qui se serait passé si vous vous étiez assuré une année passée (prime calculée avec les seules années précédentes).
- **Vue d'ensemble historique** : la même comparaison sur toutes les années.
- **Choix de l'historique** : pourquoi la prime est calculée sur toutes les années de pluie disponibles.

**À savoir :** la prime est une **estimation fondée sur le passé** ; la météo future peut s'en écarter. Les données de pluie proviennent d'Open-Meteo (modèles météo, pas un pluviomètre placé devant votre commerce). Plus la pluie pivot est basse, plus vous êtes protégé et plus la prime est élevée.
"""


# SAISIE
with st.expander("Guide client : comment ça marche ?"):
    st.markdown(GUIDE)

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

tab1, tab2, tab3, tab4 = st.tabs([
    "Tarification et devis",
    "Analyse rétrospective par année",
    "Vue d'ensemble historique",
    "Choix de l'historique",
])

# TARIF + DEVIS
with tab1:
    m1, m2, m3 = st.columns(3)
    m1.metric("Seuil critique de pluie (pl*)", f"{seuil:.2f} mm/jour")
    m2.metric("Prime pure espérée E[S]", eur(prime_pure, 2))
    m3.metric("Prime annuelle", eur(prime, 2))
    st.caption(f"Estimation sur {len(t)} années ({t.index.min()}–{t.index.max()}) à {ville}.")

    fin_devis = date_souscr + datetime.timedelta(days=364)
    with st.container(border=True):
        st.subheader("Devis")
        st.write(f"**Client :** {client_nom} — {entreprise} ({ville})")
        st.write(f"**Période couverte :** du {date_souscr:%d/%m/%Y} au {fin_devis:%d/%m/%Y}")
        st.write(f"**Garantie :** résultat journalier positif ou nul (seuil critique de pluie : {seuil:.2f} mm/jour).")

        pdf_devis = generer_devis_pdf(
            client_nom, entreprise, ville, date_souscr, ca_max, cf, pivot, chargement,
            round(prime_pure, 2), round(prime, 2), seuil, len(t),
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


# CHOIX DE L'HISTORIQUE
with tab4:
    st.write(
        f"**Pourquoi utiliser tout l'historique disponible ({t.index.min()}–{t.index.max()}, soit {len(t)} ans) ?** "
        "Trop peu d'années rendent la prime instable (quelques années très pluvieuses la font exploser) ; "
        "trop d'années mélangent des climats anciens et récents. En climatologie, on retient classiquement "
        "**30 ans** (durée d'une « normale climatique » selon l'OMM) : notre historique dépasse ce minimum. "
        "Ce choix est une **décision technique de l'assureur**, identique pour tous les clients : "
        "le client ne le règle pas (sinon il choisirait la durée qui donne la prime la plus basse). "
        "Trois vérifications sur les données de cette ville :"
    )

    st.markdown("**1. La prime se stabilise-t-elle quand on ajoute des années ?**")
    conv = convergence(t)
    base = alt.Chart(conv)
    band = base.mark_area(opacity=0.18, color="#c41e78").encode(x=alt.X("n:Q", title="Nombre d'années d'historique"), y=alt.Y("bas:Q", title="Prime pure (€)", scale=alt.Scale(zero=False)), y2="haut:Q")
    ligne = base.mark_line(strokeWidth=2.5, color="#c41e78").encode(x="n:Q", y="Prime pure:Q", tooltip=["n", alt.Tooltip("Prime pure:Q", format=",.0f")])
    st.altair_chart((band + ligne).properties(height=320), use_container_width=True)
    n_ref = min(10, int(conv["n"].max()))
    c10 = conv[conv["n"] == n_ref].iloc[0]
    cfin = conv.iloc[-1]
    st.caption(
        f"Bande = intervalle de confiance à 95 % de la moyenne. Incertitude relative : ± {(c10['haut'] - c10['Prime pure']) / c10['Prime pure']:.0%} "
        f"avec {n_ref} ans, ± {(cfin['haut'] - cfin['Prime pure']) / cfin['Prime pure']:.0%} avec {int(cfin['n'])} ans."
    )

    st.markdown("**2. Y a-t-il une tendance (le climat change-t-il) ?**")
    pente, tstat = tendance(t["S"])
    st.metric("Évolution des sinistres annuels", f"{pente:+,.1f} €/an".replace(",", " ").replace(".", ","), help=f"Statistique t = {tstat:.2f}. Au-delà de ±2, la tendance est significative.")
    if abs(tstat) < 2:
        st.success("Pas de tendance significative : un historique long est justifié, car il réduit l'incertitude sans biaiser la prime.")
    else:
        st.warning("Tendance significative : un historique plus court et plus récent serait plus prudent.")

    st.markdown("**3. Quelle longueur d'historique aurait le mieux prédit les sinistres réels ?**")
    bt, annees_test = backtest_fenetres(t, [5, 10, 15, 20])
    if bt is None:
        st.info("Pas assez d'années pour ce test.")
    else:
        st.dataframe(bt.style.format({"Erreur absolue moyenne (€)": "{:,.0f}", "Biais moyen (€)": "{:+,.0f}", "Sinistres / primes": "{:.2f}"}), use_container_width=True)
        st.caption(
            f"Test sur les mêmes années ({annees_test[0]}–{annees_test[-1]}) pour toutes les longueurs. "
            "Sinistres / primes proche de 1 = prime juste. Les écarts entre longueurs restent modestes : "
            "un sinistre annuel isolé est très aléatoire, aucune fenêtre ne le prédit parfaitement."
        )
