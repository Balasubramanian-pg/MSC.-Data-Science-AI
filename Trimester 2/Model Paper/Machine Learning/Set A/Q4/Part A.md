## Q.4 Cluster the following data points (0, 4, 5, 20, 25, 39, 43, and 44) using hierarchical agglomerative clustering with:

i. Single Linkage (Min)  
ii. Complete Linkage (Max)  
iii. Avg Link  

Show the proximity matrix, calculations to merge clusters at each step and dendrogram. [10 Marks]

> **Callout:** These are **1D points**, so distance = **absolute difference**:  
> **d(x, y) = |x − y|**

> **Callout:** Tie-breaking rule used here: when two merges have the same distance, choose the **leftmost pair** in the current cluster list. Ties are noted.

Labels used:

- **45 = {4, 5}**
- **4344 = {43, 44}**
- **045 = {0, 4, 5}**
- **394344 = {39, 43, 44}**
- **2025 = {20, 25}**
- **0452025 = {0, 4, 5, 20, 25}**

---

# Initial proximity matrix

This matrix is the same for all three linkage methods.

```text
       0   4   5  20  25  39  43  44
0      -   4   5  20  25  39  43  44
4      4   -   1  16  21  35  39  40
5      5   1   -  15  20  34  38  39
20    20  16  15   -   5  19  23  24
25    25  21  20   5   -  14  18  19
39    39  35  34  19  14   -   4   5
43    43  39  38  23  18   4   -   1
44    44  40  39  24  19   5   1   -
```

> **Callout:** Smallest distance in the initial matrix is **1**:  
> **(4,5)** and **(43,44)** both have distance 1.

---

# i. Single Linkage (Min)

> **Callout:** Single linkage distance between two clusters = **minimum pairwise distance**.

## Merge calculations

| Step | Merge | Calculation | Height |
|---:|---|---|---:|
| 1 | {4} + {5} | min(|4−5|) = 1 | **1** |
| 2 | {43} + {44} | min(|43−44|) = 1 | **1** |
| 3 | {0} + {4,5} | min(|0−4|, |0−5|) = min(4,5) = 4 | **4** |
| 4 | {39} + {43,44} | min(|39−43|, |39−44|) = min(4,5) = 4 | **4** |
| 5 | {20} + {25} | min(|20−25|) = 5 | **5** |
| 6 | {20,25} + {39,43,44} | min(19,23,24,14,18,19) = 14 | **14** |
| 7 | {0,4,5} + {20,25,39,43,44} | min(15,20,34, …) = 15 | **15** |

> **Callout:** At height 4, there is a tie:  
> {0}+{4,5} and {39}+{43,44}. We merge {0}+{4,5} first.

## Proximity matrices after each merge

### After merging {4,5}

```text
          0  45  20  25  39  43  44
0         -   4  20  25  39  43  44
45        4   -  15  20  34  38  39
20       20  15   -   5  19  23  24
25       25  20   5   -  14  18  19
39       39  34  19  14   -   4   5
43       43  38  23  18   4   -   1
44       44  39  24  19   5   1   -
```

### After merging {43,44}

```text
          0  45  20  25  39 4344
0         -   4  20  25  39   43
45        4   -  15  20  34   38
20       20  15   -   5  19   23
25       25  20   5   -  14   18
39       39  34  19  14   -    4
4344     43  38  23  18   4    -
```

### After merging {0,4,5}

```text
         045  20  25  39 4344
045        -  15  20  34   38
20        15   -   5  19   23
25        20   5   -  14   18
39        34  19  14   -    4
4344      38  23  18   4    -
```

### After merging {39,43,44}

```text
         045  20  25 394344
045        -  15  20     34
20        15   -   5     19
25        20   5   -     14
394344    34  19  14      -
```

### After merging {20,25}

```text
         045 2025 394344
045        -   15     34
2025      15    -     14
394344    34   14      -
```

### After merging {20,25} with {39,43,44}

```text
         045 2025394344
045        -         15
2025394344 15         -
```

## Single-linkage dendrogram

```text
(4,5) at 1
(43,44) at 1
(0,(4,5)) at 4
(39,(43,44)) at 4
(20,25) at 5
((20,25),(39,(43,44))) at 14
((0,(4,5)),((20,25),(39,(43,44)))) at 15
```

> **Callout:** Single linkage tends to form **long chains** because it uses the **closest pair** between clusters.

---

# ii. Complete Linkage (Max)

> **Callout:** Complete linkage distance between two clusters = **maximum pairwise distance**.

## Merge calculations

| Step | Merge | Calculation | Height |
|---:|---|---|---:|
| 1 | {4} + {5} | max(|4−5|) = 1 | **1** |
| 2 | {43} + {44} | max(|43−44|) = 1 | **1** |
| 3 | {0} + {4,5} | max(4,5) = 5 | **5** |
| 4 | {20} + {25} | max(|20−25|) = 5 | **5** |
| 5 | {39} + {43,44} | max(4,5) = 5 | **5** |
| 6 | {20,25} + {39,43,44} | max(19,23,24,14,18,19) = 24 | **24** |
| 7 | {0,4,5} + {20,25,39,43,44} | max(25,44, …) = 44 | **44** |

> **Callout:** At height 5 there are three ties:  
> {0}+{4,5}, {20}+{25}, and {39}+{43,44}.  
> We merge them in the order shown.

## Proximity matrices after each merge

