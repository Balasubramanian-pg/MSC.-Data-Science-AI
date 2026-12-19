## **a) Explain the Lakehouse architecture and how it combines features of Data Lakes and Data Warehouses. (5 Marks)**

A **Data Lakehouse** is a modern data architecture that combines the low-cost, flexible storage of a Data Lake with the reliability, data management and fast analytical capabilities of a Data Warehouse.

It allows organizations to perform data engineering, business intelligence, machine learning and advanced analytics on a single platform.

### **Lakehouse architecture**
<img width="592" height="540" alt="image" src="https://github.com/user-attachments/assets/95e49b02-e1c8-4e88-9ac9-2743ec1e5482" />

### **How Lakehouse combines both architectures**

| Feature           | Data Lake                                    | Data Warehouse        | Data Lakehouse                                       |
| ----------------- | -------------------------------------------- | --------------------- | ---------------------------------------------------- |
| Storage cost      | Low                                          | Generally higher      | Low-cost object storage                              |
| Data types        | All data types                               | Mainly structured     | All data types                                       |
| Schema            | Schema-on-read                               | Schema-on-write       | Supports both                                        |
| ACID transactions | Not inherently supported by raw file storage | Supported             | Supported through table formats                      |
| SQL performance   | Depends on processing engine                 | Optimized             | Optimized through query engines and table management |
| Machine learning  | Supported                                    | Traditionally limited | Supported                                            |
| Data quality      | Requires additional management               | High                  | Managed through validation and schema enforcement    |

### **Advantages of Lakehouse architecture**

- Reduces data duplication between separate storage systems.
- Supports structured, semi-structured and unstructured data.
- Provides reliable transactions and data governance.
- Supports batch and real-time data processing.
- Enables BI reporting and machine learning on the same platform.

**Example technologies:** Databricks, Delta Lake and Apache Iceberg.

## **b) What are Delta Tables / ACID transactions in Data Lakes, and why are they important?**

### **Delta Tables**

A **Delta Table** is a table that uses the Delta Lake format to store data in Parquet files along with a transaction log called `_delta_log`.

The transaction log records changes made to the table, providing reliability, version control and transaction management.

<img width="592" height="270" alt="image" src="https://github.com/user-attachments/assets/68985dfa-3768-4820-bba2-59e88e3400cd" />

### **ACID transactions**

ACID is a set of four properties that ensures data transactions are reliable and consistent.

| Property           | Meaning                                                                     | Example                                                                                      |
| ------------------ | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| **A: Atomicity**   | A transaction either completes entirely or fails entirely.                  | If a data load fails halfway, partial changes are not committed.                             |
| **C: Consistency** | Transactions maintain defined data rules and constraints.                   | Invalid data types are rejected through schema enforcement.                                  |
| **I: Isolation**   | Multiple transactions do not interfere with each other in an unsafe manner. | Two pipelines updating a table simultaneously do not silently overwrite conflicting changes. |
| **D: Durability**  | Successfully committed changes remain stored even after system failure.     | Committed sales records remain available after a Spark cluster crashes.                      |

### **Why are Delta Tables important?**

| Feature                     | Importance                                                           |
| --------------------------- | -------------------------------------------------------------------- |
| ACID transactions           | Prevent incomplete writes and inconsistent data.                     |
| Schema enforcement          | Prevent incompatible data from entering the table.                   |
| Schema evolution            | Allow controlled changes to the table structure.                     |
| Time travel                 | Access previous versions of data for auditing and recovery.          |
| MERGE, UPDATE and DELETE    | Support modifying existing records in a Data Lake.                   |
| Batch and streaming support | Allow both historical and real-time data processing.                 |
| Performance optimization    | Improve query performance through file compaction and data skipping. |

**Conclusion:** Delta Tables overcome many limitations of traditional file-based Data Lakes by providing database-like reliability, transaction management and data quality while retaining the benefits of low-cost, scalable storage.
