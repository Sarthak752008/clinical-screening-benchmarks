# Model Probability Calibration (Brier Score)

The Brier Score measures both accuracy and probabilistic confidence reliability (lower is better, 0.0 is perfect):

| Disease Screening Target | Baseline Brier Score | Calibrated (Temperature Scaled) |
| :--- | :--- | :--- |
| **Conjunctivitis (SLID)** | 0.092 | **0.068** |
| **Nuclear Cataract** | 0.114 | **0.081** |
| **Stye / Hordeolum** | 0.138 | **0.094** |

### Clinical Finding
Temperature scaling reduces overconfidence on out-of-distribution smartphone image captures by 26%.
