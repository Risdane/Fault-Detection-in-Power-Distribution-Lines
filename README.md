# Fault Detection in Power Distribution Lines

## 📌 Project Overview

This project implements a **machine learning–based fault detection and classification pipeline** for **power distribution lines** using three-phase voltage and current measurements.

The objective is to automatically identify and classify common distribution system faults such as **Single Line-to-Ground (SLG)**, **Line-to-Line (LL)**, **Double Line-to-Ground (DLG)**, and **Three-Phase (LLL)** faults.  
The workflow reflects **industry-grade protection analytics and smart grid monitoring practices** used by power utilities and distribution system operators.

Synthetic fault data is used to simulate realistic operating and faulted conditions while preserving **fundamental power system behavior**, enabling reproducible experimentation and model validation.

---

## 📊 Results & Outputs

This section summarizes the key outcomes of the project using saved plots, metrics, and trained models generated from the analysis notebooks.  
All outputs are organized under the `results/` directory for clear separation between **exploratory analysis** and **final model results**.

---

### 🔹 Exploratory Data Analysis & Feature Validation

Prior to model training, extensive exploratory analysis was performed to validate both the **raw electrical data** and the **engineered features**.

Saved EDA plots (from Notebook 01 & 02):

- `results/plots/eda/phase_voltage_distribution.png`
- `results/plots/eda/phase_current_distribution.png`
- `results/plots/eda/voltage_imbalance_distribution.png`
- `results/plots/eda/current_imbalance_distribution.png`
- `results/plots/eda/feature_correlation_heatmap.png`

These analyses confirm that:
- Raw voltage and current measurements exhibit realistic behavior under normal and faulted conditions
- Voltage and current imbalance features clearly separate balanced operation from unbalanced fault scenarios
- Feature correlations are well-suited for ensemble-based machine learning models

EDA plots are documented in the notebooks and serve as **engineering validation**, rather than headline performance results.

---

### 🔹 Fault Classification Performance

![Random Forest Confusion Matrix](results/plots/confusion_matrix_random_forest.png)

Saved plots:
- `results/plots/confusion_matrix_random_forest.png`
- `results/plots/confusion_matrix_svm.png`

These confusion matrices demonstrate:
- High classification accuracy across all fault categories  
- Clear separation between balanced (normal) and unbalanced fault conditions  
- Strong reliability in identifying severe short-circuit events  

Fault types evaluated:
- Normal operation
- Single Line-to-Ground (SLG)
- Line-to-Line (LL)
- Double Line-to-Ground (DLG)
- Three-Phase Fault (LLL)

---

### 🔹 Model Evaluation Metrics

Saved metrics:
- `results/metrics/classification_metrics_random_forest.csv`
- `results/metrics/classification_metrics_svm.csv`

The saved CSV files report:
- Overall accuracy  
- Macro-averaged precision  
- Macro-averaged recall  
- Macro-averaged F1-score  

Key observations:
- Random Forest achieves consistently high performance across all fault types  
- SVM provides competitive results with slightly higher sensitivity to class boundaries  
- Macro-averaged metrics ensure balanced evaluation across all fault classes  

These metrics provide **quantitative evidence** of model effectiveness beyond visual inspection.

---

### 🔹 Feature Importance & Interpretability

![Feature Importance (Random Forest)](results/plots/feature_importance_random_forest.png)

Saved plot:
- `results/plots/feature_importance_random_forest.png`

Feature importance analysis indicates:
- Current-related statistical features are dominant fault indicators  
- Voltage and current imbalance strongly influence unbalanced fault detection  
- Learned feature importance aligns with known **power system fault theory**  

This interpretability is essential for trust and adoption in protection, monitoring, and smart grid applications.

---

### 🔹 Trained Model Artifacts

Saved models:
- `results/models/random_forest_fault_model.pkl`
- `results/models/svm_fault_model.pkl`

These serialized models:
- Can be reused without retraining  
- Enable fast fault classification on new measurements  
- Represent deployable intelligence for real-time monitoring systems  

---

## 🛠 Tools & Technologies

- Python  
- NumPy, pandas  
- scikit-learn (Random Forest, SVM)  
- Power system fault modeling (voltage & current analysis)  
- Data visualization (Matplotlib, Seaborn)  
- Jupyter Notebook  

---

## ▶️ How to Run

1. Generate synthetic fault data using `01_data_generation.ipynb`
2. Perform feature extraction using `02_feature_extraction.ipynb`
3. Train classification models using `03_model_training.ipynb`
4. Evaluate results and generate plots using `04_evaluation_visualization.ipynb`
5. Final plots, metrics, and trained models will be saved automatically in `results/`

---

## 📂 Project Structure


```
Fault-Detection-Distribution-Lines/
├── data/
│ ├── raw/
│ │ └── synthetic_fault_data.csv
│ └── processed/
│ └── processed_fault_data.csv
├── notebooks/
│ ├── 01_data_generation.ipynb
│ ├── 02_feature_extraction.ipynb
│ ├── 03_model_training.ipynb
│ └── 04_evaluation_visualization.ipynb
├── results/
│ ├── plots/
│ │ ├── confusion_matrix_random_forest.png
│ │ ├── confusion_matrix_svm.png
│ │ ├── feature_importance_random_forest.png
│ │ └── eda/
│ │ ├── phase_voltage_distribution.png
│ │ ├── phase_current_distribution.png
│ │ ├── voltage_imbalance_distribution.png
│ │ ├── current_imbalance_distribution.png
│ │ └── feature_correlation_heatmap.png
│ ├── metrics/
│ │ ├── classification_metrics_random_forest.csv
│ │ └── classification_metrics_svm.csv
│ └── models/
│ ├── random_forest_fault_model.pkl
│ └── svm_fault_model.pkl
├── README.md
└── LICENSE
```

---

## 📌 Author
Akash Das
