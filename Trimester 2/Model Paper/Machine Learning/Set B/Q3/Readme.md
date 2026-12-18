## 3 (b) A music platform has information about listeners' average listening duration, number of artists played, skip rate and playlist diversity. It wants to discover listener segments without pre-existing segment labels.

### (i) Explain why clustering is suitable for this objective and how it differs from supervised classification. [3 Marks]

> **Callout:** The goal is to **discover groups without labels**, so this is **unsupervised clustering**.

### Why clustering is suitable

- The platform wants to **discover listener segments**.
- There are **no pre-existing segment labels**.
- Clustering groups listeners who are **similar to each other**.
- It does not need a known target variable.
- The features used are:
  - average listening duration
  - number of artists played
  - skip rate
  - playlist diversity
- Similar listeners are placed in the **same cluster**.
- Different listeners are placed in **different clusters**.

> **Callout:** Clustering is suitable because it finds **natural groups** in data without needing answers.

### How it differs from supervised classification

| Point | Clustering | Supervised classification |
|---|---|---|
| Labels | No labels | Uses labelled data |
| Goal | Find natural groups | Predict a known class |
| Learning type | Unsupervised | Supervised |
| Example | Discover listener segments | Predict “will user skip song?” |
| Output | Clusters | Class labels |

> **Callout:** Classification predicts a **known label**; clustering discovers **unknown groups**.

---

### (ii) Describe the assignment and centroid-update steps in K-means. Explain what the algorithm attempts to minimise and why the choice of K matters. [4 Marks]

> **Callout:** K-means repeats two steps: **assign points to centroids**, then **update centroids**.

### K-means steps

#### 1. Initialisation

- Choose **K** clusters.
- Pick **K initial centroids**.
- Centroids can be chosen randomly or by a method such as k-means++.

#### 2. Assignment step

- For each listener, calculate the **distance to each centroid**.
- Assign the listener to the **nearest centroid**.
- This forms **K clusters**.

> **Callout:** Assignment step = **each point joins its closest centroid**.

#### 3. Centroid-update step

- For each cluster, calculate the **mean of all points** in that cluster.
- This mean becomes the **new centroid**.
- Repeat assignment and update steps until:
  - centroids do not change much, or
  - assignments do not change, or
  - maximum iterations are reached.

> **Callout:** Centroid-update step = **move each centroid to the average of its cluster**.

### What K-means minimises

- K-means tries to minimise the **within-cluster sum of squares (WCSS)**.
- Also called **inertia** or **SSE**.
- It measures how close points are to their own centroid.
- Formula:  
  **WCSS = Σ distance(point, centroid)²**
- Lower WCSS means **tighter clusters**.

> **Callout:** K-means minimises **total distance from points to their cluster centroids**.

### Why the choice of K matters

- **K = number of clusters**.
- If **K is too small**:
  - Different natural groups may be **merged**.
  - Clusters are too broad.
- If **K is too large**:
  - Natural groups may be **split unnecessarily**.
  - Clusters may be too small and less useful.
- K must be chosen carefully.
- Common methods:
  - **Elbow method**
  - **Silhouette score**
  - domain knowledge

> **Callout:** Choosing K changes the entire clustering result. Use the **elbow method** or **silhouette score** to help select K.

---

### (iii) Explain how a dendrogram is used in agglomerative Hierarchical Clustering and state one situation in which it may be more informative than K-means. [3 Marks]

> **Callout:** A dendrogram is a **tree diagram** showing how clusters are merged.

### How a dendrogram is used

- Agglomerative clustering is **bottom-up**.
- Each listener starts as a **separate cluster**.
- The closest clusters are **merged step by step**.
- A dendrogram shows these merges as a **tree**.
- The **height** of a merge shows the **distance** between merged clusters.
- To get a chosen number of clusters, **cut the dendrogram at a horizontal line**.
- Each branch below the cut becomes a cluster.

> **Callout:** Dendrogram = **picture of the merge history**. Cut it to choose clusters.

### Example

- Cut the dendrogram at a low height → **many clusters**.
- Cut at a high height → **few clusters**.
- The tree shows which listeners join together **early** and which join **late**.

### When it may be more informative than K-means

- When the **number of clusters K is unknown**.
- A dendrogram lets you **inspect different cluster counts** without rerunning the algorithm.
- It shows the **hierarchical relationships** between segments.
- It can reveal **nested sub-segments** inside larger segments.
- It may be more informative when the platform wants to understand **how segments relate**, not just get one final grouping.

> **Callout:** Hierarchical clustering is more informative when you need a **hierarchy or want to compare different K values** using one dendrogram.

### Final answer

> **Callout:** Clustering is suitable because there are no labels and the goal is to discover listener segments. K-means assigns points to nearest centroids and updates centroids to cluster means, minimising WCSS; K must be chosen carefully. A dendrogram shows agglomerative merge history and is more informative when K is unknown or when nested segment relationships matter.
