# Assurance Météo

Application web Streamlit de tarification d'assurance paramétrique contre la pluie, d'édition de devis en PDF et d'analyse rétrospective sur données météorologiques historiques (Open-Meteo).

**Application en ligne :** [https://assurance-meteo.streamlit.app/](https://assurance-meteo.streamlit.app/)

## Fonctionnalités

- **Tarification paramétrique :** calcul du seuil critique de pluie, de la prime pure et du tarif annuel TTC.
- **Édition de devis :** génération et téléchargement d'un récapitulatif de cotation au format PDF.
- **Analyse rétrospective :** exploration année par année et vue d'ensemble historique sur les données météorologiques via l'API Open-Meteo.

## Présentation des fichiers du dépôt

- **`projet_meteo.py`** : script principal de l'application Streamlit, regroupant l'interface utilisateur, le moteur de tarification paramétrique, l'analyse rétrospective sur les données météo historiques et la génération du devis PDF.
- **`requirements.txt`** : liste des librairies Python nécessaires au fonctionnement du code, utilisée pour l'installation locale et le déploiement de l'application.
- **`Projet_météo_actuariat___Guide_d_utilisation`** : guide d'utilisation détaillant la prise en main de l'application et le parcours utilisateur.
- **`PROJET-ACTUARIAT- LOGICIEL D ASSURANCE DE RISQUE METEOROLOGIQUE`** : document de cadrage et sujet du projet d'actuariat précisant les objectifs et les attendus.

## Installation et exécution en local

1. Cloner le dépôt :
   ```bash
   git clone [https://github.com/elsacatteau/Assurance_meteo.git](https://github.com/elsacatteau/Assurance_meteo.git)
   cd Assurance_meteo
