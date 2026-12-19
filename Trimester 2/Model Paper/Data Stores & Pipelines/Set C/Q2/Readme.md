## **Question**

Describe the different types of joins supported by Spark, including Inner Join, Left Outer Join, Right Outer Join, Full Outer Join, Broadcast Join, Left Semi Join, Left Anti Join and Cross Join.

For each join type, provide a brief explanation, sample input, expected output and skeleton code indicating the join condition. **(7 Marks)**

## **Answer**

A join in Apache Spark combines data from two DataFrames based on a common column or a specified condition.

### **Sample input tables**

For simplicity, the following two DataFrames are used for all eight join types.

**Employees (df1)**

| ID | Name  |
| -- | ----- |
| 1  | Ravi  |
| 2  | Priya |
| 3  | Arjun |

**Departments (df2)**

| ID | Department |
| -- | ---------- |
| 1  | IT         |
| 2  | HR         |
| 4  | Finance    |

### **1. Inner Join**

Returns only the records that have matching values in both DataFrames.

**PySpark code:**

```
df1.join(df2, on="ID", how="inner")
```

**Expected output:**

| ID | Name  | Department |
| -- | ----- | ---------- |
| 1  | Ravi  | IT         |
| 2  | Priya | HR         |

### **2. Left Outer Join**

Returns all records from the left DataFrame and matching records from the right DataFrame. Unmatched right-side values are filled with NULL.

**PySpark code:**

```
df1.join(df2, on="ID", how="left")
```

**Expected output:**

| ID | Name  | Department |
| -- | ----- | ---------- |
| 1  | Ravi  | IT         |
| 2  | Priya | HR         |
| 3  | Arjun | NULL       |

### **3. Right Outer Join**

Returns all records from the right DataFrame and matching records from the left DataFrame. Unmatched left-side values are filled with NULL.

**PySpark code:**

```
df1.join(df2, on="ID", how="right")
```

**Expected output:**

| ID | Name  | Department |
| -- | ----- | ---------- |
| 1  | Ravi  | IT         |
| 2  | Priya | HR         |
| 4  | NULL  | Finance    |

### **4. Full Outer Join**

Returns all records from both DataFrames. Wherever a matching record is unavailable, the missing values are filled with NULL.

**PySpark code:**

```
df1.join(df2, on="ID", how="full")
```

**Expected output:**

| ID | Name  | Department |
| -- | ----- | ---------- |
| 1  | Ravi  | IT         |
| 2  | Priya | HR         |
| 3  | Arjun | NULL       |
| 4  | NULL  | Finance    |

### **5. Broadcast Join**

A Broadcast Join is an optimization technique in which Spark sends a small DataFrame to worker executors so that they can join it with the larger DataFrame without shuffling the larger dataset across the network.

**PySpark code:**

```
from pyspark.sql.functions import broadcastdf1.join(broadcast(df2), on="ID", how="inner")
```

**Expected output:**

| ID | Name  | Department |
| -- | ----- | ---------- |
| 1  | Ravi  | IT         |
| 2  | Priya | HR         |

**Note:** Broadcast Join is a physical execution strategy, not a separate logical join type. Here, it is used to optimize an Inner Join.

### **6. Left Semi Join**

Returns only records from the left DataFrame that have a matching record in the right DataFrame. It does not return columns from the right DataFrame.

**PySpark code:**

```
df1.join(df2, on="ID", how="left_semi")
```

**Expected output:**

| ID | Name  |
| -- | ----- |
| 1  | Ravi  |
| 2  | Priya |

It is commonly used to check whether matching records exist in another table.

### **7. Left Anti Join**

Returns only records from the left DataFrame that do not have a matching record in the right DataFrame.

**PySpark code:**

```
df1.join(df2, on="ID", how="left_anti")
```

**Expected output:**

| ID | Name  |
| -- | ----- |
| 3  | Arjun |

It is commonly used to identify missing, unmatched or newly arrived records.

### **8. Cross Join**

Returns every possible combination of records from both DataFrames. It is also known as a Cartesian Product and does not require a join condition.

If the left table contains M rows and the right table contains N rows, the output contains M × N rows.

**PySpark code:**

```
df1.crossJoin(df2)
```

**Expected output:**

| Employee ID | Name  | Department ID | Department |
| ----------- | ----- | ------------- | ---------- |
| 1           | Ravi  | 1             | IT         |
| 1           | Ravi  | 2             | HR         |
| 1           | Ravi  | 4             | Finance    |
| 2           | Priya | 1             | IT         |
| 2           | Priya | 2             | HR         |
| 2           | Priya | 4             | Finance    |
| 3           | Arjun | 1             | IT         |
| 3           | Arjun | 2             | HR         |
| 3           | Arjun | 4             | Finance    |

Total records = 3 × 3 = **9 records**.

## **Summary of Spark Join Types**

| Join type        | Records returned                            | Output rows |
| ---------------- | ------------------------------------------- | ----------- |
| Inner Join       | Matching records from both tables           | 2           |
| Left Outer Join  | All left records and matching right records | 3           |
| Right Outer Join | All right records and matching left records | 3           |
| Full Outer Join  | All records from both tables                | 4           |
| Broadcast Join   | Depends on the logical join type used       | 2           |
| Left Semi Join   | Matching left records only                  | 2           |
| Left Anti Join   | Unmatched left records only                 | 1           |
| Cross Join       | All possible combinations                   | 9           |

**Note:** The outputs are logically expected results. Spark does not guarantee the order of output rows unless an `orderBy()` operation is explicitly applied.
