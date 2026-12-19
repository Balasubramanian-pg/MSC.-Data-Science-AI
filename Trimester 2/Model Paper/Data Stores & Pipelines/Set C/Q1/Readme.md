## **a) What are the challenges in handling streaming data pipelines compared to batch processing? (4 Marks)**

**Batch processing** processes a fixed collection of data at scheduled intervals, whereas **stream processing** processes incoming data continuously as it arrives.

Streaming pipelines are more challenging because data must be processed with low latency while maintaining accuracy and reliability.

| Challenge           | Batch Processing                                   | Stream Processing                                                   |
| ------------------- | -------------------------------------------------- | ------------------------------------------------------------------- |
| Data arrival        | Data is collected before processing.               | Data arrives continuously and may be unpredictable.                 |
| Latency             | Processing delays are generally acceptable.        | Requires real-time or near-real-time processing.                    |
| Late-arriving data  | Data can be sorted before processing.              | Requires watermarking and event-time processing.                    |
| Fault tolerance     | Failed batches can be restarted.                   | Requires checkpointing and recovery without losing events.          |
| Duplicate records   | Duplicates can be identified across the batch.     | Requires continuous deduplication.                                  |
| Resource management | Resources are required during scheduled execution. | Resources must handle continuous and fluctuating workloads.         |
| State management    | Processes a fixed dataset.                         | Must maintain intermediate results across incoming events.          |
| Monitoring          | Mainly monitors scheduled job executions.          | Requires continuous monitoring of latency, failures and throughput. |

**Example:** A daily sales report can be generated using batch processing, whereas real-time credit card fraud detection requires stream processing.

## **b) Explain the Lakehouse architecture and how it combines features of Data Lakes and Data Warehouses.**

A **Data Lakehouse** is a modern data architecture that combines the flexible, low-cost storage of a Data Lake with the reliability, structured data management and analytical performance of a Data Warehouse.

### **Lakehouse architecture**
<img width="593" height="528" alt="image" src="https://github.com/user-attachments/assets/1f2d476c-cccf-46c8-a7ab-3549d41c21b3" />

### **Features combined from Data Lakes and Data Warehouses**

| Feature           | Data Lake                                    | Data Warehouse                  | Data Lakehouse                                    |
| ----------------- | -------------------------------------------- | ------------------------------- | ------------------------------------------------- |
| Storage           | Low-cost object storage                      | Managed analytical storage      | Low-cost object storage                           |
| Data types        | Structured, semi-structured and unstructured | Mainly structured               | All data types                                    |
| Schema            | Schema-on-read                               | Schema-on-write                 | Supports both                                     |
| ACID transactions | Not inherently supported by raw files        | Supported                       | Supported                                         |
| Data quality      | Requires additional management               | High                            | Managed through schema enforcement and validation |
| SQL analytics     | Depends on query engine                      | High performance                | Optimized SQL analytics                           |
| Machine learning  | Supported                                    | Traditionally limited           | Supported                                         |
| Processing        | Batch and streaming                          | Primarily analytical processing | Batch, streaming and analytics                    |

### **Advantages of Lakehouse architecture**

- Reduces storage costs by using scalable object storage.
- Eliminates the need for unnecessary data duplication across separate platforms.
- Provides reliable data management through ACID transactions.
- Supports both structured and unstructured data.
- Enables business intelligence, data engineering and machine learning on a single platform.

**Example:** Databricks uses Delta Lake and cloud object storage to provide a unified Lakehouse platform.

**Conclusion:** The Lakehouse combines the storage flexibility and scalability of a Data Lake with the reliability and analytical capabilities of a Data Warehouse, making it suitable for modern data processing requirements.
