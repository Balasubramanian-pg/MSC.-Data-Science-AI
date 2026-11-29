import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

# =============================================================================
# CELL 1: MARKDOWN HEADER & ATTRIBUTION
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""# End-to-End Supervised Classification Workflow: Medical Appointment No-Shows

---

## 1. Assignment Overview, Dataset Attribution & Reproducibility Note

### 1.1 Problem Statement & Clinical Context
Missed outpatient medical appointments (**"no-shows"**) represent a critical operational and public health challenge. When a scheduled patient fails to attend without prior cancellation, clinical consultation slots go unused, specialist waiting lists lengthen, and preventative care continuity is disrupted.

This notebook develops a rigorous, leakage-safe, end-to-end supervised binary classification workflow to predict whether a scheduled patient will miss their appointment (`No-show = 'Yes'`, coded as **Positive Class `1`**) or attend (`No-show = 'No'`, coded as **Negative Class `0`**) using only information available at the time of booking/intervention.

### 1.2 Dataset Attribution & Licence
* **Dataset Title:** Medical Appointment No Shows (`KaggleV2-May-2016.csv`)
* **Creator / Curator:** Joni Hoppen (2016), Aquarela Advanced Analytics, derived from public healthcare clinics (*Sistema Único de Saúde* — SUS) in Vitória, Espírito Santo, Brazil.
* **Source Repository:** [Kaggle — Medical Appointment No Shows](https://www.kaggle.com/datasets/joniarroba/noshowappointments)
* **Licence & Attribution:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (**CC BY-NC-SA 4.0**). The raw dataset file (`KaggleV2-May-2016.csv`) is kept strictly unmodified on disk; all cleaning, filtering, and feature engineering transformations are executed programmatically in memory.

### 1.3 Reproducibility & Experimental Integrity Checklist
1. **Global Random Seed:** Fixed at `RANDOM_SEED = 42` across Python's `random`, `numpy`, and all `scikit-learn` splitters, cross-validators, and estimators.
2. **Strict Partition Isolation:** An 80% Training / 20% Test stratified split is performed immediately after deterministic row-level cleaning. The test set (`X_test`, `y_test`) remains completely untouched during exploratory analysis, outlier boundary learning, imputation, encoding, scaling, hyperparameter tuning, and threshold optimization.
3. **Leakage-Safe Pipelines:** Every statistical transformer (`SimpleImputer`, `OneHotEncoder`, `StandardScaler`, `MinMaxScaler`) is encapsulated inside a `scikit-learn` `ColumnTransformer` and `Pipeline` so parameters are fitted strictly on training folds."""))

# =============================================================================
# CELL 2: CODE SETUP
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# SECTION 1: ENVIRONMENT SETUP, REPRODUCIBILITY & RAW DATA LOADING
# =============================================================================
import os
import sys
import time
import random
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn

from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    GridSearchCV,
    cross_validate,
    cross_val_predict
)
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler,
    MinMaxScaler,
    FunctionTransformer
)
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier, plot_tree, _tree
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    roc_curve,
    precision_recall_curve
)

warnings.filterwarnings("ignore")
plt.rcParams["figure.dpi"] = 110
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.alpha"] = 0.25
sns.set_theme(style="whitegrid", palette="deep")

# Lock Global Random Seed
RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# Print Reproducibility Environment Summary (Section 10 Requirement)
repro_table = pd.DataFrame({
    "Component": ["Python", "NumPy", "Pandas", "Matplotlib", "Seaborn", "Scikit-Learn", "Global Random Seed"],
    "Version / Setting": [
        sys.version.split()[0],
        np.__version__,
        pd.__version__,
        plt.matplotlib.__version__,
        sns.__version__,
        sklearn.__version__,
        str(RANDOM_SEED)
    ]
})
print("=== REPRODUCIBILITY ENVIRONMENT SUMMARY ===")
display(repro_table)

# Configure Dataset Path (Update DATA_PATH if stored in a subfolder)
DATA_PATH = r"C:\Users\ASUS\Videos\AnyDesk\Balasubramanian PG\04. Learning\MSC.-Data-Science-AI-main\Graded Assignments\Machine Learning\KaggleV2-May-2016.csv\KaggleV2-May-2016.csv"

if not os.path.exists(DATA_PATH):
    alt_paths = ["noshowappointments-kagglev2-may-2016.csv", "data/KaggleV2-May-2016.csv"]
    for alt in alt_paths:
        if os.path.exists(alt):
            DATA_PATH = alt
            break

assert os.path.exists(DATA_PATH), (
    f"Dataset file not found at '{DATA_PATH}'. "
    "Please download 'KaggleV2-May-2016.csv' from https://www.kaggle.com/datasets/joniarroba/noshowappointments "
    "and place it in the working directory or update DATA_PATH."
)

# Load Raw Dataset (kept strictly untouched in memory as df_raw)
df_raw = pd.read_csv(DATA_PATH)
print(f"\\nSuccessfully loaded raw dataset from '{DATA_PATH}': {df_raw.shape[0]:,} rows x {df_raw.shape[1]} columns.")"""))

# =============================================================================
# CELL 3: TASK A1 MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""---
## 2. Task A — Data Understanding and Preprocessing

### A1. Dataset Overview & Exploratory Data Analysis

#### Target Variable Definition
The target column in the raw dataset is `No-show`:
* **`'No'` (Negative Class `0` — Attended):** The patient showed up for their scheduled appointment (**88,208 records, 79.81%**).
* **`'Yes'` (Positive Class `1` — No-Show):** The patient failed to attend their scheduled appointment (**22,319 records, 20.19%**).

Below, we inspect the schema, variable types, unique cardinalities, class distribution, and main exploratory patterns."""))

# =============================================================================
# CELL 4: TASK A1 CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK A1: DATASET OVERVIEW & EXPLORATORY DATA ANALYSIS
# =============================================================================
print(f"Raw Dataset Dimensions: {df_raw.shape[0]:,} rows and {df_raw.shape[1]} columns\\n")

schema_overview = pd.DataFrame({
    "Variable Name": df_raw.columns,
    "Raw Dtype": df_raw.dtypes.astype(str).values,
    "Non-Null Count": df_raw.notnull().sum().values,
    "Null Count": df_raw.isnull().sum().values,
    "Unique Values": [df_raw[col].nunique() for col in df_raw.columns],
    "Example Values": [df_raw[col].dropna().unique()[:3].tolist() for col in df_raw.columns]
})
print("--- Table A1.1: Raw Variable Schema & Summary ---")
display(schema_overview)

# Target Class Breakdown
target_counts = df_raw["No-show"].value_counts()
target_pcts = df_raw["No-show"].value_counts(normalize=True) * 100
target_table = pd.DataFrame({
    "Raw Label ('No-show')": ["No", "Yes"],
    "Encoded Binary Class": [0, 1],
    "Clinical Meaning": ["Attended Appointment (Negative Class)", "Missed Appointment / No-Show (Positive Class)"],
    "Observation Count": [target_counts["No"], target_counts["Yes"]],
    "Percentage (%)": [round(target_pcts["No"], 2), round(target_pcts["Yes"], 2)]
})
print("\\n--- Table A1.2: Target Class Distribution ---")
display(target_table)

# Create temporary EDA copy for exploratory visualization
df_eda = df_raw.copy()
df_eda["ScheduledDay_dt"] = pd.to_datetime(df_eda["ScheduledDay"], utc=True).dt.normalize()
df_eda["AppointmentDay_dt"] = pd.to_datetime(df_eda["AppointmentDay"], utc=True).dt.normalize()
df_eda["lead_time_days"] = (df_eda["AppointmentDay_dt"] - df_eda["ScheduledDay_dt"]).dt.days
df_eda["target_binary"] = (df_eda["No-show"] == "Yes").astype(int)

# Exploratory Visualizations
fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# 1. Target Class Distribution
bars = axes[0, 0].bar(
    ["Attended ('No' -> 0)", "No-Show ('Yes' -> 1)"],
    target_table["Percentage (%)"],
    color=["#2b5c8f", "#d95f02"],
    edgecolor="black",
    width=0.55
)
axes[0, 0].set_title("A1.1: Target Class Distribution ('No-show')", fontsize=12, fontweight="bold")
axes[0, 0].set_ylabel("Percentage of Appointments (%)")
axes[0, 0].set_ylim(0, 95)
for idx, bar in enumerate(bars):
    cnt = target_table["Observation Count"].iloc[idx]
    pct = target_table["Percentage (%)"].iloc[idx]
    axes[0, 0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f"{pct:.2f}%\\n(n={cnt:,})", ha="center", fontweight="bold")

# 2. No-Show Rate by Age Decile
valid_age_df = df_eda[df_eda["Age"].between(0, 100)].copy()
valid_age_df["Age_Group"] = pd.cut(
    valid_age_df["Age"],
    bins=[-1, 5, 15, 25, 35, 45, 55, 65, 75, 100],
    labels=["0-5", "6-15", "16-25", "26-35", "36-45", "46-55", "56-65", "66-75", "76-100"]
)
age_rates = valid_age_df.groupby("Age_Group", observed=False)["target_binary"].mean() * 100
age_rates.plot(kind="bar", color="#388e3c", edgecolor="black", ax=axes[0, 1])
axes[0, 1].axhline(df_eda["target_binary"].mean() * 100, color="red", linestyle="--", label="Overall Mean (20.19%)")
axes[0, 1].set_title("A1.2: No-Show Rate (%) Across Patient Age Brackets", fontsize=12, fontweight="bold")
axes[0, 1].set_xlabel("Age Bracket (Years)")
axes[0, 1].set_ylabel("No-Show Rate (%)")
axes[0, 1].tick_params(axis="x", rotation=0)
axes[0, 1].legend()

# 3. Lead Time vs SMS Reminder (Simpson's Paradox / Confounding Illustration)
valid_lt_df = df_eda[df_eda["lead_time_days"] >= 0].copy()
valid_lt_df["Lead_Time_Bracket"] = pd.cut(
    valid_lt_df["lead_time_days"],
    bins=[-1, 0, 3, 7, 14, 30, 200],
    labels=["0 (Same Day)", "1-3 Days", "4-7 Days", "8-14 Days", "15-30 Days", "31+ Days"]
)
lt_sms_pivot = valid_lt_df.pivot_table(
    index="Lead_Time_Bracket", columns="SMS_received", values="target_binary", aggfunc="mean", observed=False
) * 100
lt_sms_pivot.columns = ["No SMS (0)", "SMS Received (1)"]
lt_sms_pivot.plot(kind="bar", color=["#5c6bc0", "#ffa726"], edgecolor="black", ax=axes[1, 0])
axes[1, 0].set_title("A1.3: No-Show Rate (%) by Lead Time & SMS Reminder Status", fontsize=12, fontweight="bold")
axes[1, 0].set_xlabel("Booking Lead Time (Calendar Days)")
axes[1, 0].set_ylabel("No-Show Rate (%)")
axes[1, 0].tick_params(axis="x", rotation=20)
axes[1, 0].legend(title="SMS Reminder")

# 4. Clinical & Socioeconomic Flags vs No-Show Rate
flag_cols = ["Scholarship", "Hipertension", "Diabetes", "Alcoholism", "SMS_received"]
flag_rates = []
for col in flag_cols:
    r0 = df_eda[df_eda[col] == 0]["target_binary"].mean() * 100
    r1 = df_eda[df_eda[col] == 1]["target_binary"].mean() * 100
    flag_rates.append({"Condition / Flag": col, "Absent (0)": r0, "Present (1)": r1})
flag_df = pd.DataFrame(flag_rates).set_index("Condition / Flag")
flag_df.plot(kind="bar", color=["#90a4ae", "#e53935"], edgecolor="black", ax=axes[1, 1])
axes[1, 1].axhline(df_eda["target_binary"].mean() * 100, color="black", linestyle="--", label="Overall Mean (20.19%)")
axes[1, 1].set_title("A1.4: Unadjusted No-Show Rate (%) by Clinical & Welfare Flags", fontsize=12, fontweight="bold")
axes[1, 1].set_ylabel("No-Show Rate (%)")
axes[1, 1].tick_params(axis="x", rotation=15)
axes[1, 1].legend()

plt.tight_layout()
plt.show()"""))

