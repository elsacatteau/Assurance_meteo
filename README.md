# Assurance Météo

Application web Streamlit de tarification d'assurance paramétrique contre la pluie, d'édition de devis en PDF et d'analyse rétrospective sur données météorologiques historiques (Open-Meteo).

**Application en ligne :** [https://assurance-meteo.streamlit.app/](https://assurance-meteo.streamlit.app/)

## Fonctionnalités

- **Tarification paramétrique :** calcul du seuil critique de pluie, de la prime pure et du tarif annuel TTC[cite: 1].
- **Édition de devis :** génération et téléchargement d'un récapitulatif de cotation au format PDF[cite: 1].
- **Analyse rétrospective :** exploration année par année et vue d'ensemble historique sur les données météorologiques via l'API Open-Meteo[cite: 1].

## Présentation des fichiers du dépôt

- **`projet_meteo.py`** : script principal de l'application Streamlit, regroupant l'interface utilisateur, le moteur de tarification paramétrique, l'analyse rétrospective sur les données météo historiques et la génération du devis PDF[cite: 1].
- **`requirements.txt`** : liste des librairies Python nécessaires au fonctionnement du code, utilisée pour l'installation locale et le déploiement de l'application[cite: 1].
- **`Projet_météo_actuariat___Guide_d_utilisation.pdf`** *(à vérifier selon l'extension exacte)* : guide d'utilisation détaillant la prise en main de l'application et le parcours utilisateur[cite: 1].
- **`PROJET-ACTUARIAT- LOGICIEL D ASSURANCE ...`** *(nom exact à compléter)* : document de cadrage et sujet du projet d'actuariat précisant les objectifs et les attendus[cite: 1].

## Installation et exécution en local

1. Cloner le dépôt :
   ```bash
   git clone [https://github.com/elsacatteau/Assurance_meteo.git](https://github.com/elsacatteau/Assurance_meteo.git)
   cd Assurance_meteo
