## Q.2.1 Is feature scaling relevant for the kNN classification algorithm? Justify your answer.

> **Callout:** **Yes — feature scaling is very relevant for kNN.** In most cases, it is **necessary**.

### Answer

- **kNN = k-Nearest Neighbors.**
- kNN classifies a point by looking at the **nearest training points**.
- “Nearest” is usually measured by **distance**, such as **Euclidean distance**.
- Distance is calculated using **all features**.
- If features have **very different scales**, the larger-scale feature will **dominate** the distance.
- Feature scaling puts features on a **similar scale** so each feature contributes fairly.

> **Callout:** kNN is a **distance-based algorithm**, so feature scaling directly affects which neighbors are chosen.

### Simple example

- Suppose we use two features:
  - **Age**: range 20–60
  - **Income**: range 20,000–200,000
- Without scaling, **income** will almost completely decide the distance.
- **Age** will have very little effect.
- After scaling, both **age and income** matter properly.

> **Callout:** Without scaling, kNN may find the **wrong neighbors** and give **wrong predictions**.

### Why scaling matters

- kNN has **no training phase** that learns feature importance.
- It relies directly on **distance calculations**.
- Features with **large numerical ranges** can overpower small-range features.
- Scaling methods include:
  - **Min-Max scaling**
  - **Standardization (z-score)**
  - **Normalization**

> **Callout:** Scaling does **not change the data meaning**; it only makes the distance comparison **fair**.

### When scaling may matter less

- If all features are already on the **same scale and unit**, scaling is less critical.
- But in general, for kNN, **scaling is recommended**.

> **Callout:** Final answer: **Yes, feature scaling is relevant and usually essential for kNN because kNN depends on distance, and unscaled features can dominate the distance calculation.**
