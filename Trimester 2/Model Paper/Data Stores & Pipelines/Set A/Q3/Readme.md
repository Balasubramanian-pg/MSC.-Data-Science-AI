## **Lakehouse Architecture for an Online Retail Company**

A **Data Lakehouse** combines the low-cost storage of a Data Lake with the fast SQL analytics capabilities of a Data Warehouse.

The company can use a **Medallion Architecture**, which consists of three layers: Bronze, Silver and Gold.
<img width="712" height="647" alt="image" src="https://github.com/user-attachments/assets/cb605204-fba4-4861-b703-8f485ae862b1" />

### **Main layers**

| Layer             | Purpose                                                  | Type of data stored                                     | Example                                                           |
| ----------------- | -------------------------------------------------------- | ------------------------------------------------------- | ----------------------------------------------------------------- |
| Bronze (Raw)      | Store original data without modification.                | Raw, structured, semi-structured and unstructured data. | JSON clickstream logs and raw order records.                      |
| Silver (Cleaned)  | Clean, validate and standardize data.                    | Cleaned and structured data.                            | Validated transactions, customer details and product information. |
| Gold (Aggregated) | Provide business-ready data for reporting and analytics. | Aggregated and summarized data.                         | Daily sales, monthly revenue and product performance.             |

### **Recommended technologies**

| Component        | Technology              |
| ---------------- | ----------------------- |
| Low-cost storage | Azure Data Lake Storage |
| Table format     | Delta Lake              |
| Data processing  | Apache Spark            |
| SQL analytics    | Databricks SQL          |
| Reporting        | Power BI                |

**Conclusion:** This architecture allows the company to store large amounts of raw data at a low cost while supporting fast SQL queries, reliable data processing and business reporting within a single lakehouse platform.
