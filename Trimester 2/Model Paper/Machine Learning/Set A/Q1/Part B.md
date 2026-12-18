## Q.1.2 In a dataset shaped like two concentric circles. Which clustering method should be used to identify natural clusters? Justify your answer. [5 Marks]

> **Callout:** Best choice: **DBSCAN** (Density-Based Spatial Clustering of Applications with Noise).

### Answer

- Use **DBSCAN** to find the two natural clusters: the **inner circle** and the **outer circle**.
- DBSCAN is a **density-based** clustering method.
- It groups points that are **close together and connected by density**.
- It does **not** assume clusters are round or spherical.
- It can find **arbitrary-shaped clusters**, such as rings/circles.
- It can also mark isolated points as **noise**.

> **Callout:** DBSCAN works well here because the clusters are **ring-shaped**, not round blobs.

### Why DBSCAN is suitable

- The two concentric circles are **not separated by a straight line**.
- The clusters are **non-convex** and **ring-shaped**.
- **K-means** would fail because it assumes clusters are round and uses centroids.
- K-means would likely **split the rings incorrectly**.
- DBSCAN follows **density connections**, so it can trace each ring as one cluster.

### Simple justification

- Choose **eps** small enough to avoid joining the two rings.
- Choose **eps** large enough to connect points along the same ring.
- Choose **minPts** to define a dense region.
- Then DBSCAN can label:
  - **Cluster 1:** inner circle
  - **Cluster 2:** outer circle
  - **Noise:** any isolated points

> **Callout:** Main point: **DBSCAN is best because it finds clusters by density and can handle ring-shaped clusters; K-means cannot.**

### Alternative

- **Spectral clustering** can also work well for concentric circles.
- But for this question, **DBSCAN is the simplest and most direct answer**.

> **Callout:** Final answer: **Use DBSCAN, because it detects non-spherical, density-connected clusters like two concentric circles.**
