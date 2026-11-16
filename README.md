# Sport Analytics: Assessing Football Stadium Attendance and Experience

**Break Through Tech AI Studio, Fall 2026** | Challenge Advisor: Christina Coleman | AI Studio Coach: Bhavya Gopal
 
Predicting which college football home games will fill the stadium, and which factors drive turnout, using game, venue, team-strength and weather data.

---

### 👥 **Team Members**
 
| Name | GitHub Handle | Contribution |
|------|---------------|--------------|
| Hung Le | @Hungoliann | Data exploration, visualization, overall project coordination |
| Angel Chen | @AngelChen914 | Data collection, exploratory data analysis (EDA), dataset documentation |
| Bhaumi Nadella | @Bhaumii | Team coordination and updates, pulling the full dataset, defining the 90% high-attendance label, data preprocessing, feature engineering |
| Jameilynn Sibri | @jamei-iiii | Model selection, hyperparameter tuning, model training and optimization |
| Samil Rodriguez | @SalmonSalado | Model evaluation, performance analysis, results interpretation |
 
---

## 🎯 **Project Highlights**

**Example:**

- Developed a machine learning model using `[model type/technique]` to address `[challenge project task]`.
- Achieved `[key metric or result]`, demonstrating `[value or impact]` for `[host company]`.
- Generated actionable insights to inform business decisions at `[host company or stakeholders]`.
- Implemented `[specific methodology]` to address industry constraints or expectations.

---

## 👩🏽‍💻 **Setup and Installation**

**Provide step-by-step instructions so someone else can run your code and reproduce your results. Depending on your setup, include:**

* How to clone the repository
* How to install dependencies
* How to set up the environment
* How to access the dataset(s)
* How to run the notebook or scripts

---

## 🏗️ **Project Overview**
This project connects to the Break Through Tech AI program because it provides an opportunity to apply and showcase the machine learning and analytical skills that were developed during the Summer Machine Learning Foundations course. 
Guided by our challenge advisor, Christina Coleman, as part of an independent sports fan engagement initiative, our objective is to build a binary classification ML model that can predict whether a football game is likely to have a high or low attendance. 
The real-world significance of the project is that predicting stadium attendance of football games can help collegiate athletic departments optimize game-day logisitics like staffing and concessions to improve the overall fan experience.

## 📊 **Key Findings From EDA**

Data: 2,021 FBS home games (2024–2026 seasons). 1,673 have a usable high_attendance label (≥90% of capacity), and 44% of those are high-attendance.

Stadium capacity is the strongest predictor of attendance (correlation 0.92), but some large stadiums still draw well below their size.
Team strength matters. Home pregame Elo correlates at 0.72 and away pregame Elo at 0.37.
Conference splits attendance sharply. The SEC (~79k) and Big Ten (~65k) lead; the MAC and C-USA trail at ~14k.
Weather has almost no effect. Temperature, precipitation and wind all correlate near zero.
Attendance is right-skewed. The median is ~36k, while a few games top 100k.

Data quality: 14% of games are missing attendance. 308 games exceed listed capacity, likely due to outdated capacity figures; this doesn't affect the label.

Takeaway: Venue, conference and team strength should be the core features; weather adds little.

---

## 🧠 **Model Development**

**You might consider describing the following (as applicable):**

* Model(s) used (e.g., CNN with transfer learning, regression models)
* Feature selection and Hyperparameter tuning strategies
* Training setup (e.g., % of data for training/validation, evaluation metric, baseline performance)


---

## 📈 **Results & Key Findings**

**You might consider describing the following (as applicable):**

* Performance metrics (e.g., Accuracy, F1 score, RMSE)
* How your model performed
* Insights from evaluating model fairness

**Potential visualizations to include:**

* Confusion matrix, precision-recall curve, feature importance plot, prediction distribution, outputs from fairness or explainability tools

---

## 🚀 **Next Steps**

**You might consider addressing the following (as applicable):**

* What are some of the limitations of your model?
* What would you do differently with more time/resources?
* What additional datasets or techniques would you explore?

---

## 📝 **License**

This project is licensed under the MIT License.

---

## 📄 **References** (Optional but encouraged)

- [CollegeFootballData API](https://collegefootballdata.com) for games, venues and team Elo ratings
- [Open-Meteo Historical Weather API](https://open-meteo.com) for game-day weather

---

## 🙏 **Acknowledgements** 

Thank you to our Challenge Advisor, Christina Coleman, our AI Studio Coach, Bhavya Gopal, and the Break Through Tech AI Program for their guidance and support.
