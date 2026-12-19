## **Question**

**Scenario:** A hospital collects patient vitals, lab reports and IoT device data. Data is sensitive, partially structured and must comply with strict audit requirements.

- Design a Medallion Architecture for this system.
- Explain how you will ensure data privacy, consistency and auditability.
- Recommend formats and partitioning strategies.

## **Answer**

### **1. Medallion Architecture design**

The hospital can use Medallion Architecture to securely collect, store, clean and analyse healthcare data while maintaining patient privacy and historical records.

<img width="516" height="516" alt="image" src="https://github.com/user-attachments/assets/6540162e-9093-4b9c-96ee-73117033ea88" />

| Layer     | Purpose                                  | Activities performed                                                                                                     |
| --------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Ingestion | Collect healthcare data securely.        | Batch ingestion for lab reports and streaming ingestion for IoT devices.                                                 |
| Bronze    | Preserve original data.                  | Store raw patient vitals, lab reports, JSON files and device readings with restricted access.                            |
| Silver    | Improve data quality and consistency.    | Remove duplicates, validate patient IDs, standardize measurement units and mask sensitive information where appropriate. |
| Gold      | Support clinical and hospital analytics. | Calculate patient health trends, abnormal vital readings, hospital occupancy and disease statistics.                     |

### **2. Ensuring data privacy, consistency and auditability**

| Requirement             | Technique                         | Explanation                                                                                           |
| ----------------------- | --------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Data privacy            | Encryption                        | Encrypt data during transmission and storage.                                                         |
| Access control          | Role-Based Access Control (RBAC)  | Allow only authorized healthcare staff to access sensitive information.                               |
| Patient confidentiality | Data masking and pseudonymization | Protect patient names, contact details and other personal identifiers.                                |
| Data consistency        | ACID transactions                 | Prevent incomplete writes and conflicting updates.                                                    |
| Data quality            | Schema enforcement                | Ensure incoming data follows defined structures and validation rules.                                 |
| Auditability            | Audit logs                        | Record who accessed or modified patient data and when.                                                |
| Data lineage            | Metadata tracking                 | Track data movement from the original source to the final report.                                     |
| Historical recovery     | Delta Lake time travel            | Access previous table versions for investigation and recovery within the configured retention period. |
| Compliance              | Data governance                   | Enforce applicable healthcare regulations, retention policies and access restrictions.                |

### **3. Recommended storage formats and partitioning strategies**

| Layer  | Storage format                | Partitioning strategy                               |
| ------ | ----------------------------- | --------------------------------------------------- |
| Bronze | JSON, CSV, PDF and Delta Lake | Ingestion date                                      |
| Silver | Delta Lake                    | Event date or hospital ID, depending on data volume |
| Gold   | Delta Lake / Parquet          | Reporting date or month                             |

### **Advantages of partitioning**

- Reduces the amount of data scanned during queries.
- Improves performance when retrieving historical patient records.
- Supports efficient incremental data processing.
- Simplifies historical data management and retention.

Partitioning by individual patient ID should generally be avoided because it can create too many small partitions and reduce performance.

### **Recommended technologies**

| Component               | Technology                       |
| ----------------------- | -------------------------------- |
| Data ingestion          | Apache Kafka, Azure Data Factory |
| Data storage            | Azure Data Lake Storage          |
| Data processing         | Apache Spark                     |
| Transaction management  | Delta Lake                       |
| Governance and security | Unity Catalog                    |
| Reporting and analytics | Power BI                         |

**Conclusion:** Medallion Architecture enables the hospital to securely manage sensitive healthcare data, maintain consistency through ACID transactions, support strict audit requirements and provide efficient clinical analytics. Technical controls must be combined with organizational policies to ensure regulatory compliance.