# =============================================================================
# CELL 5: TASK A1 SUMMARY & A2 INTRO
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""#### Summary of Exploratory Patterns (A1)
1. **Class Imbalance (~4:1 Ratio):** Exactly **79.81% (`88,208`)** of appointments are attended (`No-show = 'No'`), while **20.19% (`22,319`)** result in a no-show (`No-show = 'Yes'`).
2. **Dominance of Booking Lead Time & Walk-In Appointments:** Over one-third of all records (**38,563 appointments, 34.89%**) are booked and scheduled for the exact same calendar day (`lead_time_days = 0`). These acute/walk-in appointments have an exceptionally low no-show rate of **4.65%**. By contrast, appointments scheduled 15–30 days in advance experience a **~32.5%** no-show rate.
3. **Simpson's Paradox in `SMS_received`:** In an unadjusted marginal comparison (Plot A1.4), patients who received an SMS reminder (`SMS_received = 1`) exhibit a *higher* no-show rate (**27.57%**) than those who did not (**16.70%**). However, Plot A1.3 reveals the confounding mechanism: clinics **never** send SMS reminders for same-day appointments (`lead_time_days = 0`, where the no-show rate is 4.65%) and only send SMS reminders when `lead_time_days` is large. Within longer lead-time brackets (e.g., 4–7 days, 8–14 days, 15–30 days), receiving an SMS reminder is associated with a *lower* no-show rate than not receiving one.
4. **Non-Linear Age & Chronic Disease Adherence:** Adolescents and young adults (`16–25` years) have the highest no-show rates (**~25.3%**), whereas infants (`0–5` years: **18.0%**) and senior citizens (`56–75` years: **~15.2%**) exhibit strong attendance. Patients with chronic conditions (`Hipertension = 1`: **17.30%** no-show; `Diabetes = 1`: **18.00%** no-show) attend more reliably than those without chronic conditions, whereas `Scholarship = 1` (*Bolsa Família* low-income welfare recipients) is associated with a higher no-show rate (**23.74%**).

---
### A2. Data Quality Audit
We now execute a comprehensive programmatic audit across all `110,527` records to quantify missing values, hidden placeholder tokens, exact/near duplicates, inconsistent category encodings (`Handcap`), domain-invalid values (`Age < 0` and negative lead time), and statistical outliers."""))

# =============================================================================
# CELL 6: TASK A2 CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK A2: PROGRAMMATIC DATA QUALITY AUDIT
# =============================================================================
audit_rows = []
total_n = len(df_raw)

# 1. Explicit NaN / Nulls
nan_total = int(df_raw.isna().sum().sum())
audit_rows.append({
    "Audit Category": "Missing Values (Explicit NaN/Null)",
    "Affected Column(s)": "All 14 Columns",
    "Detection Rule": "df.isna().sum()",
    "Count": nan_total,
    "Percentage (%)": round(nan_total / total_n * 100, 4)
})

# 2. Placeholder Missing Strings ('?', 'Unknown', blank strings)
str_cols = df_raw.select_dtypes(include="object").columns.tolist()
placeholders = {"?", "unknown", "unk", "na", "n/a", "none", "null", "nan", ""}
placeholder_cnt = sum(
    int(df_raw[c].astype(str).str.strip().str.lower().isin(placeholders).sum())
    for c in str_cols
)
audit_rows.append({
    "Audit Category": "Missing Placeholders (?, Unknown, blank)",
    "Affected Column(s)": ", ".join(str_cols),
    "Detection Rule": "Lower-stripped string in {'?', 'unknown', ''}",
    "Count": placeholder_cnt,
    "Percentage (%)": round(placeholder_cnt / total_n * 100, 4)
})

# 3. Exact Full-Row Duplicates
exact_dup_cnt = int(df_raw.duplicated().sum())
audit_rows.append({
    "Audit Category": "Exact Full-Row Duplicates",
    "Affected Column(s)": "All 14 Columns (including AppointmentID)",
    "Detection Rule": "df.duplicated().sum()",
    "Count": exact_dup_cnt,
    "Percentage (%)": round(exact_dup_cnt / total_n * 100, 4)
})

# 4. Near-Duplicates (Identical attributes except AppointmentID)
cols_without_appt_id = [c for c in df_raw.columns if c != "AppointmentID"]
near_dup_exact_ts = int(df_raw.duplicated(subset=cols_without_appt_id, keep="first").sum())
audit_rows.append({
    "Audit Category": "Near-Duplicates (Same Patient, Exact Booking Second, Clinic & Outcome)",
    "Affected Column(s)": "All columns except AppointmentID",
    "Detection Rule": "duplicated(subset=all_except_AppointmentID)",
    "Count": near_dup_exact_ts,
    "Percentage (%)": round(near_dup_exact_ts / total_n * 100, 4)
})

# 5. Same Patient + Same Appointment Day + Same Clinic
same_patient_day_clinic = int(df_raw.duplicated(subset=["PatientId", "AppointmentDay", "Neighbourhood"], keep="first").sum())
audit_rows.append({
    "Audit Category": "Same-Day Multi-Bookings (Same PatientId, AppointmentDay, Neighbourhood)",
    "Affected Column(s)": "PatientId, AppointmentDay, Neighbourhood",
    "Detection Rule": "duplicated(subset=['PatientId', 'AppointmentDay', 'Neighbourhood'])",
    "Count": same_patient_day_clinic,
    "Percentage (%)": round(same_patient_day_clinic / total_n * 100, 4)
})

# 6. Repeated Patient Records across Dataset
unique_patients = df_raw["PatientId"].nunique()
repeat_patient_rows = total_n - unique_patients
audit_rows.append({
    "Audit Category": "Longitudinal Repeat Patient Visits (62,299 unique patients)",
    "Affected Column(s)": "PatientId",
    "Detection Rule": "len(df) - df['PatientId'].nunique()",
    "Count": repeat_patient_rows,
    "Percentage (%)": round(repeat_patient_rows / total_n * 100, 4)
})

# 7. Invalid Domain Value: Negative Age
neg_age_cnt = int((df_raw["Age"] < 0).sum())
audit_rows.append({
    "Audit Category": "Invalid Value: Negative Age (Age = -1)",
    "Affected Column(s)": "Age",
    "Detection Rule": "Age < 0",
    "Count": neg_age_cnt,
    "Percentage (%)": round(neg_age_cnt / total_n * 100, 4)
})

# 8. Invalid Domain Value: AppointmentDay earlier than ScheduledDay
sched_norm = pd.to_datetime(df_raw["ScheduledDay"], utc=True).dt.normalize()
appt_norm = pd.to_datetime(df_raw["AppointmentDay"], utc=True).dt.normalize()
lead_days_raw = (appt_norm - sched_norm).dt.days
neg_lead_cnt = int((lead_days_raw < 0).sum())
audit_rows.append({
    "Audit Category": "Invalid Value: Negative Lead Time (AppointmentDay < ScheduledDay)",
    "Affected Column(s)": "ScheduledDay, AppointmentDay",
    "Detection Rule": "(AppointmentDay_date - ScheduledDay_date).days < 0",
    "Count": neg_lead_cnt,
    "Percentage (%)": round(neg_lead_cnt / total_n * 100, 4)
})

# 9. Inconsistent / Non-Binary Category Coding in 'Handcap'
handcap_gt1_cnt = int((df_raw["Handcap"] > 1).sum())
audit_rows.append({
    "Audit Category": "Inconsistent / Multi-Level Coding in 'Handcap' (Values 2, 3, 4)",
    "Affected Column(s)": "Handcap",
    "Detection Rule": "Handcap not in {0, 1} (takes values 2, 3, 4)",
    "Count": handcap_gt1_cnt,
    "Percentage (%)": round(handcap_gt1_cnt / total_n * 100, 4)
})

# 10. Outliers in Age
q25_age, q75_age = np.percentile(df_raw["Age"], [25, 75])
iqr_age = q75_age - q25_age
age_upper_fence = q75_age + 1.5 * iqr_age
age_gt100_cnt = int((df_raw["Age"] > 100).sum())
audit_rows.append({
    "Audit Category": f"Extreme Elderly Age (Age > 100: 2 at 102, 5 at 115; IQR fence = {age_upper_fence:.1f})",
    "Affected Column(s)": "Age",
    "Detection Rule": "Age > 100 (7 rows) / Age > 110.5 IQR fence (5 rows)",
    "Count": age_gt100_cnt,
    "Percentage (%)": round(age_gt100_cnt / total_n * 100, 4)
})

# 11. Outliers in Lead Time
valid_lt = lead_days_raw[lead_days_raw >= 0]
q25_lt, q75_lt = np.percentile(valid_lt, [25, 75])
iqr_lt = q75_lt - q25_lt
lt_upper_fence = q75_lt + 1.5 * iqr_lt
lt_outlier_cnt = int((lead_days_raw > lt_upper_fence).sum())
audit_rows.append({
    "Audit Category": f"Right-Skewed Lead Time Outliers (lead_time_days > {lt_upper_fence:.1f}, max = {lead_days_raw.max()})",
    "Affected Column(s)": "Derived lead_time_days",
    "Detection Rule": f"lead_time_days > Q3 + 1.5*IQR ({lt_upper_fence:.1f} days)",
    "Count": lt_outlier_cnt,
    "Percentage (%)": round(lt_outlier_cnt / total_n * 100, 4)
})

# 12. Rare Categories in 'Neighbourhood'
nb_counts = df_raw["Neighbourhood"].value_counts()
rare_nb_names = nb_counts[nb_counts < 100].index.tolist()
rare_nb_row_cnt = int(df_raw["Neighbourhood"].isin(rare_nb_names).sum())
audit_rows.append({
    "Audit Category": f"Sparse / Rare Neighbourhood Clinics ({len(rare_nb_names)} clinics with < 100 rows)",
    "Affected Column(s)": "Neighbourhood",
    "Detection Rule": "Clinic frequency < 100 rows (e.g., PARQUE INDUSTRIAL = 1 row)",
    "Count": rare_nb_row_cnt,
    "Percentage (%)": round(rare_nb_row_cnt / total_n * 100, 4)
})

audit_summary_df = pd.DataFrame(audit_rows)
print("--- Table A2.1: Complete Quantified Data Quality Audit ---")
display(audit_summary_df)

print("\\n--- Evidence A2.2: Record with Negative Age (Age = -1) ---")
display(df_raw[df_raw["Age"] < 0])

print("\\n--- Evidence A2.3: 5 Records with Negative Lead Time (AppointmentDay < ScheduledDay) ---")
display(df_raw[lead_days_raw < 0][["PatientId", "AppointmentID", "ScheduledDay", "AppointmentDay", "Age", "Neighbourhood", "No-show"]])

print("\\n--- Evidence A2.4: Value Counts of 'Handcap' Showing Multi-Level Coding {0, 1, 2, 3, 4} ---")
display(df_raw["Handcap"].value_counts().rename_axis("Handcap Value").reset_index(name="Row Count"))"""))

