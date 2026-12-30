<div align="center">

# FIFA World Cup 2022 — Business Intelligence & Data Warehouse

From raw football data to decisions: seven CSV files cleaned with Power Query, a **galaxy-schema data model**, **63 DAX measures** and an interactive **Power BI** report for coaches, analysts and federations.

<img src="https://img.shields.io/badge/ESPRIT-Academic_project-14B8A6?style=flat-square" alt="ESPRIT · Academic project"> <img src="https://img.shields.io/badge/Power_BI-0B2233?style=flat-square&logo=powerbi&logoColor=5EEAD4" alt="Power BI"> <img src="https://img.shields.io/badge/DAX-0B2233?style=flat-square" alt="DAX"> <img src="https://img.shields.io/badge/Power_Query-0B2233?style=flat-square" alt="Power Query"> <img src="https://img.shields.io/badge/Data_Warehouse-0B2233?style=flat-square" alt="Data Warehouse"> <img src="https://img.shields.io/badge/Python-0B2233?style=flat-square&logo=python&logoColor=5EEAD4" alt="Python"> <img src="https://img.shields.io/badge/pandas-0B2233?style=flat-square&logo=pandas&logoColor=5EEAD4" alt="pandas"> <img src="https://img.shields.io/badge/scikit--learn-0B2233?style=flat-square&logo=scikitlearn&logoColor=5EEAD4" alt="scikit-learn"> <img src="https://img.shields.io/badge/Vercel-0B2233?style=flat-square&logo=vercel&logoColor=5EEAD4" alt="Vercel">

<a href="https://v0-football-data-website-six.vercel.app/"><img src="https://img.shields.io/badge/Open_the_web_app-14B8A6?style=for-the-badge&logo=vercel&logoColor=white" alt="Open the web app"></a>

[Demo](#-demo) · [Questions](#questions-it-answers) · [Data model](#data-model) · [Report pages](#report-pages) · [Prediction](#prediction-models) · [Run it](#run-it) · [Layout](#repository-layout)

</div>

<p align="center"><img src="https://capsule-render.vercel.app/api?type=rect&color=0:06131F,50:14B8A6,100:34D399&height=3&section=header" width="100%" alt=""></p>

## 🎬 Demo

<a href="https://v0-football-data-website-six.vercel.app/"><img src="docs/images/web-app.jpg" width="100%" alt="FIFA Data Hub web app"></a>

The web app is the project's landing page. To explore the full report, open `powerbi/world_cup_dashboard.pbix` in Power BI Desktop.

| International matches per year | World Cup wins by nation |
|---|---|
| <img src="docs/images/matches-per-year.png" alt="International matches per year"> | <img src="docs/images/world-cup-wins.png" alt="World Cup wins by nation"> |
| **Average goals per match over time** | **Oldest and youngest squads, 2022** |
| <img src="docs/images/goals-per-match.png" alt="Average goals per match over time"> | <img src="docs/images/squad-age.png" alt="Oldest and youngest squads in 2022"> |

The source data lists Germany under two names, "Germany FR" (3 titles) and "Germany" (1).

## Questions it answers

- What do successful World Cup teams have in common?
- How much does playing at home help?
- How do age, experience (caps) and league relate to a squad's profile?
- How have goals and the number of matches changed since 1930?

## Data

| File | Rows | Content |
|---|---|---|
| `international_matches.csv` | 17,769 | International matches since 1872 |
| `world_cup_matches.csv` | 900 | World Cup matches, 1930 – 2018 |
| `world_cups.csv` | 22 | One row per tournament |
| `2022_world_cup_squads.csv` | 831 | Players of the 32 squads |
| `2022_world_cup_matches.csv` | 64 | 2022 fixtures |
| `2022_world_cup_groups.csv` | 32 | Groups and FIFA ranking |
| `data_dictionary.csv` | 48 | Description of every field |

## Data model

Two fact tables, one for each level of analysis, sharing dimensions:

```mermaid
flowchart LR
    I[Dim International Matches] --> FF[(Fact Football)]
    H[Dim World Cup History] --> FF
    P[Dim Player 2022] --> FP[(Fact Performance)]
    G[Dim 2022 Groups] --> FP
    G --> M[Dim 2022 Matches]
    H --> M
```

- **Fact Football** — team and match level: goals, wins, home advantage, goal difference
- **Fact Performance** — player level: age, caps, goals, squad experience

## Report pages

| Page | What it shows |
|---|---|
| International history | Matches, goals, high- and low-scoring games, home advantage |
| Group stage history | Goals and performance by tournament and host |
| History | World map, most successful country, goals per match |
| Qatar 2022 | Teams by continent, age and experience |
| Nations | Win / draw / loss rates, average age, best player by position |
| Players | Goals, caps, clubs and leagues |
| Goal prediction | Actual and predicted World Cup goals per player |

## Prediction models

| Script | Task | Evaluation |
|---|---|---|
| `models/train_player_goals.py` | Random Forest: a player's World Cup goals from age, caps, goals, position, league and club | Trained on all 831 players with no test set, so the report's predictions are **in-sample** |
| `models/train_shootout_winner.py` | Random Forest: winner of a penalty shoot-out from the two teams and the venue | **0.54 accuracy**, on only 35 test matches |

Both are first experiments. Only 201 matches in the dataset have a recorded shoot-out, which is too few for a reliable model.

## Run it

```bash
pip install -r requirements.txt
jupyter notebook notebooks/world_cup_analysis.ipynb
python models/train_player_goals.py
python models/train_shootout_winner.py
```

To refresh the Power BI report, point its data sources to your local `data/` folder (*Transform data → Data source settings*).

## Repository layout

```text
data/        source CSV files and data dictionary
notebooks/   exploratory analysis
models/      Random Forest training scripts
powerbi/     Power BI report
docs/        images
```

<p align="center"><img src="https://capsule-render.vercel.app/api?type=rect&color=0:06131F,50:14B8A6,100:34D399&height=3&section=header" width="100%" alt=""></p>

<div align="center">

**Mohamed Yassine Abidi** — Data Science & AI Engineering student at ESPRIT

<a href="https://github.com/Yacineeeen"><img src="https://img.shields.io/badge/More_projects-0B2233?style=for-the-badge&logo=github&logoColor=5EEAD4" alt="More projects"></a>
<a href="https://www.linkedin.com/in/mohamed-yassine-abidi/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>

</div>
