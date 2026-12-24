![Python](https://img.shields.io/badge/Python-3.10+-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.x-orange)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)

📄 **[Full Project Report](reports/report.md)**

## 📊 Quick Look
![Confusion Matrix](reports/fig2_confusion_matrix.png)
![Feature Importance](reports/fig4_feature_importance.png)

# Train Failure Prediction (Predictive Maintenance)

Predict whether a train component will fail within 21 days, using daily temperature,
vibration and error codes.

**The data is simulated** (`src/generate_data.py`): 10 trains, 160 components,
about 128,000 daily readings. Results do not show real-world performance.

## Run
    pip install -r requirements.txt
    python src/generate_data.py      # optional, run from the project root
Then run the notebooks in order: 01_eda, 02_preprocessing, 03_modeling.

## Method
- Features: 7/30-day rolling stats, deviation from each component's first 60 days,
  error counts, component type. Only past and current data are used.
- Time-based split (about 70/15/15)
- Random Forest vs HistGradientBoosting, both with balanced class weights
- Alarm threshold (0.85) and model chosen on validation only

## Test results
| Metric | Value |
|---|---|
| Failures detected at least 7 days ahead | 101 / 101 |
| Recall (days within 21 days of failure that raised an alarm) | 99.8% |
| Precision (alarm days that were within 21 days of failure) | 60.5% |
| False alarm days | 1446 |

## Limitations
- About 4 in 10 alarm days are false. In the simulation degradation starts at 70% of
  component life, often long before the 21-day window.
- Precision is much lower on test than on validation, so the threshold does not
  transfer perfectly over time.
- Training data has very few failure examples (240 rows).
- "Detected" means at least one alarm 7 to 21 days before failure.
- The baseline feature assumes a component is healthy in its first 60 days.
- The test period was also looked at while developing an earlier version of the model.