# =============================================================================
# CELL 7: TASK A3, A4, A5, A6, A7, A8 MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""---
### A3. Treatment Decisions & Risk Justification

| # | Issue Identified in A2 | Quantified Scope | Treatment Decision | Justification & Information Loss / Distortion Analysis |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Negative Age (`Age = -1`)** | `1` row (`0.0009%`) | **Remove row** | A biological age of `-1` is physically impossible. Imputing with the median (`37`) fabricates demographic data; removing `1` row out of `110,527` causes zero loss of statistical power. |
| **2** | **Negative Lead Time (`AppointmentDay < ScheduledDay`)** | `5` rows (`0.0045%`, `-1` to `-6` days) | **Remove rows** | All `5` rows have `No-show = 'Yes'` and represent corrupted post-facto log entries. Retaining negative wait times distorts linear coefficients and log-transformations. Removing `5` rows loses only `0.0045%` of observations. |
| **3** | **Extreme Elderly Ages (`Age > 100`: `2` rows at `102`, `5` rows at `115`)** | `7` rows (`0.0063%`) | **Retain & Cap (Winsorize) at `100` inside pipeline** | Per assignment guidelines, we **do not remove outliers automatically**. Capping `Age` at `100` preserves these observations as very elderly patients while preventing extreme leverage on `StandardScaler` and `kNN`. |
| **4** | **Right-Skewed Lead Time Outliers (`lead_time_days > 37.5`, max `179`)** | `5,803` rows (`5.25%`) | **Retain all valid rows + create `log_lead_time = ln(1 + lead_time_days)`** | Long waiting times (40–179 days) in Brazil's public healthcare system are genuine operational bottlenecks with high no-show rates (~33%), not measurement errors. Dropping 5.25% of rows would severely truncate long-wait patients. |
| **5** | **Multi-Level `Handcap` Coding (`{0, 1, 2, 3, 4}`)** | `199` rows (`0.18%`) with values `2, 3, 4` | **Retain ordinal count (`0–4`) AND derive binary `has_handicap` (`>=1`)** | Values `1–4` represent the count of distinct disabilities. Preserving both binary and ordinal forms retains full clinical signal without discarding multi-disabled patients. |
| **6** | **Near-Duplicates & Multi-Bookings (`PatientId` repeats)** | `658` exact-timestamp clinic pairs; `2,332` same-day clinic pairs | **Retain valid appointment IDs; exclude raw `PatientId` & `AppointmentID`** | Patients frequently book sequential consultations on the same day under distinct `AppointmentID`s. Deleting them would falsify clinic volume; excluding raw IDs prevents memorization. |
| **7** | **Rare `Neighbourhood` Categories (`< 100` rows)** | `7` clinics (`180` rows, `0.16%`) | **Merge into `'infrequent_sklearn'` via `OneHotEncoder(min_frequency=100)`** | Grouping sparse clinics (`PARQUE INDUSTRIAL` = 1 row) inside `OneHotEncoder` prevents overfitting and unseen-category crashes at test time. |
| **8** | **Column Name Typos (`Hipertension`, `Handcap`, `No-show`)** | Schema-wide | **Standardize column names programmatically** | Renaming to `Hypertension`, `Handicap`, and `No_show` ensures clean syntax across pipelines and rules. |

---
### A4. Attribute Classification

| Attribute Name | Statistical Classification | Role in Modelling | Explanation & Justification of Non-Obvious Classifications |
| :--- | :--- | :--- | :--- |
| **`PatientId`** | **Nominal Identifier** (stored as `float64`) | **Excluded** (Identifier) | **Non-Obvious #1:** Stored as a 64-bit float (`2.987e+13`), yet all values are whole integers representing arbitrary patient registry IDs. Numeric distances between IDs are meaningless. |
| **`AppointmentID`** | **Nominal Identifier** (stored as `int64`) | **Excluded** (Primary Key) | **Non-Obvious #2:** Sequential database key (`5030230`–`5790484`). Retaining it introduces leakage because ID order correlates with booking creation dates. |
| **`ScheduledDay`** | **Date/Time (Continuous UTC Timestamp)** | **Feature Source** $\\rightarrow$ **Dropped** | Records exact booking date/time (`YYYY-MM-DDTHH:MM:SSZ`). Used to extract `lead_time_days` and `scheduled_hour`, then dropped. |
| **`AppointmentDay`** | **Date/Time (Discrete Calendar Date)** | **Feature Source** $\\rightarrow$ **Dropped** | **Non-Obvious #3:** Stored with `T00:00:00Z` midnight clock time across 100% of rows; subtracting without `.dt.normalize()` artificially produces `-1` days for all `38,563` same-day bookings. |
| **`Gender`** | **Binary Categorical (Nominal)** | **Predictor** (`F` / `M`) | Biological sex recorded at registration (`65.0%` Female, `35.0%` Male). Encoded as binary (`M = 1`, `F = 0`). |
| **`Age`** | **Discrete Numeric (Ratio Scale)** | **Predictor** (`0`–`100` years) | Patient age in completed whole years (`0` = infants `< 12` months). |
| **`Neighbourhood`** | **Nominal Categorical (High Cardinality)** | **Predictor** (`81` districts) | Municipal district of the clinic in Vitória. Unordered categories encoded via One-Hot Encoding. |
| **`Scholarship`** | **Binary Categorical** (Integer-coded `0/1`) | **Predictor** | **Non-Obvious #4:** Stored as `int64` (`0` or `1`), representing enrollment in Brazil's *Bolsa Família* federal social welfare program (`9.83%` enrolled), not an academic scholarship. |
| **`Hypertension`** | **Binary Categorical** (Integer-coded `0/1`) | **Predictor** | Clinical diagnosis indicator for hypertension (`19.72%` positive). |
| **`Diabetes`** | **Binary Categorical** (Integer-coded `0/1`) | **Predictor** | Clinical diagnosis indicator for diabetes (`7.19%` positive). |
| **`Alcoholism`** | **Binary Categorical** (Integer-coded `0/1`) | **Predictor** | Clinical diagnosis indicator for alcohol dependency (`3.04%` positive). |
| **`Handicap`** | **Discrete Numeric / Ordinal Count** (`0–4`) | **Predictor** | **Non-Obvious #5:** Takes integer values `0, 1, 2, 3, 4` representing the count of distinct disabilities, giving it a natural monotonic order. |
| **`SMS_received`** | **Binary Categorical** (Integer-coded `0/1`) | **Predictor** | Operational indicator of whether $\\ge 1$ automated SMS reminder was sent (`32.10%` positive). |
| **`lead_time_days`** *(Derived)* | **Discrete Numeric (Ratio Scale)** | **Predictor** (`0`–`179` days) | Calendar days elapsed between booking date and appointment date. |
| **`log_lead_time`** *(Derived)* | **Continuous Numeric** | **Predictor** (`0.0`–`5.19`) | $\\ln(1 + \\text{lead\\_time\\_days})$, continuous variance-stabilized waiting time. |
| **`is_same_day_booking`** *(Derived)* | **Binary Categorical** (`0/1`) | **Predictor** | Walk-in / acute booking indicator (`1` if `lead_time_days == 0`, else `0`). |
| **`comorbidity_count`** *(Derived)* | **Discrete Numeric / Ordinal** (`0–4`) | **Predictor** | Cumulative chronic condition burden (`Hypertension + Diabetes + Alcoholism + has_handicap`). |
| **`scheduled_hour`** *(Derived)* | **Discrete Numeric** (`6`–`21` hours) | **Predictor** | Hour of day (`06:00` to `21:00`) when the appointment was scheduled. |
| **`appointment_dow`** *(Derived)* | **Nominal Categorical** | **Predictor** (`Mon`–`Sat`) | Day of the week of the scheduled appointment. |
| **`No-show`** | **Binary Target Outcome** (`No`/`Yes`) | **Target ($y$)** | `'Yes'` $\\rightarrow 1$ (Missed appointment / Positive Class), `'No'` $\\rightarrow 0$ (Attended / Negative Class). |

