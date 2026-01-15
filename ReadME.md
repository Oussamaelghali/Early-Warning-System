# Support Need Score – Dashboard de priorisation des élèves


L’objectif est de **prioriser les élèves à accompagner** en croisant :
- leur **performance scolaire actuelle**
- la **complexité estimée de l’accompagnement**

## Contenu du projet
- `app.py` : application Streamlit permettant de visualiser et d’explorer les données
- `Solution_Notebook.ipynb` : notebook d’analyse expliquant la construction du score
- `dataset/exercice_data.csv` : données utilisées (résultats scolaires + questionnaire)

## Approche méthodologique
Un **score de besoin d’accompagnement** est calculé pour chaque élève à partir de variables éducatives, sociales et comportementales.

### Construction du score
- Sélection de critères reconnus pour influencer la réussite scolaire (absentéisme, temps d’étude, environnement familial, comportements à risque, etc.)
- Normalisation des variables sur une échelle commune \[0,1\]
- Pondération des critères selon leur impact supposé sur la difficulté d’accompagnement
- Agrégation en un score final compris entre 0 et 100

Le score élevé (ImporvabilityScore selon l'énoncé) indique un **besoin plus important d’accompagnement**.

## Visualisation
Le dashboard principal affiche un nuage de points :
- **Axe X** : note finale de l’élève
- **Axe Y** : score de besoin d’accompagnement (normalisé) noté "ImporvabilityScore" dans l'enoncé 

Les élèves situés en **haut à droite** correspondent aux profils prioritaires.

## Lancer l’application
```bash
pip install -r requirements.txt
streamlit run app.py