### After merging {4,5}

```text
          0  45  20  25  39  43  44
0         -   5  20  25  39  43  44
45        5   -  16  21  35  39  40
20       20  16   -   5  19  23  24
25       25  21   5   -  14  18  19
39       39  35  19  14   -   4   5
43       43  39  23  18   4   -   1
44       44  40  24  19   5   1   -
```

### After merging {43,44}

```text
          0  45  20  25  39 4344
0         -   5  20  25  39   44
45        5   -  16  21  35   40
20       20  16   -   5  19   24
25       25  21   5   -  14   19
39       39  35  19  14   -    5
4344     44  40  24  19   5    -
```

### After merging {0,4,5}

```text
         045  20  25  39 4344
045        -  20  25  39   44
20        20   -   5  19   24
25        25   5   -  14   19
39        39  19  14   -    5
4344      44  24  19   5    -
```

### After merging {20,25}

```text
         045 2025  39 4344
045        -   25  39   44
2025      25    -  19   24
39        39   19   -    5
4344      44   24   5    -
```

### After merging {39,43,44}

```text
         045 2025 394344
045        -   25     44
2025      25    -     24
394344    44   24      -
```

### After merging {20,25} with {39,43,44}

```text
         045 2025394344
045        -         44
2025394344 44         -
```

## Complete-linkage dendrogram

```text
(4,5) at 1
(43,44) at 1
(0,(4,5)) at 5
(20,25) at 5
(39,(43,44)) at 5
((20,25),(39,(43,44))) at 24
((0,(4,5)),((20,25),(39,(43,44)))) at 44
```

> **Callout:** Complete linkage uses the **farthest pair**, so clusters tend to be **compact**.

---

# iii. Average Linkage (Avg Link)

> **Callout:** Average linkage distance = **average of all pairwise distances** between two clusters.

## Merge calculations

| Step | Merge | Calculation | Height |
|---:|---|---|---:|
| 1 | {4} + {5} | |4−5| = 1 | **1** |
| 2 | {43} + {44} | |43−44| = 1 | **1** |
| 3 | {0} + {4,5} | (|0−4| + |0−5|) / 2 = (4+5)/2 = 4.5 | **4.5** |
| 4 | {39} + {43,44} | (|39−43| + |39−44|) / 2 = (4+5)/2 = 4.5 | **4.5** |
| 5 | {20} + {25} | |20−25| = 5 | **5** |
| 6 | {0,4,5} + {20,25} | (20+16+15+25+21+20)/6 = 117/6 = 19.5 | **19.5** |
| 7 | {0,4,5,20,25} + {39,43,44} | (351+117)/15 = 468/15 = 31.2 | **31.2** |

> **Callout:** At height 4.5, there is a tie between {0}+{4,5} and {39}+{43,44}. We merge {0}+{4,5} first.

## Proximity matrices after each merge

### After merging {4,5}

```text
          0  45   20   25   39   43   44
0         -  4.5  20   25   39   43   44
45       4.5  -  15.5 20.5 34.5 38.5 39.5
20        20 15.5  -    5   19   23   24
25        25 20.5  5    -   14   18   19
39        39 34.5 19   14   -    4    5
43        43 38.5 23   18   4    -    1
44        44 39.5 24   19   5    1    -
```

### After merging {43,44}

```text
          0  45  20  25  39 4344
0         -  4.5 20  25  39  43.5
45       4.5  - 15.5 20.5 34.5 39
20       20 15.5  -   5  19   23.5
25       25 20.5  5   -  14   18.5
39       39 34.5 19  14   -    4.5
4344    43.5 39 23.5 18.5 4.5  -
```

### After merging {0,4,5}

```text
         045  20  25  39 4344
045        -  17  22  36  40.5
20        17   -   5  19  23.5
25        22   5   -  14  18.5
39        36  19  14   -   4.5
4344    40.5 23.5 18.5 4.5  -
```

### After merging {39,43,44}

```text
         045  20  25 394344
045        -  17  22     39
20        17   -   5     22
25        22   5   -     17
394344    39  22  17      -
```

### After merging {20,25}

```text
         045 2025 394344
045        - 19.5     39
2025    19.5    -    19.5
394344    39 19.5      -
```

### After merging {0,4,5} with {20,25}

```text
         0452025 394344
0452025     -       31.2
394344    31.2       -
```

## Average-linkage dendrogram

```text
(4,5) at 1
(43,44) at 1
(0,(4,5)) at 4.5
(39,(43,44)) at 4.5
(20,25) at 5
((0,(4,5)),(20,25)) at 19.5
(((0,(4,5)),(20,25)),(39,(43,44))) at 31.2
```

> **Callout:** Average linkage is a **middle ground** between single and complete linkage.

---

# Final comparison

| Linkage | Merge heights in order | Main behaviour |
|---|---|---|
| Single | 1, 1, 4, 4, 5, 14, 15 | Uses closest pair; can form chains |
| Complete | 1, 1, 5, 5, 5, 24, 44 | Uses farthest pair; compact clusters |
| Average | 1, 1, 4.5, 4.5, 5, 19.5, 31.2 | Uses average pairwise distance |

> **Callout:** Final answer:  
> - **Single linkage** gives the lowest merge heights.  
> - **Complete linkage** gives the highest merge heights.  
> - **Average linkage** lies between them.  
> - Ties can change the exact merge order, but the main cluster structure remains clear.