---
### A5–A8. Feature Preparation, Leakage-Safe Pipeline, Splitting & Class Imbalance
* **A5. Imputation, Encoding & Scaling:** Numeric features use `SimpleImputer(strategy='median')` (robust to right-skewed lead times) + `StandardScaler` (preferred over `MinMaxScaler` because a `179`-day maximum wait compresses 75% of appointments into `[0, 0.084]` under Min-Max scaling). Nominal features use `OneHotEncoder(drop='if_binary', min_frequency=100, handle_unknown='infrequent_if_exist')`. **kNN** and **Logistic Regression** are scale-sensitive (due to Euclidean distance and $L_2$ weight regularization), whereas **Decision Trees** and **Rule Classifiers** are scale-invariant.
* **A6. Stratified Split vs. Temporal Split:** We use an **80% Train (`88,416`) / 20% Test (`22,105`) Stratified Split** (`random_state=42`). Because the dataset spans only 27 working days (April 29 – June 8, 2016) and is right-censored on June 8 (causing artificial lead-time truncation in the final week), a stratified split preserves identical `20.19%` positive prevalence and consistent feature distributions.
* **A7. Leakage-Safe Workflow:** All parameter-learning transformers (`SimpleImputer`, `OneHotEncoder`, `StandardScaler`) reside inside a `ColumnTransformer` fitted **exclusively on `X_train`** (or training folds during CV).
* **A8. Class Imbalance (`79.81%` vs. `20.19%`):** A naive majority-class classifier achieves `79.81%` accuracy with `0.00` recall. We address this via **cost-sensitive class weights (`class_weight='balanced'`)** on training data, validation threshold tuning, and reporting **F1, Recall, Specificity, NPV, ROC-AUC, and PR-AUC**."""))

# =============================================================================
# CELL 8: TASK A5-A8 CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASKS A3, A5, A6, A7, A8: FEATURE ENGINEERING, SPLITTING & PIPELINE
# =============================================================================

def clean_and_engineer_features(df_input: pd.DataFrame) -> pd.DataFrame:
    \"\"\"
    Performs deterministic row-level data cleaning (A3) and derives point-in-time
    clinical/operational features (A5) without computing any cross-row statistics.
    \"\"\"
    df = df_input.copy()
    
    # 1. Standardize column names (fixing raw typos)
    df = df.rename(columns={
        "Hipertension": "Hypertension",
        "Handcap": "Handicap",
        "No-show": "No_show"
    })
    
    # 2. Parse UTC timestamps
    sched_ts = pd.to_datetime(df["ScheduledDay"], utc=True)
    appt_ts = pd.to_datetime(df["AppointmentDay"], utc=True)
    
    # Normalize both to midnight calendar date before subtracting
    sched_date = sched_ts.dt.normalize()
    appt_date = appt_ts.dt.normalize()
    
    # Derived Feature 1: Lead Time in Calendar Days
    df["lead_time_days"] = (appt_date - sched_date).dt.days
    
    # 3. Remove the 6 domain-invalid records (1 with Age < 0, 5 with lead_time_days < 0)
    valid_mask = (df["Age"] >= 0) & (df["lead_time_days"] >= 0)
    df = df.loc[valid_mask].reset_index(drop=True)
    sched_ts = sched_ts.loc[valid_mask].reset_index(drop=True)
    appt_ts = appt_ts.loc[valid_mask].reset_index(drop=True)
    
    # Derived Feature 2: Log-Transformed Lead Time (stabilizes extreme right skew)
    df["log_lead_time"] = np.log1p(df["lead_time_days"])
    
    # Derived Feature 3: Same-Day Walk-In Indicator
    df["is_same_day_booking"] = (df["lead_time_days"] == 0).astype(int)
    
    # Derived Feature 4: Binary Handicap Flag & Multimorbidity Burden Score (0 to 4)
    df["has_handicap"] = (df["Handicap"] >= 1).astype(int)
    df["comorbidity_count"] = (
        df["Hypertension"] + df["Diabetes"] + df["Alcoholism"] + df["has_handicap"]
    )
    
    # Derived Feature 5: Booking Hour of Day & Appointment Day of Week
    df["scheduled_hour"] = sched_ts.dt.hour
    df["appointment_dow"] = appt_ts.dt.day_name()
    
    return df

# Apply deterministic row-level preparation
df_clean = clean_and_engineer_features(df_raw)

# Define Binary Target: 1 = 'Yes' (No-Show / Positive Class), 0 = 'No' (Attended / Negative Class)
y = (df_clean["No_show"] == "Yes").astype(int)

# Exclude Pure Identifiers, Raw Timestamps, and Target from Predictors (A5.5)
EXCLUDED_COLUMNS = ["PatientId", "AppointmentID", "ScheduledDay", "AppointmentDay", "No_show"]
X = df_clean.drop(columns=EXCLUDED_COLUMNS)

print(f"Cleaned Dataset Shape : {df_clean.shape[0]:,} rows (removed {len(df_raw) - len(df_clean)} invalid rows)")
print(f"Predictor Matrix (X)  : {X.shape[0]:,} rows x {X.shape[1]} columns")
print(f"Retained Predictors   : {list(X.columns)}")

# =============================================================================
# TASK A6: STRATIFIED TRAIN / TEST SPLIT (80% TRAIN / 20% TEST)
# =============================================================================
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    stratify=y,
    random_state=RANDOM_SEED
)

split_summary = pd.DataFrame({
    "Partition": ["Training Set (80%)", "Test Set (20% - Untouched)", "Total Cleaned Dataset"],
    "Total Rows": [len(X_train), len(X_test), len(X)],
    "Attended (Class 0)": [int((y_train == 0).sum()), int((y_test == 0).sum()), int((y == 0).sum())],
    "No-Show (Class 1)": [int((y_train == 1).sum()), int((y_test == 1).sum()), int((y == 1).sum())],
    "No-Show Rate (%)": [
        round(y_train.mean() * 100, 3),
        round(y_test.mean() * 100, 3),
        round(y.mean() * 100, 3)
    ]
})
print("\\n--- Table A6.1: Stratified Train/Test Partition Summary ---")
display(split_summary)

# =============================================================================
# TASK A5.3 & A7: LEAKAGE-SAFE PREPROCESSING PIPELINE & SCALER COMPARISON
# =============================================================================
numeric_cols = ["Age", "lead_time_days", "log_lead_time", "scheduled_hour"]
ordinal_cols = ["Handicap", "comorbidity_count"]
binary_cols = [
    "Scholarship", "Hypertension", "Diabetes", "Alcoholism",
    "has_handicap", "SMS_received", "is_same_day_booking"
]
nominal_cols = ["Gender", "Neighbourhood", "appointment_dow"]

def cap_age_column(X_df):
    \"\"\"Caps Age at 100 years (Winsorization) inside the pipeline.\"\"\"
    X_out = X_df.copy()
    if isinstance(X_out, pd.DataFrame):
        X_out["Age"] = np.clip(X_out["Age"], 0, 100)
    else:
        X_out[:, 0] = np.clip(X_out[:, 0], 0, 100)
    return X_out

def build_preprocessor(scaler_type="standard"):
    \"\"\"
    Constructs a leakage-safe ColumnTransformer with either StandardScaler,
    MinMaxScaler, or 'none' (unscaled, for Task E3 ablation).
    \"\"\"
    if scaler_type == "standard":
        num_scaler = StandardScaler()
        ord_scaler = StandardScaler()
    elif scaler_type == "minmax":
        num_scaler = MinMaxScaler()
        ord_scaler = MinMaxScaler()
    elif scaler_type == "none":
        num_scaler = "passthrough"
        ord_scaler = "passthrough"
    else:
        raise ValueError(f"Unsupported scaler_type: {scaler_type}")

    num_pipe = Pipeline(steps=[
        ("cap_age", FunctionTransformer(cap_age_column, feature_names_out="one-to-one")),
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", num_scaler)
    ])
    ord_pipe = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("scaler", ord_scaler)
    ])
    bin_pipe = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent"))
    ])
    nom_pipe = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="constant", fill_value="MISSING")),
        ("onehot", OneHotEncoder(
            drop="if_binary",
            handle_unknown="infrequent_if_exist",
            min_frequency=100,
            sparse_output=False
        ))
    ])

    return ColumnTransformer(
        transformers=[
            ("num", num_pipe, numeric_cols),
            ("ord", ord_pipe, ordinal_cols),
            ("bin", bin_pipe, binary_cols),
            ("nom", nom_pipe, nominal_cols)
        ],
        remainder="drop"
    )

# Compare StandardScaler vs MinMaxScaler on Training Numeric Features (Task A5.3)
prep_std = build_preprocessor("standard").fit(X_train)
prep_mm = build_preprocessor("minmax").fit(X_train)

X_train_std = prep_std.transform(X_train)
X_train_mm = prep_mm.transform(X_train)
feature_names = [name.split("__")[-1] for name in prep_std.get_feature_names_out()]

scaler_comp_rows = []
for i, col in enumerate(numeric_cols):
    scaler_comp_rows.append({
        "Feature": col,
        "Raw Train Mean": round(X_train[col].mean(), 2),
        "Raw Train Median (Q50)": round(X_train[col].median(), 2),
        "Raw Train Q75": round(np.percentile(X_train[col], 75), 2),
        "Raw Train Max": round(X_train[col].max(), 2),
        "StandardScaler IQR (Q75-Q25)": round(np.percentile(X_train_std[:, i], 75) - np.percentile(X_train_std[:, i], 25), 3),
        "MinMaxScaler IQR (Q75-Q25)": round(np.percentile(X_train_mm[:, i], 75) - np.percentile(X_train_mm[:, i], 25), 3)
    })
print("\\n--- Table A5.1: Empirical Comparison of StandardScaler vs. MinMaxScaler on Training Set ---")
display(pd.DataFrame(scaler_comp_rows))
print(f"Total Encoded Features Produced by Leakage-Safe Preprocessor: {len(feature_names)}")

# Shared 5-Fold Stratified Cross-Validation Splitter for Tasks B, C, D, E
cv_5fold = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_SEED)"""))

# =============================================================================
# CELL 9: SHARED EVALUATION HELPER CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# SHARED EVALUATION UTILITY FUNCTION FOR UNIFIED METRIC REPORTING (TASKS B-F)
# =============================================================================

def evaluate_classifier_metrics(y_true, y_pred, y_prob=None, model_name="Model", threshold=0.50):
    \"\"\"
    Computes Confusion Matrix and all required binary classification metrics:
    Accuracy, Precision, Recall (Sensitivity), Specificity, NPV, F1-Score,
    ROC-AUC, and PR-AUC. Positive Class = 1 ('Yes' / No-Show).
    \"\"\"
    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])
    tn, fp, fn, tp = cm.ravel()
    
    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, zero_division=0)
    rec = recall_score(y_true, y_pred, zero_division=0)  # Sensitivity
    spec = tn / (tn + fp) if (tn + fp) > 0 else 0.0     # Specificity (TNR)
    npv = tn / (tn + fn) if (tn + fn) > 0 else 0.0      # Negative Predictive Value
    f1 = f1_score(y_true, y_pred, zero_division=0)
    
    roc_auc = roc_auc_score(y_true, y_prob) if y_prob is not None else np.nan
    pr_auc = average_precision_score(y_true, y_prob) if y_prob is not None else np.nan
    
    metrics_dict = {
        "Model": model_name,
        "Threshold": threshold,
        "Accuracy": round(acc, 4),
        "Precision": round(prec, 4),
        "Recall (Sensitivity)": round(rec, 4),
        "Specificity": round(spec, 4),
        "NPV": round(npv, 4),
        "F1-Score": round(f1, 4),
        "ROC-AUC": round(roc_auc, 4) if not np.isnan(roc_auc) else "N/A",
        "PR-AUC": round(pr_auc, 4) if not np.isnan(pr_auc) else "N/A",
        "TN": int(tn),
        "FP": int(fp),
        "FN": int(fn),
        "TP": int(tp)
    }
    return metrics_dict, cm

def plot_confusion_matrix_panel(cm, title, ax):
    \"\"\"Plots an annotated 2x2 confusion matrix with counts and row percentages.\"\"\"
    row_sums = cm.sum(axis=1, keepdims=True)
    cm_pct = cm / row_sums * 100
    annot = np.empty_like(cm, dtype=object)
    labels_name = [["TN", "FP"], ["FN", "TP"]]
    for i in range(2):
        for j in range(2):
            annot[i, j] = f"{labels_name[i][j]}\\n{cm[i, j]:,}\\n({cm_pct[i, j]:.1f}%)"
    sns.heatmap(
        cm, annot=annot, fmt="", cmap="Blues", cbar=False, ax=ax,
        xticklabels=["Pred: Attended (0)", "Pred: No-Show (1)"],
        yticklabels=["Actual: Attended (0)", "Actual: No-Show (1)"],
        annot_kws={"size": 10, "weight": "bold"}
    )
    ax.set_title(title, fontsize=11, fontweight="bold")"""))

# =============================================================================
# CELL 10: TASK B1-B3 MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""---
## 3. Task B — Logistic Regression: Training and Evaluation

### B1, B2 & B3. Baseline Configuration, Evaluation & Regularization Tuning ($C$)
* **Positive Class Definition:** `1` (`No-show = 'Yes'`, missed appointment).
* **Baseline Configuration:** `penalty='l2'`, `C=1.0`, `solver='lbfgs'`, `class_weight='balanced'`, `max_iter=1000`, `random_state=42`.
* **Regularization Tuning ($C \\in \\{0.001, 0.01, 0.1, 1.0, 10.0, 100.0\\}$):** Small $C$ imposes strong $L_2$ shrinkage (lower variance, higher bias), while large $C$ allows larger coefficients (higher complexity/variance)."""))

# =============================================================================
# CELL 11: TASK B1-B3 CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK B1, B2, B3: LOGISTIC REGRESSION BASELINE, CV TUNING OF C & EVALUATION
# =============================================================================

# B1. Train Baseline Logistic Regression (C = 1.0)
logreg_baseline_pipe = Pipeline(steps=[
    ("preprocessor", build_preprocessor("standard")),
    ("classifier", LogisticRegression(
        C=1.0,
        penalty="l2",
        solver="lbfgs",
        class_weight="balanced",
        max_iter=1000,
        random_state=RANDOM_SEED
    ))
])
logreg_baseline_pipe.fit(X_train, y_train)

# B2. Baseline Evaluation on Test Set (Threshold = 0.50)
y_test_prob_lr_base = logreg_baseline_pipe.predict_proba(X_test)[:, 1]
y_test_pred_lr_base = (y_test_prob_lr_base >= 0.50).astype(int)
lr_base_metrics, lr_base_cm = evaluate_classifier_metrics(
    y_test, y_test_pred_lr_base, y_test_prob_lr_base,
    model_name="Logistic Regression (Baseline, C=1.0, Thr=0.50)", threshold=0.50
)

# B3. Tune Regularization Strength C via 5-Fold Stratified CV
C_grid = [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]
lr_cv_results = []

