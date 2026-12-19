## **a) Explain the working of Apache Spark architecture, including Driver, Executor, DAG, and Cluster Manager.**

Apache Spark is a distributed data processing framework that processes large amounts of data across multiple machines simultaneously.

To understand its architecture, think of Spark as a team working on a large task. The **Driver coordinates the work**, the **Cluster Manager provides resources**, and the **Executors perform the actual processing**.

### **1. Apache Spark architecture**

<img width="516" height="532" alt="image" src="https://github.com/user-attachments/assets/22cec2f6-161a-48ab-92fa-72798d58e421" />

### **2. Main components of Spark architecture**

Here are the four important components and what each one does.

| Component           | Simple explanation                                                   | Main responsibility                                                         |
| ------------------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| **Driver**          | Acts as the controller of the Spark application.                     | Creates execution plans, schedules tasks and coordinates Executors.         |
| **Executor**        | A process that performs the actual work on a worker machine.         | Processes data partitions, executes tasks, caches data and reports results. |
| **DAG**             | Directed Acyclic Graph showing how operations depend on one another. | Helps Spark determine the execution order and divide jobs into stages.      |
| **Cluster Manager** | Manages the available computing resources.                           | Allocates CPU and memory and launches Executors.                            |
| **Worker Node**     | A machine where Executors run.                                       | Provides computing resources for distributed processing.                    |

**Examples of Cluster Managers:** Apache YARN, Kubernetes and Spark Standalone.

### **3. How Apache Spark works step by step**

When you submit a Spark application, the following steps take place:

1. **Application submission:** You submit a Spark program containing transformations and actions.
2. **Resource allocation:** The Driver requests computing resources from the Cluster Manager.
3. **DAG creation:** Spark creates an execution plan that shows the operations and their dependencies.
4. **Stage creation:** The DAG Scheduler divides the job into stages based on shuffle boundaries.
5. **Task scheduling:** Spark divides each stage into smaller tasks, generally one task for each data partition.
6. **Parallel execution:** Executors process these tasks simultaneously on different worker nodes.
7. **Result generation:** The processed results are either returned to the Driver or written to a storage system.

### **4. Example of DAG execution**

Consider this simple PySpark program that reads sales data, filters records and counts transactions for each product.

```
df = spark.read.csv("sales.csv", header=True)result = df.filter(df.amount > 1000) \           .groupBy("product") \           .count()result.show()
```

<img width="516" height="365" alt="image" src="https://github.com/user-attachments/assets/e54a2a2d-f9d8-41bf-87ab-641beb3ba91a" />

This is a simplified execution plan. The actual stages may differ depending on Spark's optimizations.

Let's break down what each operation does.

| Operation    | What happens                                            |
| ------------ | ------------------------------------------------------- |
| `read.csv()` | Spark reads the input dataset.                          |
| `filter()`   | Selects records where the amount is greater than 1,000. |
| `groupBy()`  | Groups records based on the product column.             |
| `count()`    | Defines how many records to count for each product.     |
| `show()`     | Triggers execution and displays the results.            |

An important concept here is **lazy evaluation**. Spark doesn't immediately execute transformations such as `filter()` and `groupBy()`. Instead, it prepares an execution plan and starts processing when you call an action such as `show()` or `collect()`.

**Conclusion:** Apache Spark processes large datasets efficiently by splitting them into partitions and executing tasks in parallel. The Driver manages execution, the Cluster Manager allocates resources, the DAG determines the execution plan, and Executors perform the actual processing.

The easiest way to remember the architecture is: **Driver plans, Cluster Manager allocates, DAG organizes, and Executors execute.**
