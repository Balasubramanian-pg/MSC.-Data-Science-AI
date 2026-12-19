## **b) List any three techniques to optimize Spark jobs performance. (3 Marks)**

| Optimization technique      | Explanation                                                                                   | Benefit                                                                                |
| --------------------------- | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| **Caching and Persistence** | Store frequently used DataFrames in memory or on disk instead of recomputing them repeatedly. | Reduces repeated computation and execution time.                                       |
| **Broadcast Join**          | Send a small DataFrame to all Executors when joining it with a large DataFrame.               | Reduces network communication and avoids unnecessary shuffling of the large DataFrame. |
| **Partition Optimization**  | Distribute data evenly across an appropriate number of partitions.                            | Improves parallel processing and reduces data skew.                                    |

### **PySpark examples**

| Technique              | Skeleton code                    |
| ---------------------- | -------------------------------- |
| Caching                | `df.cache()`                     |
| Broadcast Join         | `df1.join(broadcast(df2), "id")` |
| Partition Optimization | `df.repartition(10)`             |

**Conclusion:** These techniques improve Spark performance by reducing repeated computations, minimizing network communication and efficiently utilizing cluster resources.
