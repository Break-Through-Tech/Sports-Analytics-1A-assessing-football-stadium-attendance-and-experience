# Sport Analytics: Assessing Football Stadium Attendance and Experience

**Break Through Tech AI Studio, Fall 2026** | Challenge Advisor: Christina Coleman | AI Studio Coach: Bhavya Gopal
 
Predicting which college football home games will fill the stadium, and which factors drive turnout, using game, venue, team-strength and weather data.

---

### 👥 **Team Members**
 
| Name | GitHub Handle | Contribution |
|------|---------------|--------------|
| Hung Le | @Hungoliann | Sample data pull, data cleaning, baseline sensitivity testing |
| Angel Chen | @AngelChen914 | Exploratory data analysis (EDA), logistic regression baseline model |
| Bhaumi Nadella | @Bhaumii | Team coordination, full dataset pull and merge, Random Forest and XGBoost models with hyperparameter tuning, previous-season attendance features |
| Jameilynn Sibri | @jamei-iiii | Train/test split, project overview documentation |
| Samil Rodriguez | @SalmonSalado | Feature engineering, model evaluation |
 
---

## 🎯 **Project Highlights**

- Developed a binary classification model using logistic regression to predict whether a college football home game will fill at least 90% of its stadium.
- Achieved an F1 score of 0.819 and ROC-AUC of 0.908 on 858 held-out 2025 games, above our 0.80 goal, demonstrating that stadium turnout can be forecast before kickoff for college athletic departments.
- Generated actionable insights to inform business decisions for stadium operators and college athletics teams.
- Discovered that a school's previous-season attendance is the strongest driver of turnout, while weather and team strength matter far less. Reported results separately for Power 4 schools (F1 0.866) and other FBS schools (F1 0.655).

---

## 👩🏽‍💻 **Setup and Installation**
**Repository structure**

```
├── data/                  # raw, cleaned and modeling CSV files
├── notebooks/             # cleaning, EDA, features, split, models, final model
├── script/                # data pull scripts (College Football Data, Open-Meteo)
├── images/                # EDA figures used in this README
├── model-evaluation.ipynb # label sensitivity, calibration, explainability
├── README.md
└── requirements.txt       # Python dependencies
```

**Code highlights**

```
| File | What it does |
|---|---|
| `script/pull_full_data.py` | Pulls games, venues and weather and builds the labeled dataset |
| `notebooks/data-cleaning.ipynb` | Handles missing values and data quality issues, saves `full_dataset_clean.csv` |
| `notebooks/eda.ipynb` | Descriptive statistics and visualizations |
| `notebooks/feature-engineering.ipynb` | Builds pregame features and saves `features.csv` |
| `notebooks/train-test-split.ipynb` | Splits by season (train 2024, test 2025) |
| `notebooks/log-reg-model.ipynb` | Logistic regression baseline |
| `notebooks/random-forest-xgboost.ipynb` | Random Forest and XGBoost with grid search |
| `model-evaluation.ipynb` | Label sensitivity, calibration and explainability checks |
| `notebooks/final-model-and-output.ipynb` | Final model, results by group and the `score_game()` scorecard |
```

* **Clone the repository**
 
  ```
  git clone https://github.com/Break-Through-Tech/Sports-Analytics-1A-assessing-football-stadium-attendance-and-experience.git
  cd Sports-Analytics-1A-assessing-football-stadium-attendance-and-experience
  ```
 
* **Set up the environment**
 
  ```
  python3 -m venv .venv
  source .venv/bin/activate        # Windows: .venv\Scripts\activate
  ```
 
* **Install dependencies**
 
  ```
  python3 -m pip install -r requirements.txt
  ```
 
  macOS only: XGBoost also needs OpenMP. Run `brew install libomp` once.
 
* **Access the dataset(s)**
 
  All CSV files are already in `data/`, so no download is needed. To re-pull the raw data, run `script/pull_full_data.py` with your own free College Football Data API key set as an environment variable.
 