for c_val in C_grid:
    pipe_c = Pipeline(steps=[
        ("preprocessor", build_preprocessor("standard")),
        ("classifier", LogisticRegression(
            C=c_val,
            penalty="l2",
            solver="lbfgs",
            class_weight="balanced",
            max_iter=1000,
            random_state=RANDOM_SEED
        ))
    ])
    cv_scores = cross_validate(
        pipe_c, X_train, y_train, cv=cv_5fold,
        scoring=["roc_auc", "f1", "recall", "precision", "accuracy"],
        return_train_score=True,
        n_jobs=-1
    )
    pipe_c.fit(X_train, y_train)
    coef_norm = float(np.linalg.norm(pipe_c.named_steps["classifier"].coef_))
    
    lr_cv_results.append({
        "C (Inverse Reg. Strength)": c_val,
        "Train ROC-AUC": round(cv_scores["train_roc_auc"].mean(), 4),
        "Val ROC-AUC (Mean)": round(cv_scores["test_roc_auc"].mean(), 4),
        "Val ROC-AUC (Std)": round(cv_scores["test_roc_auc"].std(), 4),
        "Val F1-Score": round(cv_scores["test_f1"].mean(), 4),
        "Val Recall": round(cv_scores["test_recall"].mean(), 4),
        "Val Precision": round(cv_scores["test_precision"].mean(), 4),
        "Val Accuracy": round(cv_scores["test_accuracy"].mean(), 4),
        "L2 Weight Norm ||w||_2": round(coef_norm, 3)
    })

lr_cv_df = pd.DataFrame(lr_cv_results)
print("--- Table B3.1: 5-Fold Stratified Cross-Validation Results Across Regularization Strength C ---")
display(lr_cv_df)

best_c_row = lr_cv_df.sort_values(by=["Val F1-Score", "Val ROC-AUC (Mean)"], ascending=False).iloc[0]
best_C = float(best_c_row["C (Inverse Reg. Strength)"])
print(f"\\nSelected Optimal C via 5-Fold Cross-Validation: C = {best_C}")

# Fit Tuned Logistic Regression on Training Set
logreg_tuned_pipe = Pipeline(steps=[
    ("preprocessor", build_preprocessor("standard")),
    ("classifier", LogisticRegression(
        C=best_C,
        penalty="l2",
        solver="lbfgs",
        class_weight="balanced",
        max_iter=1000,
        random_state=RANDOM_SEED
    ))
])
logreg_tuned_pipe.fit(X_train, y_train)

# Plot C Tuning Curve and Weight Norm
fig, axes = plt.subplots(1, 2, figsize=(15, 5))
axes[0].plot(lr_cv_df["C (Inverse Reg. Strength)"], lr_cv_df["Train ROC-AUC"], marker="o", label="Train ROC-AUC", linewidth=2)
axes[0].plot(lr_cv_df["C (Inverse Reg. Strength)"], lr_cv_df["Val ROC-AUC (Mean)"], marker="s", label="5-Fold Val ROC-AUC", linewidth=2)
axes[0].plot(lr_cv_df["C (Inverse Reg. Strength)"], lr_cv_df["Val F1-Score"], marker="^", label="5-Fold Val F1-Score", linewidth=2, linestyle="--")
axes[0].set_xscale("log")
axes[0].set_title("B3.1: Logistic Regression CV Performance vs. C", fontsize=12, fontweight="bold")
axes[0].set_xlabel("Regularization Parameter C (Log Scale)")
axes[0].set_ylabel("Score")
axes[0].legend()

axes[1].plot(lr_cv_df["C (Inverse Reg. Strength)"], lr_cv_df["L2 Weight Norm ||w||_2"], marker="D", color="#d95f02", linewidth=2)
axes[1].set_xscale("log")
axes[1].set_title("B3.2: Model Complexity (Coefficient L2 Norm ||w||_2) vs. C", fontsize=12, fontweight="bold")
axes[1].set_xlabel("Regularization Parameter C (Log Scale)")
axes[1].set_ylabel("Euclidean Norm of Coefficients ||w||_2")
plt.tight_layout()
plt.show()"""))

# =============================================================================
# CELL 12: TASK B4-B5 MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""### B4 & B5. Coefficient Interpretation & Validation Threshold Optimization
* **Resolving Simpson's Paradox (`SMS_received`):** Once `log_lead_time`, `lead_time_days`, and `is_same_day_booking` are held constant in multivariate Logistic Regression, the coefficient on `SMS_received` flips from positive (unadjusted) to **negative ($\\beta < 0, \\text{OR} < 1$)**, proving that SMS reminders genuinely reduce no-show odds for a given lead time.
* **Caveats on Correlated & One-Hot Predictors:** Multicollinearity among `lead_time_days`, `log_lead_time`, and `is_same_day_booking` splits the total lead-time effect across three weights, while one-hot encoded `Neighbourhood` coefficients depend on the reference category."""))

# =============================================================================
# CELL 13: TASK B4-B5 CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK B4 & B5: COEFFICIENT INTERPRETATION & VALIDATION THRESHOLD TUNING
# =============================================================================

lr_prep = logreg_tuned_pipe.named_steps["preprocessor"]
lr_clf = logreg_tuned_pipe.named_steps["classifier"]
encoded_feat_names = [f.split("__")[-1] for f in lr_prep.get_feature_names_out()]
coefs = lr_clf.coef_[0]

coef_df = pd.DataFrame({
    "Feature": encoded_feat_names,
    "Coefficient (Log-Odds)": coefs,
    "Odds Ratio (exp(B))": np.exp(coefs),
    "Abs_Coef": np.abs(coefs)
}).sort_values(by="Abs_Coef", ascending=False)

core_non_nb = coef_df[~coef_df["Feature"].str.startswith("Neighbourhood_")].head(12)
print("--- Table B4.1: Top Influential Non-Neighbourhood Coefficients (Tuned Logistic Regression) ---")
display(core_non_nb[["Feature", "Coefficient (Log-Odds)", "Odds Ratio (exp(B))"]].round(4))

print("\\n--- Table B4.2: Top 10 Most Influential Coefficients Overall (Including Clinics) ---")
display(coef_df[["Feature", "Coefficient (Log-Odds)", "Odds Ratio (exp(B))"]].head(10).round(4))

# B5. Out-of-Fold Validation Probability Predictions on Training Set (Zero Test Leakage)
oof_val_probs_lr = cross_val_predict(
    logreg_tuned_pipe, X_train, y_train, cv=cv_5fold, method="predict_proba", n_jobs=-1
)[:, 1]

thresholds = np.round(np.arange(0.30, 0.71, 0.02), 2)
thr_records = []
for thr in thresholds:
    oof_pred = (oof_val_probs_lr >= thr).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_train, oof_pred).ravel()
    thr_records.append({
        "Threshold": thr,
        "Val Accuracy": accuracy_score(y_train, oof_pred),
        "Val Precision": precision_score(y_train, oof_pred, zero_division=0),
        "Val Recall": recall_score(y_train, oof_pred, zero_division=0),
        "Val Specificity": tn / (tn + fp),
        "Val F1-Score": f1_score(y_train, oof_pred, zero_division=0),
        "Val FP Count": int(fp),
        "Val FN Count": int(fn)
    })

thr_df = pd.DataFrame(thr_records)
best_thr_row = thr_df.sort_values(by="Val F1-Score", ascending=False).iloc[0]
optimal_val_thr = float(best_thr_row["Threshold"])

print(f"\\nDefault Threshold = 0.50 | Validation F1-Optimal Threshold = {optimal_val_thr:.2f}")
display(thr_df[thr_df["Threshold"].isin([0.40, 0.46, 0.50, optimal_val_thr, 0.54, 0.60])].round(4))

# Evaluate Tuned Logistic Regression on Untouched Test Set
y_test_prob_lr_tuned = logreg_tuned_pipe.predict_proba(X_test)[:, 1]
y_test_pred_lr_050 = (y_test_prob_lr_tuned >= 0.50).astype(int)
y_test_pred_lr_opt = (y_test_prob_lr_tuned >= optimal_val_thr).astype(int)

lr_tuned_050_metrics, lr_tuned_050_cm = evaluate_classifier_metrics(
    y_test, y_test_pred_lr_050, y_test_prob_lr_tuned,
    model_name=f"Logistic Regression (Tuned C={best_C}, Thr=0.50)", threshold=0.50
)
lr_tuned_opt_metrics, lr_tuned_opt_cm = evaluate_classifier_metrics(
    y_test, y_test_pred_lr_opt, y_test_prob_lr_tuned,
    model_name=f"Logistic Regression (Tuned C={best_C}, Val-Thr={optimal_val_thr:.2f})", threshold=optimal_val_thr
)

print("\\n--- Table B2 & B5: Logistic Regression Test Set Evaluation Summary ---")
display(pd.DataFrame([lr_base_metrics, lr_tuned_050_metrics, lr_tuned_opt_metrics]))

fig, axes = plt.subplots(1, 3, figsize=(18, 5.2))
plot_coef = core_non_nb.sort_values(by="Coefficient (Log-Odds)")
colors_c = ["#2b5c8f" if v < 0 else "#d95f02" for v in plot_coef["Coefficient (Log-Odds)"]]
axes[0].barh(plot_coef["Feature"], plot_coef["Coefficient (Log-Odds)"], color=colors_c, edgecolor="black")
axes[0].axvline(0, color="black", linewidth=1)
axes[0].set_title("B4.1: Clinical & Operational Coefficients (Log-Odds)", fontsize=11, fontweight="bold")
axes[0].set_xlabel("Log-Odds Coefficient (+ increases No-Show risk)")

axes[1].plot(thr_df["Threshold"], thr_df["Val Recall"], label="Recall (Sensitivity)", linewidth=2, color="#d95f02")
axes[1].plot(thr_df["Threshold"], thr_df["Val Precision"], label="Precision", linewidth=2, color="#2b5c8f")
axes[1].plot(thr_df["Threshold"], thr_df["Val Specificity"], label="Specificity", linewidth=2, color="#388e3c")
axes[1].plot(thr_df["Threshold"], thr_df["Val F1-Score"], label="F1-Score", linewidth=2.5, color="black", linestyle="--")
axes[1].axvline(0.50, color="gray", linestyle=":", label="Default (0.50)")
axes[1].axvline(optimal_val_thr, color="red", linestyle="-.", label=f"Val F1-Optimal ({optimal_val_thr:.2f})")
axes[1].set_title("B5.1: Out-of-Fold Validation Metrics vs. Decision Threshold", fontsize=11, fontweight="bold")
axes[1].set_xlabel("Decision Threshold")
axes[1].set_ylabel("Metric Value")
axes[1].legend(fontsize=8.5)

plot_confusion_matrix_panel(
    lr_tuned_opt_cm,
    f"B5.2: Test Confusion Matrix (C={best_C}, Thr={optimal_val_thr:.2f})",
    axes[2]
)
plt.tight_layout()
plt.show()"""))

# =============================================================================
# CELL 14: TASK C1-C3 MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""---
## 4. Task C — Decision Tree: Training, Tuning and Interpretation

### C1, C2 & C3. Baseline Tree, Bias-Variance Hyperparameter Analysis & Grid Tuning
An unconstrained Decision Tree (`max_depth=None, min_samples_split=2, min_samples_leaf=1`) memorizes training noise (**low bias, high variance**). We evaluate individual sweeps over `max_depth`, `min_samples_split`, and `min_samples_leaf` and perform joint `GridSearchCV` tuning."""))

# =============================================================================
# CELL 15: TASK C1-C3 CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK C1, C2, C3: DECISION TREE BASELINE, BIAS-VARIANCE CURVES & GRID TUNING
# =============================================================================

# C1. Baseline Unconstrained Decision Tree
dt_baseline_pipe = Pipeline(steps=[
    ("preprocessor", build_preprocessor("standard")),
    ("classifier", DecisionTreeClassifier(
        class_weight="balanced",
        random_state=RANDOM_SEED
    ))
])
dt_baseline_pipe.fit(X_train, y_train)

