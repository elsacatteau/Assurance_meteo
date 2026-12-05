import datetime
from pathlib import Path
import re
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

FENETRE_HISTORIQUE = 15  # fenêtre glissante de référence (compromis biais climatique / variance)
CHARGEMENT_ASSUREUR = 10 #chargement de sécurité fixe de l'assureur (%)
MIN_HISTORIQUE = 5  # nombre minimal de périodes d'historique pour calculer une prime
JOURS_PERIODE = 365  # durée de la garantie en jours
DEBUT_HISTORIQUE = "1990-01-01"
DELAI_DONNEES_JOURS = 7  # délai de consolidation de l'archive Open-Meteo (J-7)


# FONCTIONS UTILITAIRES
def eur(x, d=0):
    """Format monétaire français : 48 165 € ou 48 118,33 €."""
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",") + " €"


@st.cache_data(ttl=86400)
def geocoder(ville):
    """Recherche jusqu'à 5 localités correspondant au nom saisi via Open-Meteo Geocoding."""
    rep = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": ville, "count": 5, "language": "fr", "format": "json"},
        timeout=30,
    )
    rep.raise_for_status()
    lieux = []
    for r in rep.json().get("results") or []:
        zone = ", ".join(x for x in [r.get("admin1"), r.get("country")] if x)
        lieux.append({
            "nom": r["name"],
            "label": f"{r['name']} ({zone})" if zone else r["name"],
            "latitude": r["latitude"],
            "longitude": r["longitude"],
        })
    return lieux


@st.cache_data(ttl=86400)
def charger_pluie(lat, lon):
    """Télécharge les précipitations journalières (mm) de 1990 à J-7 via l'API Open-Meteo."""
    fin = datetime.date.today() - datetime.timedelta(days=DELAI_DONNEES_JOURS)
    rep = requests.get(
        "https://archive-api.open-meteo.com/v1/archive",
        params={
            "latitude": lat,
            "longitude": lon,
            "start_date": DEBUT_HISTORIQUE,
            "end_date": fin.isoformat(),
            "daily": "precipitation_sum",
            "timezone": "Europe/Paris",
        },
        timeout=90,
    )
    rep.raise_for_status()
    meteo = rep.json()
    if "daily" not in meteo:
        raise ValueError("Réponse Open-Meteo invalide")
    df = pd.DataFrame(
        {"date": pd.to_datetime(meteo["daily"]["time"]), "pluie": meteo["daily"]["precipitation_sum"]}
    ).dropna()
    return df.reset_index(drop=True)


def resultat_journalier(pluie, ca, cf, pivot):
    """Calcule R_t = f_t * CA - Cf avec f_t = clip((pivot - pl_t) / pivot, 0, 1)."""
    f = np.clip((pivot - pluie) / pivot, 0.0, 1.0)
    return f * ca - cf


def debut_periode(annee, date_souscr):
    """Date anniversaire de souscription (jour/mois) pour une année donnée."""
    try:
        return pd.Timestamp(annee, date_souscr.month, date_souscr.day)
    except ValueError:  # gestion du 29 février sur une année non bissextile
        return pd.Timestamp(annee, 2, 28)


def table_periodes(df, ca, cf, pivot, date_souscr):
    """
    Construit la table des périodes complètes de 365 jours démarrant à la date anniversaire
    (jour/mois) de chaque année historique.
    Colonnes : debut, fin, R_nass (résultat non assuré), S (sinistre indemnisé), R_ass (résultat assuré avant prime).
    """
    d = df.set_index("date")
    R = pd.Series(resultat_journalier(d["pluie"].to_numpy(), ca, cf, pivot), index=d.index)
    S = np.maximum(0.0, -R)
    lignes = {}
    for a in range(d.index.min().year, d.index.max().year + 1):
        debut = debut_periode(a, date_souscr)
        fin = debut + pd.Timedelta(days=JOURS_PERIODE - 1)
        if debut < d.index.min() or fin > d.index.max():
            continue
        r_p = R.loc[debut:fin]
        if len(r_p) != JOURS_PERIODE:
            continue
        lignes[a] = {
            "debut": debut,
            "fin": fin,
            "R_nass": r_p.sum(),
            "S": S.loc[debut:fin].sum(),
        }
    t = pd.DataFrame.from_dict(lignes, orient="index")
    if t.empty:
        return t
    t.index.name = "annee"
    t["R_ass"] = t["R_nass"] + t["S"]
    return t


