## 2 (b) A video-streaming platform wants to predict whether a user will select a newly released film. It uses K-Nearest Neighbours (KNN) with features such as watch-time history, number of genres viewed, average rating given and days since last visit.

### (i) Describe how KNN predicts the class of a new user and explain how the value of k affects the result. [3 Marks]

> **Callout:** KNN predicts by looking at the **k most similar users** and taking a **majority vote**.

### How KNN predicts

- KNN stores the **training examples**.
- For a **new user**, it calculates the **distance** to all training users.
- Distance is based on features such as:
  - watch-time history
  - number of genres viewed
  - average rating given
  - days since last visit
- It finds the **k nearest users**.
- It looks at their labels: **Selected** or **Not Selected**.
- It predicts the class with the **most votes** among those k users.

> **Callout:** KNN = “show me the k most similar users, then take a vote.”

### How k affects the result

- **Small k**:
  - The model looks at only a few neighbors.
  - It is **sensitive to noise and outliers**.
  - It can **overfit**.
- **Large k**:
  - The model looks at many neighbors.
  - It becomes **smoother and more stable**.
  - It can **underfit** and ignore local patterns.
- **k = 1**: prediction follows one nearest user — very sensitive.
- **k too large**: prediction becomes too general.

> **Callout:** Small k = **noisy / overfit**. Large k = **too smooth / underfit**. Choose k using validation or cross-validation.

---

### (ii) Explain why feature scaling is important for this model. Name a suitable scaling method and briefly describe how it works. [3 Marks]

> **Callout:** KNN uses **distance**, so features must be on a **similar scale**.

### Why scaling is important

- The features have **very different ranges**:
  - watch-time history: maybe **hours**
  - number of genres viewed: maybe **0–20**
  - average rating: maybe **1–5**
  - days since last visit: maybe **0–365**
- Without scaling, a feature with a **large range** can dominate the distance.
- Example: “days since last visit” may overpower “average rating.”
- Then the nearest neighbors may be chosen **incorrectly**.
- Scaling makes each feature contribute **fairly**.

> **Callout:** Without scaling, KNN may find the **wrong neighbors** and make **wrong predictions**.

### Suitable scaling method: Standardization (z-score)

- **Standardization** transforms each feature to have:
  - **mean = 0**
  - **standard deviation = 1**
- Formula:  
  **z = (x − mean) / standard deviation**
- It is suitable for KNN because it puts features on a **common scale**.
- **Important:** calculate mean and standard deviation on the **training set only**, then apply to test data.

> **Callout:** Use **Standardization (z-score)**. Fit it on training data only to avoid **data leakage**.

---

### (iii) Compare bagging and boosting with respect to how multiple models are trained and combined. Give one reason an ensemble may outperform a single model. [4 Marks]

> **Callout:** Bagging = **parallel, independent models**.  
> Boosting = **sequential, error-focused models**.

### Bagging

- **Bootstrap aggregating**.
- Creates **multiple training samples** by sampling with replacement.
- Trains models **independently and in parallel**.
- Each model sees a different bootstrap sample.
- Combines predictions by:
  - **voting** for classification
  - **averaging** for regression
- Main goal: **reduce variance**.
- Example: **Random Forest**.

> **Callout:** Bagging = train many models **side by side**, then **vote/average**.

### Boosting

- Trains models **one after another**.
- Each new model focuses on the **errors of previous models**.
- Misclassified examples get **more weight**.
- Models are combined with **weighted voting/averaging**.
- Main goal: **reduce bias**, and often variance too.
- Can be sensitive to noise and overfitting if not tuned.
- Example: **AdaBoost, Gradient Boosting**.

> **Callout:** Boosting = train models **one by one**, each learns from previous mistakes.

### Comparison table

| Point | Bagging | Boosting |
|---|---|---|
| Training | Parallel and independent | Sequential |
| Data focus | Bootstrap samples | Hard/error examples |
| Combining | Voting/averaging | Weighted voting/averaging |
| Main effect | Reduces variance | Reduces bias |
| Risk | Less overfitting | Can overfit noisy data |

### Why an ensemble may outperform a single model

- Multiple models make **different errors**.
- Combining them **cancels out some errors**.
- This improves **accuracy and stability**.
- Bagging reduces **variance**.
- Boosting reduces **bias**.
- Ensembles are often more **robust** than one model.

> **Callout:** Final answer: **Bagging trains independent models in parallel and combines by voting/averaging; boosting trains models sequentially and focuses on previous errors. Ensembles often outperform a single model because combining diverse models reduces errors and improves stability.**