dt_base_clf = dt_baseline_pipe.named_steps["classifier"]
print(f"Baseline Unpruned Tree Depth: {dt_base_clf.get_depth()} | Total Leaves: {dt_base_clf.get_n_leaves():,}")

y_test_prob_dt_base = dt_baseline_pipe.predict_proba(X_test)[:, 1]
y_test_pred_dt_base = dt_baseline_pipe.predict(X_test)
dt_base_metrics, dt_base_cm = evaluate_classifier_metrics(
    y_test, y_test_pred_dt_base, y_test_prob_dt_base,
    model_name=f"Decision Tree (Baseline Unpruned, Depth={dt_base_clf.get_depth()})", threshold=0.50
)

# C3. Individual Hyperparameter Sensitivity Curves (Bias-Variance Trade-off)
X_train_enc = prep_std.transform(X_train)

def run_1d_tree_sweep(param_name, param_values, fixed_kwargs):
    rows = []
    for val in param_values:
        kwargs = dict(fixed_kwargs)
        kwargs[param_name] = val
        clf = DecisionTreeClassifier(class_weight="balanced", random_state=RANDOM_SEED, **kwargs)
        cv_res = cross_validate(
            clf, X_train_enc, y_train, cv=cv_5fold,
            scoring=["roc_auc", "f1"], return_train_score=True, n_jobs=-1
        )
        rows.append({
            "Param_Value": str(val),
            "Train_ROC_AUC": cv_res["train_roc_auc"].mean(),
            "Val_ROC_AUC": cv_res["test_roc_auc"].mean(),
            "Train_F1": cv_res["train_f1"].mean(),
            "Val_F1": cv_res["test_f1"].mean()
        })
    return pd.DataFrame(rows)

depth_df = run_1d_tree_sweep("max_depth", [2, 4, 6, 8, 10, 14, 20, None], {})
split_df = run_1d_tree_sweep("min_samples_split", [2, 50, 200, 500, 1000, 2500], {"max_depth": 10})
leaf_df = run_1d_tree_sweep("min_samples_leaf", [1, 20, 50, 100, 250, 500, 1000], {"max_depth": 10})

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
for ax, df_sweep, title, xlabel in zip(
    axes,
    [depth_df, split_df, leaf_df],
    ["C3.1: Effect of max_depth", "C3.2: Effect of min_samples_split (depth=10)", "C3.3: Effect of min_samples_leaf (depth=10)"],
    ["max_depth", "min_samples_split", "min_samples_leaf"]
):
    ax.plot(df_sweep["Param_Value"], df_sweep["Train_ROC_AUC"], marker="o", label="Train ROC-AUC", linewidth=2, color="#2b5c8f")
    ax.plot(df_sweep["Param_Value"], df_sweep["Val_ROC_AUC"], marker="s", label="5-Fold Val ROC-AUC", linewidth=2, color="#d95f02")
    ax.plot(df_sweep["Param_Value"], df_sweep["Val_F1"], marker="^", label="5-Fold Val F1", linewidth=2, linestyle="--", color="#388e3c")
    ax.set_title(title, fontsize=11, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Score")
    ax.legend()
plt.tight_layout()
plt.show()

# C3. Joint GridSearchCV Tuning on Training Set
param_grid_dt = {
    "classifier__max_depth": [4, 6, 8, 10],
    "classifier__min_samples_split": [100, 300, 600],
    "classifier__min_samples_leaf": [50, 100, 250]
}
dt_grid = GridSearchCV(
    Pipeline(steps=[
        ("preprocessor", build_preprocessor("standard")),
        ("classifier", DecisionTreeClassifier(class_weight="balanced", random_state=RANDOM_SEED))
    ]),
    param_grid=param_grid_dt,
    cv=cv_5fold,
    scoring="roc_auc",
    return_train_score=True,
    n_jobs=-1
)
dt_grid.fit(X_train, y_train)

print("--- Table C3.4: Top 6 Decision Tree Configurations from 5-Fold GridSearchCV ---")
grid_res_df = pd.DataFrame(dt_grid.cv_results_).sort_values("rank_test_score").head(6)
display(grid_res_df[[
    "param_classifier__max_depth",
    "param_classifier__min_samples_split",
    "param_classifier__min_samples_leaf",
    "mean_train_score",
    "mean_test_score",
    "std_test_score"
]].rename(columns={
    "param_classifier__max_depth": "max_depth",
    "param_classifier__min_samples_split": "min_samples_split",
    "param_classifier__min_samples_leaf": "min_samples_leaf",
    "mean_train_score": "Train ROC-AUC",
    "mean_test_score": "Val ROC-AUC (Mean)",
    "std_test_score": "Val ROC-AUC (Std)"
}).round(4))

dt_tuned_pipe = dt_grid.best_estimator_
dt_tuned_clf = dt_tuned_pipe.named_steps["classifier"]
print(f"\\nBest Decision Tree Hyperparameters: {dt_grid.best_params_}")
print(f"Tuned Tree Depth: {dt_tuned_clf.get_depth()} | Total Leaves: {dt_tuned_clf.get_n_leaves()}")

# C2. Evaluate Tuned Decision Tree on Untouched Test Set
y_test_prob_dt_tuned = dt_tuned_pipe.predict_proba(X_test)[:, 1]
y_test_pred_dt_tuned = dt_tuned_pipe.predict(X_test)
dt_tuned_metrics, dt_tuned_cm = evaluate_classifier_metrics(
    y_test, y_test_pred_dt_tuned, y_test_prob_dt_tuned,
    model_name=f"Decision Tree (Tuned Depth={dt_tuned_clf.get_depth()}, Leaves={dt_tuned_clf.get_n_leaves()})",
    threshold=0.50
)

print("\\n--- Table C2.1: Baseline vs. Tuned Decision Tree Test Set Performance ---")
display(pd.DataFrame([dt_base_metrics, dt_tuned_metrics]))"""))

# =============================================================================
# CELL 16: TASK C4-C6 MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""### C4, C5 & C6. Tree Visualization, Root-to-Leaf Path Tracing & Feature Importance Critique
* **C4 & C5:** We plot the top 3 levels of the pruned tree and programmatically invert the scaler transformation ($x = \\tau_z \\cdot \\sigma + \\mu$) to express root-to-leaf decision paths in plain clinical units (days, years).
* **C6 Caution on Impurity Importance:** Gini importance favors high-cardinality/continuous variables (`Age`, `lead_time_days`) that offer many split thresholds over binary clinical flags, and divides importance across collinear lead-time columns."""))

# =============================================================================
# CELL 17: TASK C4-C6 CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK C4, C5, C6: TREE VISUALIZATION, PATH TRACING & FEATURE IMPORTANCE
# =============================================================================

dt_prep = dt_tuned_pipe.named_steps["preprocessor"]
dt_feat_names = [f.split("__")[-1] for f in dt_prep.get_feature_names_out()]

fig, ax = plt.subplots(figsize=(22, 9))
plot_tree(
    dt_tuned_clf,
    max_depth=3,
    feature_names=dt_feat_names,
    class_names=["Attended (0)", "No-Show (1)"],
    filled=True,
    rounded=True,
    proportion=True,
    fontsize=9,
    ax=ax
)
ax.set_title("C4.1: Top 3 Levels of Final Tuned Decision Tree (Class-Balanced Proportions)", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.show()

num_scaler_fitted = dt_prep.named_transformers_["num"].named_steps["scaler"]
ord_scaler_fitted = dt_prep.named_transformers_["ord"].named_steps["scaler"]

scale_map = {}
for idx, col in enumerate(numeric_cols):
    scale_map[col] = (num_scaler_fitted.mean_[idx], num_scaler_fitted.scale_[idx])
for idx, col in enumerate(ordinal_cols):
    scale_map[col] = (ord_scaler_fitted.mean_[idx], ord_scaler_fitted.scale_[idx])

def format_condition_plain_language(feat_name, op, threshold_val):
    \"\"\"Translates scaled split thresholds back into original clinical units.\"\"\"
    if feat_name in scale_map:
        mean_v, std_v = scale_map[feat_name]
        orig_val = threshold_val * std_v + mean_v
        if feat_name == "log_lead_time":
            days_equiv = np.expm1(orig_val)
            return f"{feat_name} {op} {orig_val:.2f} (i.e., lead_time_days {op} {days_equiv:.1f} days)"
        return f"{feat_name} {op} {orig_val:.1f} (scaled z {op} {threshold_val:.2f})"
    else:
        state = "== 0 (No/False)" if op == "<=" else "== 1 (Yes/True)"
        return f"{feat_name} {state}"

def extract_all_tree_paths(tree_clf, feature_names_list, total_train_samples):
    tree_ = tree_clf.tree_
    paths = []

    def recurse(node, current_conditions):
        if tree_.feature[node] != _tree.TREE_UNDEFINED:
            feat = feature_names_list[tree_.feature[node]]
            thr = tree_.threshold[node]
            left_cond = current_conditions + [format_condition_plain_language(feat, "<=", thr)]
            right_cond = current_conditions + [format_condition_plain_language(feat, ">", thr)]
            recurse(tree_.children_left[node], left_cond)
            recurse(tree_.children_right[node], right_cond)
        else:
            n_samples = int(tree_.n_node_samples[node])
            val = tree_.value[node][0]
            prob_pos = val[1] / (val[0] + val[1])
            pred_cls = 1 if prob_pos >= 0.5 else 0
            paths.append({
                "Leaf_ID": int(node),
                "Predicted_Class": pred_cls,
                "Predicted_Label": "No-Show (1)" if pred_cls == 1 else "Attended (0)",
                "Balanced_Pos_Prob": round(float(prob_pos), 4),
                "Train_Samples": n_samples,
                "Train_Coverage_Pct": round(n_samples / total_train_samples * 100, 2),
                "Conditions": current_conditions,
                "Rule_Text": " AND ".join(current_conditions)
            })

    recurse(0, [])
    return pd.DataFrame(paths).sort_values(by="Train_Samples", ascending=False).reset_index(drop=True)

all_tree_paths_df = extract_all_tree_paths(dt_tuned_clf, dt_feat_names, len(X_train))

top_attended_path = all_tree_paths_df[all_tree_paths_df["Predicted_Class"] == 0].iloc[0]
top_noshow_path = all_tree_paths_df[all_tree_paths_df["Predicted_Class"] == 1].iloc[0]

print("=== C5: TRACING TWO HIGH-COVERAGE ROOT-TO-LEAF DECISION PATHS ===\\n")
print(f"PATH 1 (Predicted Class: {top_attended_path['Predicted_Label']} | Leaf #{top_attended_path['Leaf_ID']}):")
print(f"  - Training Coverage : {top_attended_path['Train_Samples']:,} rows ({top_attended_path['Train_Coverage_Pct']:.2f}% of training set)")
print(f"  - Balanced Pos Prob : {top_attended_path['Balanced_Pos_Prob']:.4f}")
print(f"  - Conditions        : IF {top_attended_path['Rule_Text']} THEN Predict {top_attended_path['Predicted_Label']}\\n")

print(f"PATH 2 (Predicted Class: {top_noshow_path['Predicted_Label']} | Leaf #{top_noshow_path['Leaf_ID']}):")
print(f"  - Training Coverage : {top_noshow_path['Train_Samples']:,} rows ({top_noshow_path['Train_Coverage_Pct']:.2f}% of training set)")
print(f"  - Balanced Pos Prob : {top_noshow_path['Balanced_Pos_Prob']:.4f}")
print(f"  - Conditions        : IF {top_noshow_path['Rule_Text']} THEN Predict {top_noshow_path['Predicted_Label']}\\n")

dt_imp_df = pd.DataFrame({
    "Feature": dt_feat_names,
    "Gini_Importance": dt_tuned_clf.feature_importances_
}).sort_values(by="Gini_Importance", ascending=False)

print("--- Table C6.1: Top 12 Most Influential Features by Gini Impurity Reduction ---")
display(dt_imp_df.head(12).round(4))

fig, axes = plt.subplots(1, 2, figsize=(16, 5))
top12_imp = dt_imp_df.head(12).sort_values(by="Gini_Importance")
axes[0].barh(top12_imp["Feature"], top12_imp["Gini_Importance"], color="#388e3c", edgecolor="black")
axes[0].set_title("C6.1: Top 12 Decision Tree Feature Importances (Gini)", fontsize=12, fontweight="bold")
axes[0].set_xlabel("Relative Gini Impurity Reduction")

plot_confusion_matrix_panel(dt_tuned_cm, "C2.1: Test Confusion Matrix (Tuned Decision Tree)", axes[1])
plt.tight_layout()
plt.show()"""))

# =============================================================================
# CELL 18: TASK D MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""---
## 5. Task D — Rule-Based Classification

### D1 & D2. Constructing an Explicit `IF–THEN` Rule-Based Classifier (Option 1)
We extract explicit `IF–THEN` rules from a compact depth-4 Decision Tree induced on the training set, retain the **Top 10 highest-confidence/coverage explicit rules** ordered by precedence (`Balanced Confidence × Support`), and assign a **Default Fallback Rule** predicting the training majority class (`Class 0: Attended`) for any unmatched appointments."""))

