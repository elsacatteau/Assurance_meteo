# Assurance Météo

Application web Streamlit de tarification d'une assurance paramétrique contre la pluie, d'édition de devis en PDF et d'analyse rétrospective sur données météorologiques historiques (Open-Meteo).

Projet d'actuariat – IMAFA 2026-2027.

**Application en ligne :** [https://assurance-meteo.streamlit.app/](https://assurance-meteo.streamlit.app/)

> Si l'application est en veille, cliquez sur le bouton proposé à l'écran pour la réveiller et patientez quelques secondes.


## À quoi sert l'application ?

Elle s'adresse aux commerçants dont l'activité baisse quand il pleut (terrasse, restauration, commerce de plein air, tourisme…). Elle calcule le prix d'une assurance annuelle qui garantit un résultat journalier positif ou nul pendant les 365 jours suivant la souscription.

## Fonctionnalités

- **Tarification :** calcul du seuil critique de pluie, de la prime pure et de la prime annuelle (prime pure + chargement de sécurité de 10 %).
- **Édition de devis :** génération et téléchargement d'un devis commercial au format PDF, prêt à être imprimé et signé.
- **Analyse rétrospective :** exploration année par année de ce que l'assurance aurait apporté, puis vue d'ensemble historique.
- **Choix de l'historique :** justification de la fenêtre de 15 ans (stabilité de la prime, test de tendance de Mann-Kendall, comparaison de fenêtres par backtest).
- **Données en temps réel :** les relevés de précipitations sont récupérés via l'API Open-Meteo (archives jusqu'à J-7), pour la ville choisie.

## Principe de la garantie

- Chiffre d'affaires du jour : `CA_t = f_t × CA`, avec `f_t = max(0, (pl − pl_t) / pl)`, où `pl` est la pluie pivot et `pl_t` la pluie du jour.
- Résultat du jour : `R_t = CA_t − Cf`, où `Cf` désigne les coûts fixes journaliers.
- Seuil critique : `pl* = pl × (1 − Cf / CA)`. Au-delà, le résultat du jour devient négatif.
- Indemnité journalière : `S_t = max(0, −R_t)`. L'assureur verse exactement la perte constatée.
- Prime pure : moyenne des indemnités annuelles observées sur les 15 dernières périodes complètes de 365 jours, démarrant à la date anniversaire (jour/mois) de la souscription.
- Prime annuelle : prime pure × (1 + 10 %), payable en une fois à la souscription (taux d'actualisation nul).
- Analyse rétrospective sans biais d'anticipation : la prime d'une année passée n'utilise que des périodes entièrement terminées avant sa date de souscription.

**Exemple :** avec CA = 1000 €, Cf = 300 € et une pluie pivot de 10 mm, le seuil critique vaut 7 mm/jour.

## Utilisation

1. Renseigner le nom du client, le nom du commerce, la ville (choisir la bonne localité en cas d'homonymes) et la date de souscription.
2. Saisir le CA max journalier, les coûts fixes journaliers (avec CA > Cf ≥ 0) et la pluie pivot en mm/jour.
3. Cliquer sur **Calculer**.
4. Explorer les quatre onglets :
   - **Tarification et devis** : seuil, prime pure, prime annuelle, téléchargement du devis PDF.
   - **Analyse rétrospective par année** : résultat sans assurance, prime a priori, résultat assuré avant et après prime, verdict.
   - **Vue d'ensemble historique** : comparaison année par année entre résultat non assuré et résultat assuré net de prime.
   - **Choix de l'historique** : justification technique de la fenêtre de 15 ans.

## Contenu du dépôt

- `projet_meteo.py` : script principal de l'application Streamlit (interface, moteur de tarification, analyse rétrospective, génération du devis PDF).
- `requirements.txt` : bibliothèques Python nécessaires, pour l'installation locale et le déploiement.
- `Projet_meteo_actuariat___Guide_d_utilisation-1.pdf` : guide d'utilisation détaillant la prise en main et le parcours utilisateur.
- `PROJET-ACTUARIAT-LOGICIEL-D-ASSURANCE-DE-RISQUE-METEOROLOGIQUE.pdf` : sujet du projet précisant les objectifs et les attendus.

## Installation et exécution en local

Prérequis : Python 3 et une connexion Internet (nécessaire pour récupérer les relevés météo).

1. Cloner le dépôt :

   ```bash
   git clone https://github.com/elsacatteau/Assurance_meteo.git
   cd Assurance_meteo
   ```

2. Installer les dépendances :

   ```bash
   pip install -r requirements.txt
   ```

   À défaut, installer directement les bibliothèques :

   ```bash
   pip install streamlit pandas numpy requests altair fpdf2
   ```

3. Lancer l'application :

   ```bash
   streamlit run projet_meteo.py
   ```

L'application s'ouvre automatiquement dans le navigateur.

## Limites

- Le tarif est une estimation fondée sur l'historique météo de la ville : il ne garantit pas le résultat d'une année future.
- Les données Open-Meteo sont consolidées avec un délai de 7 jours.
- Le résultat dépend fortement des paramètres saisis (CA, coûts fixes, pluie pivot).

## Auteurs

Projet réalisé par Elsa CATTEAU, Mohammed-Amine KAMAL, Katell NIO, Charlotte PROUZET et Safia ZAARI-JABRI dans le cadre du projet d'actuariat IMAFA 2026-2027.
