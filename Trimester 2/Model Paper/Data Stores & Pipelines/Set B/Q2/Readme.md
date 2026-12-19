## **a) Describe the concept of Schema-on-Read vs Schema-on-Write with suitable examples. (3 Marks)**

A schema defines the structure of data, including column names, data types and relationships. Schema-on-Read and Schema-on-Write differ in when this structure is applied to the data.

| Feature          | Schema-on-Read                             | Schema-on-Write                                                        |
| ---------------- | ------------------------------------------ | ---------------------------------------------------------------------- |
| Definition       | Schema is applied when data is read.       | Schema is defined and enforced before data is stored.                  |
| Data storage     | Data is stored in its original format.     | Data must follow a predefined structure.                               |
| Flexibility      | High flexibility.                          | Relatively rigid structure.                                            |
| Data validation  | During reading or processing.              | Before or during writing.                                              |
| Commonly used in | Data Lakes                                 | Traditional Data Warehouses                                            |
| Example          | Reading raw JSON files using Apache Spark. | Inserting customer records into a MySQL table with predefined columns. |

### **Working process**
<img width="592" height="348" alt="image" src="https://github.com/user-attachments/assets/0a8091eb-3d09-40fc-b0dd-c6e67a1addc9" />

**Example:** In Schema-on-Read, a retail company stores raw customer clickstream logs and defines their structure when analysing them. In Schema-on-Write, customer records must follow predefined columns such as CustomerID, Name and Email before being inserted into a database.

## **b) Explain the concept of ETL vs ELT pipelines. Discuss their advantages and use cases in modern data systems.**

ETL and ELT are data integration techniques used to move data from source systems to a target storage system. The main difference is the order in which data is transformed and loaded.

### **Working process**
<img width="592" height="358" alt="image" src="https://github.com/user-attachments/assets/a031ed5c-016f-492e-90f5-afe47908499f" />

### **Difference between ETL and ELT**

| Feature             | ETL                                                 | ELT                                                  |
| ------------------- | --------------------------------------------------- | ---------------------------------------------------- |
| Full form           | Extract, Transform, Load                            | Extract, Load, Transform                             |
| Extraction          | Collect data from source systems.                   | Collect data from source systems.                    |
| Transformation      | Before loading into the target system.              | After loading into the target system.                |
| Processing location | Separate processing system.                         | Within the target data platform.                     |
| Raw data retention  | Raw data is not necessarily retained in the target. | Raw data can be retained for future processing.      |
| Scalability         | Depends on the transformation system.               | Uses the processing power of modern cloud platforms. |
| Common architecture | Traditional Data Warehouse                          | Cloud Data Warehouse and Lakehouse                   |
| Example technology  | SSIS, Informatica                                   | Snowflake with dbt, Databricks                       |

### **Advantages of ETL and ELT**

| ETL advantages                                             | ELT advantages                                                           |
| ---------------------------------------------------------- | ------------------------------------------------------------------------ |
| Ensures data quality before loading.                       | Enables faster initial data ingestion.                                   |
| Reduces unnecessary data storage.                          | Preserves raw data for future analysis.                                  |
| Allows sensitive information to be removed before loading. | Supports large-scale data processing.                                    |
| Provides greater control over incoming data.               | Allows transformation logic to be changed without extracting data again. |
| Suitable for systems with strict data requirements.        | Uses scalable cloud computing resources.                                 |

### **Use cases in modern data systems**

| Pipeline | Use case                       | Example                                                                                         |
| -------- | ------------------------------ | ----------------------------------------------------------------------------------------------- |
| ETL      | Banking and healthcare         | Remove sensitive customer or patient information before loading data into a reporting database. |
| ETL      | Traditional business reporting | Clean and validate sales records before loading them into a Data Warehouse.                     |
| ELT      | E-commerce analytics           | Load raw clickstream logs into a Data Lakehouse and transform them using Spark.                 |
| ELT      | Big data analytics             | Store large volumes of IoT sensor data and process them when required.                          |
| ELT      | Cloud analytics                | Load transactional data into Snowflake and transform it using SQL.                              |

**Conclusion:** ETL is suitable when data must be cleaned and validated before storage, whereas ELT is suitable for modern cloud platforms that require scalability, flexibility and raw data retention.
