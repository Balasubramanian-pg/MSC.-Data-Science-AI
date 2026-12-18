## 4 (a) A city authority analyses the locations of public-transport service requests to identify geographic hotspots and isolated requests. The number and shape of the hotspots are not known beforehand.

### (i) Explain how DBSCAN identifies dense clusters. Define core, border and noise points in your answer. [4 Marks]

> **Callout:** DBSCAN = **Density-Based Spatial Clustering of Applications with Noise**.  
> It finds clusters by looking for **dense regions** of points.

### How DBSCAN identifies dense clusters

- DBSCAN does **not** need the number of clusters in advance.
- It uses two parameters: **Eps (ε)** and **MinPts**.
- For each point, it counts how many other points lie within distance **Eps**.
- If enough points are nearby, the point is **dense**.
- DBSCAN grows clusters by **connecting dense points**.
- It can find clusters of **any shape** — not just round blobs.
- It can also mark isolated points as **noise**.

> **Callout:** DBSCAN = “find dense areas, connect them, and flag lonely points as noise.”

### Core point

- A point is a **core point** if it has **at least MinPts** points within distance **Eps** (including itself).
- Core points are the **heart of a cluster**.
- They are in **dense regions**.
- Example: a busy bus stop with many requests nearby.

> **Callout:** Core point = **dense enough** (≥ MinPts neighbors within Eps).

### Border point

- A border point is **not a core point**.
- But it lies **within Eps of a core point**.
- It is on the **edge of a cluster**.
- It has **fewer than MinPts** neighbors within Eps.
- Example: a request near a busy hotspot but not in the densest area.

> **Callout:** Border point = **not dense itself, but close to a dense point**.

### Noise point

- A noise point is **neither a core point nor a border point**.
- It is **not within Eps of any core point**.
- It is an **isolated point**.
- Example: a single request in a remote area far from any hotspot.

> **Callout:** Noise point = **isolated, not part of any cluster**.

### Simple summary table

| Point type | Dense itself? | Near a core point? | Part of cluster? |
|---|---|---|---|
| Core | Yes (≥ MinPts) | — | Yes |
| Border | No | Yes | Yes |
| Noise | No | No | No |

> **Callout:** Final answer: DBSCAN finds clusters by connecting core points and their border points, and treats isolated points as noise.

---

### (ii) Describe the roles of Eps and MinPts. Explain how an excessively large Eps value could affect the clustering result. [3 Marks]

> **Callout:** **Eps = how far to look**. **MinPts = how many neighbors count as dense**.

### Role of Eps (ε)

- **Eps** is the **radius** around a point.
- It defines the **neighborhood** of a point.
- Two points are considered “near” if their distance ≤ Eps.
- **Small Eps**: fewer points in neighborhood → more noise, smaller clusters.
- **Large Eps**: more points in neighborhood → larger clusters, fewer noise points.

> **Callout:** Eps controls **how close points must be** to be neighbors.

### Role of MinPts

- **MinPts** is the **minimum number of points** required in the Eps-neighborhood.
- It decides whether a point is a **core point**.
- **Small MinPts**: more points become core → more clusters, less noise.
- **Large MinPts**: fewer points become core → more noise, fewer clusters.

> **Callout:** MinPts controls **how many neighbors are needed to call a region dense**.

### Effect of excessively large Eps

- If **Eps is too large**:
  - Neighborhoods become **too wide**.
  - Separate clusters may be **merged into one**.
  - Noise points may be **absorbed into clusters**.
  - The algorithm may find **too few clusters**.
  - It may **lose the natural hotspot structure**.
  - It may even put **all points into one big cluster**.

> **Callout:** Too-large Eps = **clusters merge together, noise disappears, structure is lost**.

### Final answer

> **Callout:** Eps sets the **neighborhood radius**; MinPts sets the **density threshold**. If Eps is too large, distinct hotspots merge and noise is absorbed, producing too few or one giant cluster.

---

### (iii) A second dataset contains several million records arriving continuously. Explain how BIRCH's Clustering Feature (CF) entries and CF tree can help summarise data and support efficient clustering. [3 Marks]

> **Callout:** BIRCH = **Balanced Iterative Reducing and Clustering using Hierarchies**.  
> It **summarises** huge data into small CF entries so clustering is **fast**.

### What is a Clustering Feature (CF) entry?

- A **CF entry** is a **compact summary** of a group of points.
- It stores only **three values**:
  - **N** = number of points
  - **LS** = linear sum of points
  - **SS** = sum of squared points
- These three values summarise a cluster **without storing every point**.
- This makes BIRCH **memory-efficient** for millions of records.

> **Callout:** CF entry = **(N, LS, SS)** — a tiny summary of many points.

### What is a CF tree?

- A **CF tree** is a **balanced tree** of CF entries.
- Each node stores **CF summaries** of its child clusters.
- Leaf nodes store **sub-clusters** (fine summaries).
- Internal nodes store summaries of larger groups.
- The tree is built **incrementally** as data arrives.

> **Callout:** CF tree = **hierarchical summary** of the data, built as data streams in.

### How BIRCH helps with continuous data

- **Incremental**: new records are inserted into the CF tree **one by one**.
- **Efficient**: it does **not** keep all raw points in memory.
- **Scalable**: handles **millions of records**.
- **Two-phase**:
  1. Build a **CF tree** to summarise data.
  2. Apply a clustering algorithm (e.g., K-means) to the **CF entries**.
- **Reduces I/O and memory** costs.
- Supports **online/streaming** clustering.

> **Callout:** BIRCH = summarise first with CF tree, then cluster the summaries. Fast and memory-friendly.

### Simple example

- Suppose 1 million requests arrive.
- BIRCH groups nearby requests into **sub-clusters** and stores each as a **CF entry**.
- The CF tree may have only a few thousand entries.
- Clustering is then done on those **few thousand summaries**, not on 1 million raw points.

> **Callout:** Final answer: BIRCH uses **CF entries (N, LS, SS)** and a **CF tree** to summarise millions of records into compact summaries, enabling **fast, memory-efficient, incremental clustering** suitable for continuously arriving data.