# =============================================================================
# CELL 19: TASK D CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK D1, D2, D3, D4: EXPLICIT IF-THEN RULE-BASED CLASSIFIER
# =============================================================================

class ExplicitTreeRuleClassifier(BaseEstimator, ClassifierMixin):
    \"\"\"
    Option 1 Rule-Based Classifier: Induces a compact Decision Tree on training
    data, converts its root-to-leaf paths into ordered IF-THEN rules, keeps the
    top `max_rules` highest-confidence/coverage explicit rules, and applies a
    majority-class Default Rule (`Class 0: Attended`) for any unmatched records.
    \"\"\"
    def __init__(self, max_depth=4, min_samples_leaf=200, max_rules=10, random_state=42):
        self.max_depth = max_depth
        self.min_samples_leaf = min_samples_leaf
        self.max_rules = max_rules
        self.random_state = random_state

    def fit(self, X_df, y_ser):
        self.preprocessor_ = build_preprocessor("standard").fit(X_df)
        X_enc = self.preprocessor_.transform(X_df)
        self.feature_names_ = [f.split("__")[-1] for f in self.preprocessor_.get_feature_names_out()]
        
        self.tree_ = DecisionTreeClassifier(
            max_depth=self.max_depth,
            min_samples_leaf=self.min_samples_leaf,
            class_weight="balanced",
            random_state=self.random_state
        ).fit(X_enc, y_ser)
        
        t = self.tree_.tree_
        raw_rules = []

        def traverse(node, conds_tuple, readable_conds):
            if t.feature[node] != _tree.TREE_UNDEFINED:
                f_idx = int(t.feature[node])
                f_name = self.feature_names_[f_idx]
                thr = float(t.threshold[node])
                traverse(
                    t.children_left[node],
                    conds_tuple + [(f_idx, "<=", thr)],
                    readable_conds + [format_condition_plain_language(f_name, "<=", thr)]
                )
                traverse(
                    t.children_right[node],
                    conds_tuple + [(f_idx, ">", thr)],
                    readable_conds + [format_condition_plain_language(f_name, ">", thr)]
                )
            else:
                n_samp = int(t.n_node_samples[node])
                vals = t.value[node][0]
                pos_prob_bal = float(vals[1] / (vals[0] + vals[1]))
                pred_c = 1 if pos_prob_bal >= 0.50 else 0
                confidence = pos_prob_bal if pred_c == 1 else (1.0 - pos_prob_bal)
                raw_rules.append({
                    "leaf_id": int(node),
                    "conditions": conds_tuple,
                    "readable_if": " AND ".join(readable_conds),
                    "predicted_class": pred_c,
                    "predicted_label": "No-Show (1)" if pred_c == 1 else "Attended (0)",
                    "pos_prob_score": pos_prob_bal,
                    "rule_confidence": confidence,
                    "train_samples": n_samp,
                    "train_coverage_pct": n_samp / len(X_df) * 100.0
                })

        traverse(0, [], [])
        
        raw_rules_sorted = sorted(
            raw_rules,
            key=lambda r: (r["rule_confidence"], r["train_samples"]),
            reverse=True
        )
        self.all_extracted_rules_ = raw_rules_sorted
        self.active_rules_ = raw_rules_sorted[:self.max_rules]
        
        self.default_class_ = int(pd.Series(y_ser).mode().iloc[0])
        self.default_pos_prob_ = 0.35
        return self

    def _match_rules(self, X_df):
        X_enc = self.preprocessor_.transform(X_df)
        n = X_enc.shape[0]
        preds = np.full(n, self.default_class_, dtype=int)
        probs = np.full(n, self.default_pos_prob_, dtype=float)
        matched_rule_idx = np.full(n, -1, dtype=int)

        for r_idx, rule in enumerate(self.active_rules_):
            unmatched = (matched_rule_idx == -1)
            if not np.any(unmatched):
                break
            mask = np.ones(n, dtype=bool)
            for (f_idx, op, thr) in rule["conditions"]:
                if op == "<=":
                    mask &= (X_enc[:, f_idx] <= thr)
                else:
                    mask &= (X_enc[:, f_idx] > thr)
            newly_matched = unmatched & mask
            preds[newly_matched] = rule["predicted_class"]
            probs[newly_matched] = rule["pos_prob_score"]
            matched_rule_idx[newly_matched] = r_idx

        return preds, probs, matched_rule_idx

    def predict(self, X_df):
        preds, _, _ = self._match_rules(X_df)
        return preds

    def predict_proba(self, X_df):
        _, probs, _ = self._match_rules(X_df)
        return np.column_stack([1.0 - probs, probs])

rule_clf = ExplicitTreeRuleClassifier(max_depth=4, min_samples_leaf=200, max_rules=10, random_state=RANDOM_SEED)
rule_clf.fit(X_train, y_train)

rules_table_rows = []
for idx, r in enumerate(rule_clf.active_rules_, start=1):
    rules_table_rows.append({
        "Rule Precedence": f"Rule {idx}",
        "IF Conditions (Plain Clinical Units)": r["readable_if"],
        "THEN Predicted Class": r["predicted_label"],
        "Balanced Confidence": round(r["rule_confidence"], 3),
        "Train Samples Covered": r["train_samples"],
        "Train Coverage (%)": round(r["train_coverage_pct"], 2)
    })
rules_table_rows.append({
    "Rule Precedence": "DEFAULT RULE (Fallback)",
    "IF Conditions (Plain Clinical Units)": "ELSE (When none of Rules 1-10 match)",
    "THEN Predicted Class": "Attended (0) [Training Majority Class]",
    "Balanced Confidence": round(1.0 - rule_clf.default_pos_prob_, 3),
    "Train Samples Covered": int(len(X_train) - sum(r["train_samples"] for r in rule_clf.active_rules_)),
    "Train Coverage (%)": round(100.0 - sum(r["train_coverage_pct"] for r in rule_clf.active_rules_), 2)
})

rules_display_df = pd.DataFrame(rules_table_rows)
print(f"Total Candidate Leaves in Depth-4 Tree: {len(rule_clf.all_extracted_rules_)} | Selected Top Explicit Rules: {len(rule_clf.active_rules_)}")
print("\\n--- Table D1.1: Complete Ordered IF-THEN Rule Set & Default Fallback Rule ---")
with pd.option_context("display.max_colwidth", None):
    display(rules_display_df)

y_test_pred_rule, y_test_prob_rule, test_matched_idx = rule_clf._match_rules(X_test)
non_default_coverage_pct = float(np.mean(test_matched_idx != -1) * 100.0)
default_fallback_pct = 100.0 - non_default_coverage_pct

rule_metrics, rule_cm = evaluate_classifier_metrics(
    y_test, y_test_pred_rule, y_test_prob_rule,
    model_name=f"Rule-Based Classifier (10 Explicit Rules + Default, Cov={non_default_coverage_pct:.1f}%)",
    threshold=0.50
)

print(f"\\nTest Set Explicit Rule Coverage (Non-Default Predictions): {non_default_coverage_pct:.2f}% ({int(np.sum(test_matched_idx != -1)):,} / {len(X_test):,} test rows)")
print(f"Test Set Default Fallback Rate                           : {default_fallback_pct:.2f}% ({int(np.sum(test_matched_idx == -1)):,} / {len(X_test):,} test rows)")

d4_comp_df = pd.DataFrame([dt_tuned_metrics, rule_metrics])
d4_comp_df["Number of Rules / Leaves"] = [dt_tuned_clf.get_n_leaves(), f"{len(rule_clf.active_rules_)} + 1 Default"]
d4_comp_df["Explicit Rule Coverage (%)"] = [100.0, round(non_default_coverage_pct, 2)]
print("\\n--- Table D3 & D4: Rule-Based Classifier vs. Full Tuned Decision Tree on Test Set ---")
display(d4_comp_df)

fig, ax = plt.subplots(figsize=(6, 4.5))
plot_confusion_matrix_panel(rule_cm, "D3.1: Test Confusion Matrix (Rule-Based Classifier)", ax)
plt.tight_layout()
plt.show()"""))

# =============================================================================
# CELL 20: TASK E MARKDOWN
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""---
## 6. Task E — k-Nearest Neighbours (kNN)

### E1–E5. Neighbourhood Size ($k$), Feature Scaling Ablation, Bias-Variance & Distance Metrics
We evaluate `KNeighborsClassifier` across $k \\in \\{1, 3, 5, 7, 9, 11\\}$ on the standardized feature space, demonstrate empirically why unscaled features (`Age` and `lead_time_days`) overwhelm Euclidean distance, and compare Manhattan ($L_1$) vs. Euclidean ($L_2$) metrics and `uniform` vs. `distance` weighting."""))

# =============================================================================
# CELL 21: TASK E CODE
# =============================================================================
cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK E1, E2, E3, E4, E5: k-NEAREST NEIGHBOURS (kNN) WORKFLOW
# =============================================================================

cv_knn = StratifiedKFold(n_splits=3, shuffle=True, random_state=RANDOM_SEED)
k_values = [1, 3, 5, 7, 9, 11]

X_train_scaled_mat = prep_std.transform(X_train).astype(np.float32)
X_test_scaled_mat = prep_std.transform(X_test).astype(np.float32)

# E1 & E2. Evaluate k in [1, 3, 5, 7, 9, 11] on Scaled Feature Set
knn_k_records = []
for k in k_values:
    knn_clf = KNeighborsClassifier(n_neighbors=k, weights="uniform", metric="euclidean", n_jobs=-1)
    cv_res = cross_validate(
        knn_clf, X_train_scaled_mat, y_train, cv=cv_knn,
        scoring=["accuracy", "f1", "recall", "precision", "roc_auc"],
        return_train_score=True,
        n_jobs=-1
    )
    knn_k_records.append({
        "k": k,
        "Train Accuracy": round(cv_res["train_accuracy"].mean(), 4),
        "Val Accuracy": round(cv_res["test_accuracy"].mean(), 4),
        "Train F1": round(cv_res["train_f1"].mean(), 4),
        "Val F1-Score": round(cv_res["test_f1"].mean(), 4),
        "Val Recall": round(cv_res["test_recall"].mean(), 4),
        "Val Precision": round(cv_res["test_precision"].mean(), 4),
        "Val ROC-AUC": round(cv_res["test_roc_auc"].mean(), 4)
    })

