## **b) What are Delta Tables / ACID transactions in Data Lakes, and why are they important?**

### **1. Delta Tables**

A **Delta Table** is a table that uses the Delta Lake format to provide reliability, consistency and transaction management in a Data Lake.

Delta Tables store actual data in **Parquet files** and maintain a transaction log called `_delta_log`, which records changes made to the table.

<img width="593" height="270" alt="image" src="https://github.com/user-attachments/assets/aef7e941-d1a4-4b49-a94a-42a33dc0dbe0" />

### **2. ACID transactions**

ACID represents four properties that ensure reliable and consistent data transactions.

| Property        | Explanation                                                                   | Example                                                                                         |
| --------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| **Atomicity**   | A transaction either succeeds completely or fails completely.                 | If a pipeline fails halfway through inserting 1,000 records, partial changes are not committed. |
| **Consistency** | Data must follow defined rules and constraints.                               | A string value is rejected if it cannot satisfy the required integer column type.               |
| **Isolation**   | Concurrent transactions do not interfere with each other in an unsafe manner. | Two pipelines updating the same table do not silently overwrite conflicting changes.            |
| **Durability**  | Successfully committed changes remain stored even after system failure.       | Committed sales records remain available after a cluster crashes.                               |

### **3. Why are Delta Tables and ACID transactions important?**

| Feature               | Importance                                                          |
| --------------------- | ------------------------------------------------------------------- |
| Data reliability      | Prevent incomplete writes and inconsistent data.                    |
| Schema enforcement    | Prevent incompatible data from entering the table.                  |
| Schema evolution      | Allow controlled changes to the table structure.                    |
| Time travel           | Access previous versions of the table for auditing and recovery.    |
| Concurrent processing | Allow multiple users and pipelines to safely access the same table. |
| Data modification     | Support INSERT, UPDATE, DELETE and MERGE operations.                |
| Batch and streaming   | Support both historical and real-time data processing.              |
| Query performance     | Support optimizations such as file compaction and data skipping.    |

### **4. Traditional Data Lake vs Delta Lake**

| Feature            | Traditional File-Based Data Lake   | Delta Lake                         |
| ------------------ | ---------------------------------- | ---------------------------------- |
| ACID transactions  | Not inherently supported           | Supported                          |
| Transaction log    | Not available by default           | Available                          |
| Schema enforcement | Requires additional implementation | Supported                          |
| Version history    | Requires additional implementation | Supported                          |
| Row-level updates  | Complex file rewriting             | Supported through table operations |
| Data consistency   | Requires manual management         | Managed through transactions       |

**Conclusion:** Delta Tables bring database-like reliability and transaction management to Data Lakes. They maintain data quality, support concurrent operations and prevent inconsistent data while retaining the benefits of low-cost and scalable storage.
