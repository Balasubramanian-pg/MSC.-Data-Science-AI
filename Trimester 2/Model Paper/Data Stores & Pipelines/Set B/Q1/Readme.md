## **a) Explain the evolution of data storage systems starting from Flat Files → File Systems → DBMS → NoSQL → Distributed Storage Systems. Highlight key limitations that led to each transition. (6 Marks)**

Data storage systems evolved to overcome limitations in storage capacity, data management, processing speed and scalability.

| Storage system              | Description                                                                                     | Key limitations leading to the next transition                                                                       | Examples        |
| --------------------------- | ----------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | --------------- |
| Flat Files                  | Data is stored in simple text files without complex relationships.                              | Difficult to search, update and manage large amounts of data.                                                        | CSV, TXT        |
| File Systems                | Data is organized into files, folders and directories.                                          | Data duplication, inconsistency and lack of advanced querying capabilities.                                          | NTFS, FAT32     |
| DBMS                        | Data is managed using a database with structured tables, relationships and queries.             | Traditional relational databases have rigid schemas and can be difficult to scale horizontally.                      | MySQL, Oracle   |
| NoSQL                       | Data is stored using flexible models such as documents, key-value pairs and graphs.             | Some systems have limited support for complex joins, and single-node deployments face storage and processing limits. | MongoDB, Redis  |
| Distributed Storage Systems | Data is stored across multiple machines to support large-scale storage and parallel processing. | Increased complexity in managing consistency, security and coordination across machines.                             | HDFS, Amazon S3 |

### **Evolution of data storage**
<img width="632" height="653" alt="image" src="https://github.com/user-attachments/assets/3f996f9a-fc7a-406c-ab8a-716e41c192a8" />

**Conclusion:** Each storage system was developed to address limitations in earlier approaches. However, these systems coexist today, and NoSQL databases can also use distributed storage.

## **b) Explain the architecture of a Data Lake. How does it differ from a Data Warehouse in terms of schema, storage, and processing?**

A **Data Lake** is a centralized storage system that stores large amounts of structured, semi-structured and unstructured data in its original format at a relatively low cost.

### **Architecture of a Data Lake**
<img width="624" height="602" alt="image" src="https://github.com/user-attachments/assets/b6084348-0f6b-4f7a-bab2-f39b6ba759fe" />


| Layer                   | Purpose                                                           | Example technology   |
| ----------------------- | ----------------------------------------------------------------- | -------------------- |
| Data Sources            | Generate data from different applications and systems.            | APIs, databases, IoT |
| Ingestion Layer         | Collect data through batch or real-time processing.               | Apache Kafka         |
| Storage Layer           | Store large amounts of raw and processed data.                    | Amazon S3, ADLS      |
| Processing Layer        | Clean, transform and aggregate data.                              | Apache Spark         |
| Consumption Layer       | Use processed data for reporting, analytics and machine learning. | Power BI             |
| Governance and Security | Manage metadata, permissions and data quality across all layers.  | Unity Catalog        |

### **Difference between Data Lake and Data Warehouse**

| Feature             | Data Lake                                                   | Data Warehouse                                                       |
| ------------------- | ----------------------------------------------------------- | -------------------------------------------------------------------- |
| Schema              | Schema-on-read: structure is applied when data is accessed. | Schema-on-write: structure is defined before data is stored.         |
| Storage             | Stores raw and processed data.                              | Mainly stores cleaned and structured data.                           |
| Data types          | Structured, semi-structured and unstructured.               | Primarily structured data.                                           |
| Processing          | Supports batch processing, streaming and machine learning.  | Optimized for SQL queries and analytical processing.                 |
| Storage cost        | Generally lower.                                            | Generally higher for managed analytical storage and compute.         |
| Data transformation | Commonly uses ELT.                                          | Traditionally uses ETL, although modern warehouses also support ELT. |
| Primary users       | Data engineers and data scientists.                         | Business analysts and reporting teams.                               |
| Examples            | Amazon S3, Azure Data Lake Storage                          | Snowflake, Amazon Redshift                                           |

**Conclusion:** A Data Lake focuses on flexible, low-cost storage of different types of data, whereas a Data Warehouse focuses on structured, business-ready data optimized for reporting and fast SQL analytics.
