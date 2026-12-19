## **Question**

**Scenario:** A smart city project collects sensor data (traffic, pollution, weather) in real time. Data is noisy and may contain missing or duplicate values.

- Design ingestion and transformation layers.
- Explain how you will clean and standardize data in the Silver layer.
- Suggest optimizations for time-series queries in the Gold layer.

## **Answer**

### **1. Design of ingestion and transformation layers**

The smart city project can use Medallion Architecture with real-time streaming to collect, process and analyse sensor data continuously.

<img width="592" height="593" alt="image" src="https://github.com/user-attachments/assets/451f2725-650a-48a1-8556-546f62ffcfeb" />

| Layer           | Purpose                                                 | Technology                             |
| --------------- | ------------------------------------------------------- | -------------------------------------- |
| Ingestion Layer | Continuously collect real-time data from IoT sensors.   | Apache Kafka, Azure Event Hubs         |
| Bronze Layer    | Store original sensor readings without modification.    | Azure Data Lake Storage                |
| Silver Layer    | Clean, validate, standardize and transform sensor data. | Spark Structured Streaming, Delta Lake |
| Gold Layer      | Store aggregated metrics for analytics and monitoring.  | Delta Lake, Databricks SQL             |

### **2. Cleaning and standardizing data in the Silver layer**

The Silver layer converts noisy and inconsistent sensor data into reliable, structured data.

| Data quality issue      | Solution                                                      | Example                                                             |
| ----------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------- |
| Missing values          | Use interpolation where appropriate or flag missing readings. | Estimate a missing temperature reading using nearby readings.       |
| Duplicate records       | Remove duplicates using sensor ID and event ID or timestamp.  | Remove repeated traffic sensor readings.                            |
| Noisy data              | Apply smoothing techniques such as moving averages.           | Reduce sudden fluctuations caused by sensor errors.                 |
| Invalid values          | Apply validation rules and quarantine invalid records.        | Reject negative vehicle counts.                                     |
| Inconsistent units      | Convert measurements into standard units.                     | Convert Fahrenheit to Celsius.                                      |
| Inconsistent timestamps | Convert timestamps into a common format and timezone.         | Standardize all timestamps to UTC.                                  |
| Late-arriving data      | Use event-time processing and watermarking.                   | Process delayed pollution readings within an acceptable time limit. |

### **3. Optimizations for time-series queries in the Gold layer**

Time-series queries analyse data over specific time periods, such as minutes, hours or days.

| Optimization            | Description                                                                                |
| ----------------------- | ------------------------------------------------------------------------------------------ |
| Time-based partitioning | Organize data by date to avoid scanning unnecessary historical records.                    |
| Pre-aggregation         | Calculate minute-wise, hourly and daily summaries in advance.                              |
| Data clustering         | Organize data based on timestamps, sensor IDs and locations for faster filtering.          |
| Columnar storage        | Use Parquet or Delta tables to reduce storage and improve query performance.               |
| Incremental processing  | Process only newly arrived or changed records instead of reprocessing all historical data. |
| File compaction         | Combine small streaming files into larger files to improve query performance.              |

### **Example Gold layer metrics**

| Metric             | Aggregation                                    |
| ------------------ | ---------------------------------------------- |
| Traffic congestion | Average vehicle count every five minutes       |
| Air pollution      | Average PM2.5 concentration every hour         |
| Weather conditions | Minimum, maximum and average daily temperature |
| Peak traffic hours | Maximum hourly vehicle count                   |
| Pollution alerts   | Number of readings exceeding safety thresholds |

**Conclusion:** This architecture enables the smart city to process real-time sensor data, improve data quality and perform fast time-series analytics for traffic management, pollution monitoring and weather analysis.
