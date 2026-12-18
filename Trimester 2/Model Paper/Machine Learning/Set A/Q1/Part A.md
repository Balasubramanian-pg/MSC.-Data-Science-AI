## Q.1.1 Difference between “Agglomerative” and “Divisive” clustering

> **Callout:** Both are types of **hierarchical clustering**.  
> **Agglomerative = bottom-up** (start small, merge).  
> **Divisive = top-down** (start big, split).

### Agglomerative clustering

- **Starts with each data point as its own cluster.**
- **Repeatedly merges** the two closest/most similar clusters.
- Continues until all points are in one cluster, or until a chosen number of clusters is reached.
- It is a **bottom-up** method.
- **Example:** A school starts with each student alone. It groups students who are most similar into pairs, then small groups, then classes.
- **Simple example:** Cities on a map: start with each city separate, then merge nearby cities into regions.

> **Callout:** Agglomerative = “**join together**.”  
> Start many → end few.

### Divisive clustering

- **Starts with all data points in one big cluster.**
- **Repeatedly splits** the cluster into smaller clusters.
- Continues until each point is alone, or until a chosen number of clusters is reached.
- It is a **top-down** method.
- **Example:** A company starts as one big group. It splits into departments, then teams, then individual employees.
- **Simple example:** A country starts as one region, then is split into states, then districts.

> **Callout:** Divisive = “**divide apart**.”  
> Start one → end many.

### Quick comparison

| Point | Agglomerative | Divisive |
|---|---|---|
| Direction | Bottom-up | Top-down |
| Start | Each point = own cluster | All points = one cluster |
| Main action | Merge clusters | Split clusters |
| Example | Students grouped into classes | Company split into teams |
| Simple memory | “Join” | “Divide” |

> **Callout:** Main difference: **Agglomerative builds clusters by merging; Divisive builds clusters by splitting.**
