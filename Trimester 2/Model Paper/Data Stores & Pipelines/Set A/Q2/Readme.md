## **a) Key challenges in designing the data pipeline (3 Marks)**

Integrating data from multiple sources is challenging because each system may store, process and deliver data differently.

| Challenge    | Description                                                                                            | Example                                                                     |
| ------------ | ------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------- |
| Data format  | Different systems use different data formats and structures.                                           | POS uses CSV, online sales uses JSON, and warehouse systems use SQL tables. |
| Data latency | Different systems update data at different speeds, making it difficult to maintain accurate inventory. | Online sales update instantly, while store POS data is uploaded every hour. |
| Data quality | Data may contain missing values, duplicate records and inconsistent information.                       | The same product may have different product IDs across systems.             |

## **b) High-level pipeline architecture (7 Marks)**

The pipeline can be designed using three layers: **Staging, Transformation and Serving.**
<img width="636" height="636" alt="image" src="https://github.com/user-attachments/assets/f97df440-e032-4ce3-91d7-f08b729d9266" />

### **Pipeline layers and data stores**

| Layer          | Purpose                                                        | Activities performed                                                                   | Data store          | Example technology      |
| -------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------------------- | ------------------- | ----------------------- |
| Staging        | Collect and store raw data from all sources.                   | Data ingestion, raw data storage and historical backups.                               | Data Lake           | Azure Data Lake Storage |
| Transformation | Convert raw data into clean and consistent data.               | Remove duplicates, handle missing values, standardize product IDs and combine records. | Lakehouse           | Delta Lake              |
| Serving        | Provide a single view of inventory for reporting and analysis. | Calculate available stock, aggregate inventory and support dashboards.                 | OLAP Data Warehouse | Snowflake               |

### **Additional design considerations**

| Consideration    | Solution                                                                               |
| ---------------- | -------------------------------------------------------------------------------------- |
| Data ingestion   | Use batch processing for periodic updates and stream processing for real-time updates. |
| Data consistency | Maintain a common product ID across all systems.                                       |
| Data validation  | Apply quality checks before loading data into the serving layer.                       |
| Monitoring       | Monitor pipeline failures, missing records and processing delays.                      |

**Conclusion:** This architecture combines inventory data from multiple systems into a single, reliable view. It helps the retail chain track stock availability, prevent stock shortages and make better inventory management decisions.