def convergence(t):
    """Prime pure cumulée avec n premières périodes et intervalle de confiance à 95 %."""
    S = t["S"]
    n = np.arange(1, len(S) + 1)
    moy = S.expanding().mean()
    se = S.expanding().std() / np.sqrt(n)
    out = pd.DataFrame({
        "n": n,
        "Prime pure": moy.values,
        "bas": (moy - 1.96 * se).values,
        "haut": (moy + 1.96 * se).values,
    })
    return out.iloc[MIN_HISTORIQUE - 1:]


def backtest_fenetres(t, fenetres, fenetre_retenue=FENETRE_HISTORIQUE):
    """Évalue plusieurs longueurs d'historique glissant sur les mêmes périodes de test (walk-forward sans look-ahead)."""
    S = t["S"]
    f_max = max(list(fenetres) + [fenetre_retenue])
    test = [a for a in t.index if (t["fin"] < t.loc[a, "debut"]).sum() >= f_max]
    if len(test) < 3:
        return None, test
    reel = S.loc[test].to_numpy()
    lignes = []
    configs = [(f"{n} ans" + (" (retenue)" if n == fenetre_retenue else ""), n) for n in fenetres]
    configs.append(("Tout l'historique antérieur", None))

    for nom, f in configs:
        preds = []
        for a in test:
            dispo = S.loc[t["fin"] < t.loc[a, "debut"]]
            preds.append(dispo.iloc[-f:].mean() if f else dispo.mean())
        P = np.array(preds)
        biais_rel = (P.sum() - reel.sum()) / reel.sum() if reel.sum() > 0 else np.nan
        vol_prime = (np.diff(P).std() / P.mean()) if (len(P) > 1 and P.mean() > 0) else np.nan
        lignes.append({
            "Fenêtre": nom,
            "RMSE (€)": np.sqrt(np.mean((P - reel) ** 2)),
            "Biais relatif": biais_rel,
            "Volatilité prime": vol_prime,
            "Écart-type prime (€)": np.std(P, ddof=1) if len(P) > 1 else np.nan,
        })
    return pd.DataFrame(lignes).set_index("Fenêtre"), test


def diagnostic_stationnarite(S, fenetre_recente=FENETRE_HISTORIQUE):
    """
    Test non paramétrique de Mann-Kendall (tendance monotone sans hypothèse de normalité)
    et comparaison entre l'historique ancien et la fenêtre récente retenue.
    """
    y = S.to_numpy(dtype=float)
    n = len(y)
    s_mk = 0
    for i in range(n - 1):
        s_mk += np.sum(np.sign(y[i + 1:] - y[i]))
    _, counts = np.unique(y, return_counts=True)
    tie_corr = np.sum(counts * (counts - 1) * (2 * counts + 5))
    var_s = (n * (n - 1) * (2 * n + 5) - tie_corr) / 18.0
    if var_s <= 0:
        z_mk = 0.0
    elif s_mk > 0:
        z_mk = (s_mk - 1) / np.sqrt(var_s)
    elif s_mk < 0:
        z_mk = (s_mk + 1) / np.sqrt(var_s)
    else:
        z_mk = 0.0

    if n > fenetre_recente:
        moy_rec = y[-fenetre_recente:].mean()
        moy_anc = y[:-fenetre_recente].mean()
        ecart_rel = (moy_rec - moy_anc) / moy_anc if moy_anc > 0 else np.nan
    else:
        moy_rec, moy_anc, ecart_rel = y.mean(), np.nan, np.nan

    return z_mk, moy_anc, moy_rec, ecart_rel


_PDF_REMPLACEMENTS = {
    "€": "EUR", "’": "'", "‘": "'", "“": '"', "”": '"',
    "–": "-", "—": "-", "−": "-", "≥": ">=", "≤": "<=",
    "…": "...", "•": "-", " ": " ", " ": " ",
}


def l1(txt):
    """Convertit les caractères Unicode courants vers latin-1 pour FPDF."""
    txt = str(txt)
    for a, b in _PDF_REMPLACEMENTS.items():
        txt = txt.replace(a, b)
    return txt.encode("latin-1", "replace").decode("latin-1")