* **Run the notebook**
 
  Open `notebooks/final-model-and-output.ipynb` in VS Code or Jupyter, select the `.venv` kernel, and run all cells. It builds the previous-season attendance features, trains and evaluates the final model, reports results by conference group, and includes the `score_game()` scorecard.
  
---

## 🏗️ **Project Overview**
This project connects to the Break Through Tech AI program because it provides an opportunity to apply and showcase the machine learning and analytical skills that were developed during the Summer Machine Learning Foundations course. 
Guided by our challenge advisor, Christina Coleman, as part of an independent sports fan engagement initiative, our objective is to build a binary classification ML model that can predict whether a football game is likely to have a high or low attendance. 
The real-world significance of the project is that predicting stadium attendance of football games can help collegiate athletic departments optimize game-day logistics like staffing and concessions to improve the overall fan experience.


## 📊 **Key Findings From EDA**

**Datasets:** game data, venues and team Elo ratings from the [College Football Data API](https://collegefootballdata.com), and game-day weather from [Open-Meteo](https://open-meteo.com), joined into one table (`data/full_dataset.csv`). It has 2,021 FBS home games from 2024 to 2026, one row per game, with game details, venue capacity, weather, Elo ratings and attendance. 1,673 games have a usable `high_attendance` label, and 44% of those are high-attendance.
 
**Preprocessing and assumptions** (see `notebooks/data-cleaning.ipynb` and `notebooks/feature-engineering.ipynb`):
 
- The label is defined only for non-neutral-site games with known attendance and capacity, so 348 games have no label and are excluded from modeling.
- 14.2% of games have no recorded attendance in the source data. 308 games report attendance above listed capacity, most likely because the capacity field reflects the stadium's current size. We kept them, since all labeled over-capacity games are already high-attendance.
- Missing Elo for FCS opponents is filled with the team's own average, or the overall median if it has no rated games, with a missing flag added so the model can use it.
- Features use only information known before kickoff. Streak and win-percentage features use earlier games only.

**EDA insights:**
 
- Stadium capacity is the strongest raw predictor of attendance (correlation 0.92), but some large stadiums still draw well below their size.
- Team strength matters. Home pregame Elo correlates at 0.72 and away pregame Elo at 0.37.
- Conference splits attendance sharply. The SEC (about 79k) and Big Ten (about 65k) lead; the Mid-American and Conference USA trail at about 14k.
- Weather has almost no effect. Temperature, precipitation and wind all correlate near zero.

**Attendance vs. stadium capacity.** Attendance rises with capacity, but the points below the main trend are large stadiums that were far from full.
 
![Attendance vs. stadium capacity](images/attendance-vs-capacity.png)
 
**Average attendance by conference.** The SEC and Big Ten average far more than the other conferences, so the home team's conference carries a lot of signal.
 
![Average attendance by conference](images/attendance-by-conference.png)
 
**Attendance vs. temperature.** There is no clear pattern, so weather adds little.
 
![Attendance vs. temperature](images/attendance-vs-temperature.png)

---

## 🧠 **Model Development**

* **Models used:** logistic regression (baseline and final model), Random Forest and XGBoost for comparison. Logistic regression is the final model because it is easy to explain game by game, and the tree models offered no gain once the new data was added. Random Forest and XGBoost can capture complex interactions between columns, so they are a fair test of whether a more complex model helps.
* **Feature selection:** features cover venue, team strength (Elo), win streaks, rivalry, kickoff time, travel distance and weather. We then added each home school's previous-season attendance (average fill rate, share of games at 90% or more, average attendance, number of games). Games in 2024 use 2023 history and games in 2025 use 2024 history, so there is no leakage.
* **Hyperparameter tuning:** grid search with 5-fold cross-validation on the training data only. Tuning did not improve test results (tuned F1: logistic regression 0.819, Random Forest 0.811, XGBoost 0.816), so the final model uses the simplest option.
* **Training setup:** time-based split, train on 2024 games (815) and test on 2025 games (858). A random split would mix 2025 games into training and overstate performance. The evaluation metrics are F1 and ROC-AUC. Baseline performance: logistic regression F1 0.789, ROC-AUC 0.893.
* **Extra sources tested:** last season's team record and local market size (city population) were added and compared in section 9 of the final notebook. Neither changed F1 beyond noise (0.80 to 0.82), so the final model uses school attendance history only.
 
---

## 📈 **Results & Key Findings**

* **Performance metrics:** F1 and ROC-AUC on the 2025 test set.
 
   | Model (2024 train, 2025 test) | F1 | ROC-AUC |
   |---|---|---|
   | Logistic regression, baseline | 0.789 | 0.893 |
   | Random Forest, default | 0.755 | 0.886 |
   | XGBoost, default | 0.757 | 0.882 |
   | **Logistic regression + previous-season attendance (final)** | **0.819** | **0.908** |
   | Random Forest + previous-season attendance | 0.821 | 0.918 |
   | XGBoost + previous-season attendance | 0.815 | 0.917 |
 
* **How the model performed:** adding previous-season attendance improved every model, and all three now clear the 0.80 goal within 0.006 of each other. The logistic regression gain is +0.030 F1, which is small next to the noise in 858 games. Permutation importance (drop in ROC-AUC) ranks last season's average fill rate (0.081) and share of 90%+ games (0.064) far above everything else; weather and team strength are small.
* **Insights from fairness evaluation:** results by group show a gap.
 
   | Home team group | F1 before | F1 after | High-attendance games caught (recall) |
   |---|---|---|---|
   | Power 4 | 0.838 | 0.866 | n/a |
   | Other FBS | 0.544 | 0.655 | 42.5% to 71.2% |
    
  Other FBS schools gained the most, but a gap with Power 4 schools remains, and one overall score would hide it. 
* **Visualizations:** feature importance, results by group and the `score_game()` scorecard are in `notebooks/final-model-and-output.ipynb`. The scorecard gives the chance of high attendance for a chosen game and its main drivers.

**Discussion and reflection**
 
* **What worked:** adding each school's previous-season attendance was the single biggest improvement, and it lifted every model past our goal. Splitting by season gave an honest estimate: a random split inside 2024 scored F1 0.845, while the same model scored 0.785 on 2025.
* **What did not:** hyperparameter tuning did not beat the default settings, the more complex models did not beat logistic regression, and adding last season's team record and market size did not help.
* **Why:** a school's own attendance history already explains most of the pattern. A one-line lookup of last season's high-attendance rate scores F1 0.811, so our models edge it by about 0.01 while adding explanations. The gain also differs by group, with the most room for improvement at non-Power 4 schools.

---

## 🚀 **Next Steps**

* **Limitations:** we have only two labeled seasons and one train/test split. 29 of 858 test games have no previous-season record, such as teams new to FBS. The model explains differences between schools better than game-to-game swings within a school.
* **With more time or resources:** add more seasons first to strengthen the history features, test other high-attendance cutoffs, and validate the scorecard on additional games.
* **Additional data and techniques:** ticket prices, parking availability, traffic and entertainment, plus betting lines, rankings and team talent ratings. Team performance, weather, rivalries and kickoff times are already included.

---

## 📝 **License**

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).

---

## 📄 **References**

- [CollegeFootballData API](https://collegefootballdata.com) for games, venues and team Elo ratings
- [Open-Meteo Historical Weather API](https://open-meteo.com) for game-day weather

---

## 🙏 **Acknowledgements** 

Thank you to our Challenge Advisor, Christina Coleman, our AI Studio Coach, Bhavya Gopal, and the Break Through Tech AI Program for their guidance and support.