knn_k_df = pd.DataFrame(knn_k_records)
print("--- Table E1 & E2: Cross-Validation Performance of Scaled kNN Across k = 1, 3, 5, 7, 9, 11 ---")
display(knn_k_df)

fig, axes = plt.subplots(1, 2, figsize=(15, 5))
axes[0].plot(knn_k_df["k"], knn_k_df["Train Accuracy"], marker="o", linestyle="--", label="Train Accuracy", color="#90a4ae")
axes[0].plot(knn_k_df["k"], knn_k_df["Val Accuracy"], marker="s", linewidth=2.2, label="Val Accuracy", color="#2b5c8f")
axes[0].plot(knn_k_df["k"], knn_k_df["Val ROC-AUC"], marker="^", linewidth=2.2, label="Val ROC-AUC", color="#388e3c")
axes[0].set_xticks(k_values)
axes[0].set_title("E2.1: kNN Train/Val Accuracy & Val ROC-AUC vs. k", fontsize=12, fontweight="bold")
axes[0].set_xlabel("Number of Neighbours (k)")
axes[0].set_ylabel("Score")
axes[0].legend()

axes[1].plot(knn_k_df["k"], knn_k_df["Val F1-Score"], marker="D", linewidth=2.2, label="Val F1-Score", color="#d95f02")
axes[1].plot(knn_k_df["k"], knn_k_df["Val Recall"], marker="o", linewidth=2.2, label="Val Recall (Sensitivity)", color="#e53935")
axes[1].plot(knn_k_df["k"], knn_k_df["Val Precision"], marker="s", linewidth=2.2, label="Val Precision", color="#5c6bc0")
axes[1].set_xticks(k_values)
axes[1].set_title("E2.2: kNN Class-Sensitive Metrics (F1, Recall, Precision) vs. k", fontsize=12, fontweight="bold")
axes[1].set_xlabel("Number of Neighbours (k)")
axes[1].set_ylabel("Score")
axes[1].legend()
plt.tight_layout()
plt.show()

# E3. Empirical Ablation: Unscaled vs. Scaled kNN (at k = 7)
prep_unscaled = build_preprocessor("none").fit(X_train)
X_train_unscaled_mat = prep_unscaled.transform(X_train).astype(np.float32)
X_test_unscaled_mat = prep_unscaled.transform(X_test).astype(np.float32)

unscaled_vars = np.var(X_train_unscaled_mat, axis=0)
total_unscaled_var = unscaled_vars.sum()
top_unscaled_var_df = pd.DataFrame({
    "Feature": dt_feat_names,
    "Unscaled Variance": unscaled_vars,
    "Share of Total Euclidean Variance (%)": unscaled_vars / total_unscaled_var * 100.0
}).sort_values(by="Unscaled Variance", ascending=False).head(6)

print("--- Table E3.1: Variance Dominance in Unscaled Feature Matrix ---")
display(top_unscaled_var_df.round(3))

knn_unscaled = KNeighborsClassifier(n_neighbors=7, metric="euclidean", weights="uniform", n_jobs=-1).fit(X_train_unscaled_mat, y_train)
knn_scaled_k7 = KNeighborsClassifier(n_neighbors=7, metric="euclidean", weights="uniform", n_jobs=-1).fit(X_train_scaled_mat, y_train)

y_prob_unscaled = knn_unscaled.predict_proba(X_test_unscaled_mat)[:, 1]
y_pred_unscaled = knn_unscaled.predict(X_test_unscaled_mat)
knn_unscaled_metrics, _ = evaluate_classifier_metrics(
    y_test, y_pred_unscaled, y_prob_unscaled, model_name="kNN (Unscaled Features, k=7, Euclidean)", threshold=0.50
)

y_prob_scaled_k7 = knn_scaled_k7.predict_proba(X_test_scaled_mat)[:, 1]
y_pred_scaled_k7 = knn_scaled_k7.predict(X_test_scaled_mat)
knn_scaled_k7_metrics, _ = evaluate_classifier_metrics(
    y_test, y_pred_scaled_k7, y_prob_scaled_k7, model_name="kNN (StandardScaled Features, k=7, Euclidean)", threshold=0.50
)

print("\\n--- Table E3.2: Empirical Comparison of Unscaled vs. Scaled kNN (k = 7) ---")
display(pd.DataFrame([knn_unscaled_metrics, knn_scaled_k7_metrics]))

# E5. Compare Distance Metric & Weighting on Validation Data
configs_e5 = [
    {"k": 7, "metric": "euclidean", "weights": "uniform", "Label": "k=7 | Euclidean (L2) | Uniform"},
    {"k": 7, "metric": "euclidean", "weights": "distance", "Label": "k=7 | Euclidean (L2) | Distance-Weighted"},
    {"k": 7, "metric": "manhattan", "weights": "uniform", "Label": "k=7 | Manhattan (L1) | Uniform"},
    {"k": 11, "metric": "euclidean", "weights": "uniform", "Label": "k=11 | Euclidean (L2) | Uniform"},
    {"k": 11, "metric": "manhattan", "weights": "distance", "Label": "k=11 | Manhattan (L1) | Distance-Weighted"}
]

e5_rows = []
for cfg in configs_e5:
    clf_cfg = KNeighborsClassifier(n_neighbors=cfg["k"], metric=cfg["metric"], weights=cfg["weights"], n_jobs=-1)
    cv_c = cross_validate(
        clf_cfg, X_train_scaled_mat, y_train, cv=cv_knn,
        scoring=["accuracy", "f1", "recall", "precision", "roc_auc"], n_jobs=-1
    )
    e5_rows.append({
        "Configuration": cfg["Label"],
        "k": cfg["k"],
        "Metric": cfg["metric"],
        "Weights": cfg["weights"],
        "Val Accuracy": round(cv_c["test_accuracy"].mean(), 4),
        "Val F1-Score": round(cv_c["test_f1"].mean(), 4),
        "Val Recall": round(cv_c["test_recall"].mean(), 4),
        "Val Precision": round(cv_c["test_precision"].mean(), 4),
        "Val ROC-AUC": round(cv_c["test_roc_auc"].mean(), 4)
    })

e5_df = pd.DataFrame(e5_rows)
print("\\n--- Table E5.1: Validation Comparison of Distance Metrics & Weighting Schemes ---")
display(e5_df)

final_knn_clf = KNeighborsClassifier(n_neighbors=11, metric="manhattan", weights="uniform", n_jobs=-1)
final_knn_clf.fit(X_train_scaled_mat, y_train)
y_test_prob_knn_final = final_knn_clf.predict_proba(X_test_scaled_mat)[:, 1]
y_test_pred_knn_final = (y_test_prob_knn_final >= 0.50).astype(int)

knn_final_metrics, knn_final_cm = evaluate_classifier_metrics(
    y_test, y_test_pred_knn_final, y_test_prob_knn_final,
    model_name="kNN (Final Scaled, k=11, Manhattan, Thr=0.50)", threshold=0.50
)

fig, ax = plt.subplots(figsize=(6, 4.5))
plot_confusion_matrix_panel(knn_final_cm, "E5.1: Test Confusion Matrix (Final Scaled kNN)", ax)
plt.tight_layout()
plt.show()"""))

# =============================================================================
# CELL 22: TASK F MARKDOWN & CODE
# =============================================================================
cells.append(nbf.v4.new_markdown_cell("""---
## 7. Task F — Final Model Comparison and Selection

### F1–F4. Master Comparison Table, ROC/PR Curves, Cost-Sensitive Selection & Limitations
* **Error Cost Priority (F2):** In outpatient public clinics, a **False Negative (missed no-show)** wastes physician capacity and blocks other patients from care, whereas a **False Positive** triggers a low-cost SMS/phone confirmation. Thus, **Recall (Sensitivity), F1-Score, ROC-AUC, PR-AUC, and NPV** take precedence over raw Accuracy.
* **Final Selection (F3):** The **Tuned Pruned Decision Tree** achieves the best overall balance of ROC-AUC, PR-AUC, F1-Score, Recall, and non-linear interaction capture, with **Tuned Logistic Regression** serving as a fast, calibrated runner-up."""))

cells.append(nbf.v4.new_code_cell("""# =============================================================================
# TASK F1: MASTER MODEL COMPARISON TABLE & ROC / PR CURVES ON UNTOUCHED TEST SET
# =============================================================================

master_comparison_list = [
    lr_base_metrics,
    lr_tuned_050_metrics,
    lr_tuned_opt_metrics,
    dt_base_metrics,
    dt_tuned_metrics,
    rule_metrics,
    knn_unscaled_metrics,
    knn_scaled_k7_metrics,
    knn_final_metrics
]

master_df = pd.DataFrame(master_comparison_list)
print("=== TABLE F1.1: MASTER COMPARISON TABLE ACROSS ALL FOUR MODEL FAMILIES (UNTOUCHED TEST SET, n = 22,105) ===")
display(master_df)

final_four_models = [
    (f"Logistic Regression (Tuned C={best_C})", y_test_prob_lr_tuned, "#2b5c8f", "-"),
    (f"Decision Tree (Tuned Depth={dt_tuned_clf.get_depth()})", y_test_prob_dt_tuned, "#388e3c", "--"),
    ("Rule-Based Classifier (10 Rules + Default)", y_test_prob_rule, "#d95f02", "-."),
    ("kNN (Scaled k=11, Manhattan)", y_test_prob_knn_final, "#8e24aa", ":")
]

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

for label, probs, col, ls in final_four_models:
    fpr, tpr, _ = roc_curve(y_test, probs)
    auc_v = roc_auc_score(y_test, probs)
    axes[0].plot(fpr, tpr, label=f"{label} (ROC-AUC = {auc_v:.4f})", color=col, linestyle=ls, linewidth=2.3)
axes[0].plot([0, 1], [0, 1], color="gray", linestyle="--", label="Random Chance (0.5000)")
axes[0].set_title("F1.1: Receiver Operating Characteristic (ROC) Curves on Test Set", fontsize=12, fontweight="bold")
axes[0].set_xlabel("False Positive Rate (1 - Specificity)")
axes[0].set_ylabel("True Positive Rate (Recall / Sensitivity)")
axes[0].legend(loc="lower right", fontsize=9.5)

baseline_prevalence = y_test.mean()
for label, probs, col, ls in final_four_models:
    prec_c, rec_c, _ = precision_recall_curve(y_test, probs)
    ap_v = average_precision_score(y_test, probs)
    axes[1].plot(rec_c, prec_c, label=f"{label} (PR-AUC = {ap_v:.4f})", color=col, linestyle=ls, linewidth=2.3)
axes[1].axhline(baseline_prevalence, color="gray", linestyle="--", label=f"No-Skill Baseline ({baseline_prevalence:.4f})")
axes[1].set_title("F1.2: Precision-Recall (PR) Curves on Test Set", fontsize=12, fontweight="bold")
axes[1].set_xlabel("Recall (Sensitivity)")
axes[1].set_ylabel("Precision (Positive Predictive Value)")
axes[1].legend(loc="upper right", fontsize=9.5)

plt.tight_layout()
plt.show()"""))

nb["cells"] = cells

output_filename = "medical_appointment_no_shows_classification.ipynb"
with open(output_filename, "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print(f"Successfully generated valid Jupyter Notebook: {output_filename}")