def generer_devis_pdf(client, commerce, ville, date_souscr, ca, cf, pivot, charg, prime_pure, prime, seuil, n_annees):
    """Génère le devis commercial imprimable au format PDF."""
    fin = date_souscr + datetime.timedelta(days=JOURS_PERIODE - 1)
    aujourdhui = datetime.date.today()
    cle = f"{client}|{commerce}|{ville}|{date_souscr}|{ca}|{cf}|{pivot}|{charg}"
    numero = f"MET-{aujourdhui:%Y%m%d}-{zlib.crc32(cle.encode()) % 10000:04d}"
    pdf_eur = lambda x: eur(x, 2).replace("€", "EUR")

    pdf = FPDF()
    pdf.set_auto_page_break(False)
    pdf.add_page()

    def titre(texte):
        pdf.ln(4)
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(27, 31, 75)
        pdf.cell(0, 8, l1(texte), new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(217, 222, 240)
        pdf.line(pdf.l_margin, pdf.get_y(), 210 - pdf.r_margin, pdf.get_y())
        pdf.ln(2)
        pdf.set_text_color(40, 40, 40)

    def tableau(lignes):
        pdf.set_font("Helvetica", "", 11)
        for k, (label, val) in enumerate(lignes):
            if k % 2 == 0:
                pdf.set_fill_color(244, 246, 252)
            else:
                pdf.set_fill_color(255, 255, 255)
            pdf.cell(105, 8, l1(" " + label), fill=True)
            pdf.cell(0, 8, l1(val), fill=True, align="R", new_x="LMARGIN", new_y="NEXT")

    # Bandeau supérieur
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

    titre("Informations client")
    tableau([("Souscripteur", client), ("Nom du commerce", commerce), ("Localisation", ville)])

    titre("Garantie et paramètres retenus")
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(
        0,
        5,
        l1(
            f"Chaque jour où la pluviométrie dépasse le seuil critique de {seuil:.2f} mm, le résultat journalier "
            "devient négatif. L'assurance verse une indemnité égale à la perte constatée afin de ramener le "
            "résultat du jour à 0 EUR. Les jours sans perte ne donnent lieu à aucun versement."
        ),
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.ln(2)
    tableau([
        ("Objet de la garantie", "Maintien d'un résultat journalier >= 0 EUR"),
        ("Période de couverture (365 jours)", f"du {date_souscr:%d/%m/%Y} au {fin:%d/%m/%Y}"),
        ("Chiffre d'affaires max journalier (CA)", pdf_eur(ca)),
        ("Coûts fixes journaliers (Cf)", pdf_eur(cf)),
        ("Pluie journalière pivot", f"{pivot:g} mm/jour"),
        ("Seuil critique de déclenchement", f"{seuil:.2f} mm/jour"),
    ])

    titre("Tarification annuelle")
    tableau([
        ("Prime pure (espérance annuelle de sinistre)", pdf_eur(prime_pure)),
        (f"Chargement de sécurité ({charg} %)", pdf_eur(prime - prime_pure)),
    ])
    pdf.ln(3)
    pdf.set_fill_color(196, 30, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(105, 14, "  Prime annuelle à payer", fill=True)
    pdf.cell(0, 14, pdf_eur(prime) + "  ", fill=True, align="R", new_x="LMARGIN", new_y="NEXT")

    titre("Conditions générales de tarification")
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(90, 90, 90)
    pdf.multi_cell(
        0,
        4.5,
        l1(
            f"- Prime payable en une fois à la date de souscription ({date_souscr:%d/%m/%Y}).\n"
            f"- Tarif estimé sur les {n_annees} dernières périodes complètes de 365 jours de relevés pluviométriques à {ville} (source : Open-Meteo).\n"
            "- Devis valable 30 jours à compter de sa date d'édition."
        ),
        new_x="LMARGIN",
        new_y="NEXT",
    )

    # Encadrés de signature
    y = max(pdf.get_y() + 8, 232)
    pdf.set_draw_color(27, 31, 75)
    pdf.set_text_color(27, 31, 75)
    for x, nom, consigne in [
        (10, "Le souscripteur", 'Date, mention "Bon pour accord" et signature'),
        (110, "L'assureur", "Date, cachet et signature"),
    ]:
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


GUIDE = r"""
**À quoi sert ce produit ?** Si l'activité de votre commerce baisse lorsqu'il pleut, cette assurance vous garantit un **résultat journalier positif ou nul** pendant les **365 jours** suivant la souscription, en contrepartie d'une **prime annuelle** unique.

**Mode d'emploi :**
1. Saisissez le **nom du souscripteur**, le **nom du commerce**, sa **ville** (si plusieurs localités portent le même nom, sélectionnez la bonne dans la liste) et la **date de souscription**.
2. Renseignez le **CA max journalier** (recette réalisée par temps sec) et les **coûts fixes journaliers** (charges incompressibles par jour, avec $CA > C_f \ge 0$).
3. Définissez la **pluie pivot** $\overline{pl}$ (en mm/jour) à partir de laquelle votre activité s'arrête ($CA = 0$).
4. Cliquez sur **Calculer** pour obtenir votre tarif, télécharger le **devis PDF** et explorer ce qui se serait passé les années précédentes.

**Modélisation de la garantie :**
- Le chiffre d'affaires du jour est $CA_t = CA \times \max\left(0, \frac{\overline{pl} - pl_t}{\overline{pl}}\right)$.
- Dès que la pluie dépasse le **seuil critique** $pl^* = \overline{pl}\left(1 - \frac{C_f}{CA}\right)$, les recettes ne couvrent plus les coûts fixes $C_f$ et le résultat journalier $R_t = CA_t - C_f$ devient négatif.
- L'assureur indemnise alors exactement la perte $S_t = \max(0, -R_t)$, ramenant le résultat du jour à **0 €**.

**Précisions méthodologiques :**
- **Saisonnalité :** la prime est calculée sur les **15 dernières périodes complètes de 365 jours** démarrant à la même date anniversaire (jour/mois) que la souscription. Lorsqu'une période traverse un 29 février, la garantie reste fixée à 365 jours exacts conformément au contrat.
- **Absence de biais d'anticipation (*no look-ahead*) :** en analyse rétrospective, la prime $P_{\overline{pl}}^{a, i}$ d'une année passée $a$ est calculée uniquement à partir des périodes de 365 jours **intégralement achevées avant** la date de souscription de l'année $a$.
- **Actualisation :** sur un contrat annuel à prime unique payable à la souscription, le taux technique $i$ est retenu nul ($i = 0\,\%$), ce qui constitue une hypothèse prudente pour l'assureur.
- **Données météo :** issues de l'API Open-Meteo Archive, actualisées jusqu'à J-7.
- **Chargement de sécurité :** une marge technique fixe de **10 %** est appliquée par l'assureur à la prime pure afin de couvrir l'incertitude statistique et les années exceptionnellement pluvieuses.
"""


# INTERFACE DE SAISIE
with st.expander("Guide client et méthodologie actuarielle"):
    st.markdown(GUIDE)
    dossier = Path(__file__).resolve().parent
    # le fichier peut s'appeler avec ou sans accent (le nom sans accent évite les soucis de déploiement)
    noms_guide = ["Projet_meteo_actuariat___Guide_d_utilisation.pdf", "Projet_météo_actuariat___Guide_d_utilisation.pdf"]
    chemin_guide_pdf = next((dossier / n for n in noms_guide if (dossier / n).exists()), None)
    if chemin_guide_pdf is not None:
        st.download_button(
            "Télécharger le guide utilisateur complet",
            data=chemin_guide_pdf.read_bytes(),
            file_name=chemin_guide_pdf.name,
            mime="application/pdf",
        )

with st.container(border=True):
    st.subheader("Paramètres du client")
    c1, c2 = st.columns(2)
    client_nom = c1.text_input("Nom du client", "Les totally spies")
    commerce = c2.text_input("Nom du commerce", "Polytech Nice")
    ville = c1.text_input("Ville du commerce", "Nice")
    date_souscr = c2.date_input("Date de souscription", datetime.date.today(), format="DD/MM/YYYY")

    try:
        lieux = geocoder(ville.strip()) if ville.strip() else []
    except requests.RequestException:
        st.error("Service de géolocalisation momentanément indisponible : réessayez dans quelques instants.")
        st.stop()
    if not lieux:
        st.error(f"Ville '{ville}' introuvable.")
        st.stop()
    if len(lieux) == 1:
        lieu = lieux[0]
        c1.caption(f"Localité retenue : {lieu['label']}")
    else:
        lieu = c1.selectbox("Plusieurs villes correspondent : laquelle est la vôtre ?", lieux, format_func=lambda x: x["label"])

    c3, c4, c5 = st.columns(3)
    ca_max = c3.number_input("CA max journalier (€)", value=1000.0, min_value=1.0, step=50.0, help="Recette d'une journée sans pluie.")
    cf = c4.number_input("Coûts fixes journaliers (€)", value=300.0, min_value=0.0, step=20.0, help="Charges fixes par jour (loyer, salaires, énergie...).")
    pivot = c5.number_input("Pluie pivot (mm/jour)", value=10.0, min_value=0.1, step=1.0, help="Pluie journalière à partir de laquelle votre CA tombe à 0 €.")

    if st.button("Calculer", type="primary"):
        st.session_state["calcule"] = True

if not st.session_state.get("calcule"):
    st.stop()

if cf < 0 or ca_max <= cf:
    st.error("Les paramètres doivent vérifier CA > Cf >= 0.")
    st.stop()

try:
    with st.spinner(f"Récupération des données météo pour {lieu['label']} (archive Open-Meteo, jusqu'à J-7)..."):
        df = charger_pluie(lieu["latitude"], lieu["longitude"])
except (requests.RequestException, ValueError, KeyError):
    st.error("Les données météo sont momentanément indisponibles (service Open-Meteo). Réessayez dans quelques instants.")
    st.stop()

t = table_periodes(df, ca_max, cf, pivot, date_souscr)
if len(t) <= MIN_HISTORIQUE:
    st.error(f"Historique insuffisant : {len(t)} période(s) complète(s) de 365 jours (minimum {MIN_HISTORIQUE + 1}).")
    st.stop()

chargement = CHARGEMENT_ASSUREUR
k = 1 + chargement / 100
hist_prosp = t["S"].iloc[-FENETRE_HISTORIQUE:]
n_hist_prosp = len(hist_prosp)
prime_pure = hist_prosp.mean()
prime = prime_pure * k
seuil = pivot * (1 - cf / ca_max)

# Prime a priori de l'année a : calculée uniquement sur les périodes terminées strictement avant le début de la période a
primes_apriori = []
for a in t.index:
    debut_a = t.loc[a, "debut"]
    hist_a = t.loc[t["fin"] < debut_a, "S"].iloc[-FENETRE_HISTORIQUE:]
    primes_apriori.append(hist_a.mean() * k if len(hist_a) >= MIN_HISTORIQUE else np.nan)
t["P"] = primes_apriori

retro = t.dropna(subset=["P"]).copy()
retro["R_net"] = retro["R_ass"] - retro["P"]
retro["gain"] = retro["S"] - retro["P"]


def periode(a):
    """Libellé de la période de garantie de l'année de souscription a."""
    return f"du {retro.loc[a, 'debut']:%d/%m/%Y} au {retro.loc[a, 'fin']:%d/%m/%Y}"


st.markdown("")

tab1, tab2, tab3, tab4 = st.tabs([
    "Tarification et devis",
    "Analyse rétrospective par année",
    "Vue d'ensemble historique",
    "Choix de l'historique",
])

# ONGLET 1 : TARIF + DEVIS
with tab1:
    m1, m2, m3 = st.columns(3)
    m1.metric("Seuil critique de pluie", f"{seuil:.2f} mm/jour", help="Au-delà de cette pluie journalière, votre activité devient déficitaire et l'assurance vous indemnise.")
    m2.metric("Prime pure annuelle E[S]", eur(prime_pure, 2), help="Coût moyen des pertes dues à la pluie sur une année (hors marge de sécurité).")
    m3.metric("Prime annuelle à payer", eur(prime, 2), help="Montant total à régler à la souscription pour être couvert pendant 365 jours.")

    pire_nass, pire_ass = retro["R_nass"].min(), retro["R_net"].min()
    pic_sinistre_retro = retro["S"].max()
    argument = (
        f"**Sans assurance**, d'après l'historique météo de votre ville, la pluie vous ferait perdre en moyenne "
        f"**{eur(prime_pure)} par an** — avec des pics pouvant atteindre **{eur(pic_sinistre_retro)}** lors des années "
        f"les plus pluvieuses, ce qui fragilise votre trésorerie. **Avec l'assurance**, vous transformez cet aléa "
        f"en une prime annuelle fixe de **{eur(prime)}** : vos journées à perte sont compensées et vous êtes "
        f"protégé contre les mauvaises années."
    )
    if pire_ass > pire_nass:
        argument += (
            f"\n\nSur les années analysées en rétrospective, l'année où votre résultat annuel a été le plus bas aurait fini à "
            f"**{eur(pire_nass)}** sans assurance, contre **{eur(pire_ass)}** avec assurance (prime déduite)."
        )
    argument += "\n\nRetrouvez le détail année par année dans l'onglet « Analyse rétrospective par année »."
    st.success(argument)

    st.caption(
        f"Tarif estimé sur les {n_hist_prosp} dernières périodes complètes de 365 jours ({t['debut'].iloc[-n_hist_prosp]:%Y}–{t['fin'].max():%Y}) à {lieu['label']}."
    )

    fin_devis = date_souscr + datetime.timedelta(days=JOURS_PERIODE - 1)
    with st.container(border=True):
        st.subheader("Devis commercial")
        st.write(f"**Client :** {client_nom} — {commerce} ({lieu['label']})")
        st.write(f"**Période couverte :** du {date_souscr:%d/%m/%Y} au {fin_devis:%d/%m/%Y}")
        st.write(f"**Garantie :** résultat journalier positif ou nul (seuil critique de pluie : {seuil:.2f} mm/jour).")

        pdf_devis = generer_devis_pdf(
            client_nom, commerce, lieu["label"], date_souscr, ca_max, cf, pivot, chargement,
            round(prime_pure, 2), round(prime, 2), seuil, n_hist_prosp,
        )
        nom_fichier = re.sub(r"[^a-z0-9]+", "_", lieu["nom"].lower()).strip("_") or "ville"
        st.download_button(
            "Télécharger le devis (PDF)",
            pdf_devis,
            file_name=f"devis_{nom_fichier}_meteo.pdf",
            mime="application/pdf",
            type="primary",
        )

# ONGLET 2 : ANALYSE RÉTROSPECTIVE PAR ANNÉE
with tab2:
    st.write(
        r"Pour chaque année passée *a*, nous calculons le tarif $P_{\overline{pl}}^{a,i}$ tel qu'il aurait été proposé "
        r"**au moment de la souscription** (en utilisant uniquement les années déjà passées avant cette date), "
        r"puis nous le comparons aux pertes réellement subies sur les 365 jours suivants."
    )

    st.write("**Les 3 années où s'assurer aurait été le plus avantageux :**")
    top3 = retro.nlargest(3, "gain")[["R_nass", "P", "R_ass", "R_net", "gain"]].round(0)
    top3.columns = [
        "Résultat non assuré",
        "Prime payée",
        "Résultat assuré (avant prime)",
        "Résultat assuré (net de prime)",
        "Gain net de l'assurance",
    ]
    top3.index.name = "Année de souscription"
    st.dataframe(top3, use_container_width=True)

    a = st.selectbox(
        "Année de souscription étudiée (a)",
        list(retro.index[::-1]),
        format_func=lambda x: f"{x} — garantie {periode(x)}",
    )
    r = retro.loc[a]

    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Résultat non assuré", eur(r["R_nass"]), help="Bénéfice annuel réalisé sans protection météo.")
    r2.metric("Prime a priori P", eur(r["P"]), help="Tarif qui aurait été demandé en début de période.")
    r3.metric("Résultat assuré (avant prime)", eur(r["R_ass"]), help="Résultat après remboursement des journées déficitaires.")
    r4.metric("Résultat assuré (net de P)", eur(r["R_net"]), delta=eur(r["R_net"] - r["R_nass"]), help="Résultat final une fois la prime payée (la flèche indique l'écart par rapport au cas sans assurance).")

    df_bar = pd.DataFrame({
        "Catégorie": ["Non assuré", "Assuré (avant prime)", "Prime payée", "Assuré (net de prime)"],
        "Montant": [r["R_nass"], r["R_ass"], r["P"], r["R_net"]],
        "Couleur": ["#1b1f4b", "#0f8f82", "#c41e78", "#0f8f82" if r["gain"] > 0 else "#c41e78"],
    })
    bar_chart = (
        alt.Chart(df_bar)
        .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6, size=56)
        .encode(
            x=alt.X("Catégorie:N", sort=None, title="", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Montant:Q", title="Montant (€)"),
            color=alt.Color("Couleur:N", scale=None),
            tooltip=["Catégorie", alt.Tooltip("Montant:Q", format=",.0f")],
        )
        .properties(height=320)
    )
    st.altair_chart(bar_chart, use_container_width=True)

    if r["S"] > r["P"]:
        st.success(
            f"Sur la période {periode(a)}, s'assurer aurait été favorable : la prime payée ({eur(r['P'])}) "
            f"est inférieure aux pertes réellement remboursées ({eur(r['S'])}), soit un gain net de {eur(r['gain'])}."
        )
    else:
        st.info(
            f"Sur la période {periode(a)}, la météo a été clémente : vous auriez payé {eur(r['P'])} de prime "
            f"pour {eur(r['S'])} de pertes remboursées. Comme toute assurance, la cotisation des années calmes "
            "permet de financer l'indemnisation des années très pluvieuses."
        )

# ONGLET 3 : VUE D'ENSEMBLE HISTORIQUE
with tab3:
    st.subheader(f"Vue d'ensemble ({retro['debut'].min():%Y}–{retro['fin'].max():%Y})")
    st.write("Ce graphique compare votre résultat annuel **sans assurance** (bleu foncé) et **avec assurance, prime déduite** (framboise) sur l'ensemble des années passées.")
    courbes = retro[["R_nass", "R_net"]].rename(
        columns={"R_nass": "Non assuré", "R_net": "Assuré (net de la prime)"}
    )
    courbes.index = courbes.index.astype(str)
    courbes_long = courbes.reset_index().melt(id_vars="annee", var_name="Série", value_name="Résultat")

    palette = alt.Scale(domain=["Non assuré", "Assuré (net de la prime)"], range=["#1b1f4b", "#c41e78"])

    graphe = (
        alt.Chart(courbes_long)
        .mark_line(point=True, strokeWidth=2.5)
        .encode(
            x=alt.X("annee:O", title="Année de souscription", axis=alt.Axis(labelAngle=-45)),
            y=alt.Y("Résultat:Q", title="Résultat annuel (€)", scale=alt.Scale(zero=False)),
            color=alt.Color("Série:N", title="", scale=palette, legend=alt.Legend(orient="top")),
            tooltip=[alt.Tooltip("annee", title="Année"), "Série", alt.Tooltip("Résultat:Q", format=",.0f")],
        )
        .properties(height=400)
    )
    st.altair_chart(graphe, use_container_width=True)
    st.caption(
        f"Chaque point représente les 365 jours de garantie qui auraient démarré un {date_souscr:%d/%m} de l'année indiquée."
    )

# ONGLET 4 : CHOIX DE L'HISTORIQUE
with tab4:
    st.write(
        f"**Combien d'années d'historique météo utilise-t-on pour fixer le prix ?** "
        f"Le logiciel s'appuie systématiquement sur les **{FENETRE_HISTORIQUE} dernières années complètes** "
        f"(ou tout l'historique disponible s'il est plus court). Cette règle unique est appliquée à tous les clients "
        "afin de garantir des tarifs justes, stables et cohérents."
    )

    st.info(
        r"""**En clair : pourquoi 15 ans et pas 5 ans ou 30 ans ?**

- **Sur 5 ans (trop court)** : il suffit de deux étés très pluvieux ou très secs pour faire bondir ou chuter le tarif d'une année sur l'autre.
- **Sur 30 ans et plus (plus ancien)** : on mélange le climat actuel avec des relevés bien plus anciens ; si le climat évolue, cela peut sous-estimer le risque d'aujourd'hui.
- **Sur 15 ans (un compromis)** : le tarif reste assez stable d'une année sur l'autre tout en restant proche de la météo récente.

*Formulation actuarielle (arbitrage Biais – Variance) :*
$$\text{MSE}(\hat{P}) = \text{Biais}^2 + \text{Var}(\hat{P})$$
"""
    )

    st.markdown("**1. Stabilité du tarif selon le nombre d'années d'historique**")
    conv = convergence(t)
    base = alt.Chart(conv)
    band = base.mark_area(opacity=0.18, color="#c41e78").encode(
        x=alt.X("n:Q", title="Nombre d'années d'historique"),
        y=alt.Y("bas:Q", title="Prime pure (€)", scale=alt.Scale(zero=False)),
        y2="haut:Q",
    )
    ligne = base.mark_line(strokeWidth=2.5, color="#c41e78").encode(
        x="n:Q",
        y="Prime pure:Q",
        tooltip=["n", alt.Tooltip("Prime pure:Q", format=",.0f")],
    )
    st.altair_chart((band + ligne).properties(height=300), use_container_width=True)
    st.caption("Plus la zone grisée autour de la courbe se resserre, plus l'estimation de la prime moyenne est précise.")

    se_15 = hist_prosp.std(ddof=1) / np.sqrt(n_hist_prosp) if n_hist_prosp > 1 else 0.0
    cv_15 = (hist_prosp.std(ddof=1) / prime_pure) if prime_pure > 0 else np.nan
    s1, s2, s3 = st.columns(3)
    s1.metric("Fenêtre utilisée", f"{n_hist_prosp} ans", help="Nombre de périodes complètes de 365 jours retenues pour le calcul.")
    s2.metric("Marge d'incertitude (± σ / √n)", eur(se_15, 2), help="Précision statistique de la prime moyenne estimée sur ces 15 ans.")
    s3.metric("Variabilité des pertes (CV)", f"{cv_15:.2f}" if pd.notna(cv_15) else "N/A", help="Mesure à quel point les pertes varient d'une année à l'autre (plus c'est bas, plus le risque est régulier).")

    st.markdown("**2. Évolution récente du climat dans votre ville**")
    z_mk, moy_anc, moy_rec, ecart_rel = diagnostic_stationnarite(t["S"], FENETRE_HISTORIQUE)
    k1, k2, k3 = st.columns(3)
    k1.metric("Indice de tendance (Mann–Kendall)", f"{z_mk:+.2f}", help="Indique si les pertes augmentent ou baissent durablement dans le temps (au-delà de ±1,96, la tendance est statistiquement marquée).")
    k2.metric("Pertes moyennes (période ancienne)", eur(moy_anc) if pd.notna(moy_anc) else "N/A", help="Moyenne annuelle des pertes avant les 15 dernières années.")
    k3.metric(
        f"Pertes moyennes ({n_hist_prosp} dernières années)",
        eur(moy_rec),
        delta=f"{ecart_rel:+.1%}" if pd.notna(ecart_rel) else None,
        help="Moyenne annuelle des pertes sur la fenêtre récente retenue pour le tarif.",
    )

    if abs(z_mk) >= 1.96:
        st.warning(
            f"Une évolution climatique marquée est détectée dans cette ville (indice = {z_mk:+.2f}) : "
            f"se baser sur les {FENETRE_HISTORIQUE} dernières années évite de calculer un tarif faussé par un climat ancien."
        )
    else:
        st.success(
            f"Pas de dérive brutale détectée sur l'ensemble de l'archive (indice = {z_mk:+.2f}) : "
            f"retenir les {FENETRE_HISTORIQUE} dernières années offre un tarif fiable tout en restant adapté aux conditions météo actuelles."
        )

    st.markdown("**3. Vérification sur le passé : quelle durée d'historique donne les meilleurs tarifs ?**")
    st.write("Nous avons simulé chaque année passée pour comparer la précision et la stabilité des tarifs selon la durée d'historique utilisée :")
    bt, annees_test = backtest_fenetres(t, [5, 10, 15, 20], FENETRE_HISTORIQUE)
    if bt is None:
        st.info("Pas assez de périodes pour exécuter la comparaison sur le passé.")
    else:
        st.dataframe(
            bt.style.format({
                "RMSE (€)": lambda x: f"{x:,.0f}".replace(",", " ") if pd.notna(x) else "—",
                "Biais relatif": "{:+.1%}",
                "Volatilité prime": "{:.1%}",
                "Écart-type prime (€)": lambda x: f"{x:,.0f}".replace(",", " ") if pd.notna(x) else "—",
            }),
            use_container_width=True,
        )
        st.caption(
            f"Comparaison réalisée sur les mêmes années ({annees_test[0]}–{annees_test[-1]}). "
            "Biais relatif négatif = prime estimée en moyenne trop basse par rapport aux pertes réelles ; positif = trop haute. "
            "Volatilité = variation d'une année sur l'autre de la prime estimée."
        )
        meilleur_rmse = bt["RMSE (€)"].idxmin()
        plus_stable = bt["Écart-type prime (€)"].idxmin()
        lignes_retenue = [nom for nom in bt.index if "retenue" in nom]
        resume = f"**Pour cette ville :** l'erreur la plus faible est obtenue avec **{meilleur_rmse}** et la prime la plus stable avec **{plus_stable}**."
        if lignes_retenue:
            biais_ret = bt.loc[lignes_retenue[0], "Biais relatif"]
            resume += f" La fenêtre retenue ({FENETRE_HISTORIQUE} ans) a un biais de {biais_ret:+.1%}"
            if biais_ret < 0 and abs(biais_ret) <= CHARGEMENT_ASSUREUR / 100:
                resume += f", compensé par le chargement de sécurité de {CHARGEMENT_ASSUREUR} %."
            elif biais_ret < 0:
                resume += f", supérieur au chargement de sécurité de {CHARGEMENT_ASSUREUR} % : la prime serait en moyenne trop basse."
            else:
                resume += "."
        st.write(resume)
        st.write(
            f"Aucune durée n'est la meilleure sur tous les critères : {FENETRE_HISTORIQUE} ans est un compromis "
            "entre justesse (biais, erreur) et stabilité du tarif."
        )
