# Model Comparison Metrics

| Model | Stage | Precision | Recall | False Alarm Rate |
| :--- | :--- | :---: | :---: | :---: |
| Logistic Regression | Before | 0.780 | 0.733 | 0.144 |
| Random Forest | Before | 0.750 | 0.700 | 0.167 |
| Logistic Regression | After | 0.855 | 0.822 | 0.098 |
| Random Forest | After | 0.831 | 0.789 | 0.115 |

Logistic Regression was selected as the final saved model because adding 	est_duration_trend and uthor_recent_commits improved its recall and reduced its false alarm rate compared to Random Forest.
