## **Question**

**Scenario:** A fintech company processes real-time payment transactions (500 GB/day) from multiple sources (mobile apps, POS systems, APIs). Data may arrive out-of-order and requires fraud detection within seconds.

1. Design a Bronze → Silver → Gold pipeline for this system.
2. Suggest storage formats for each layer.
3. Explain how you will handle late events and real-time processing requirements.

## **Answer**

### **1. Pipeline design using Medallion Architecture**

The fintech company can use Medallion Architecture with Apache Kafka and Spark Structured Streaming to process large volumes of payment transactions continuously and detect fraudulent activities.

<img width="516" height="593" alt="image" src="https://github.com/user-attachments/assets/908e0f0e-eccf-4792-b0bf-9b79b24adeef" />

| Layer     | Purpose                                         | Activities performed                                                                                                           |
| --------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Ingestion | Collect payment transactions continuously.      | Receive events from mobile apps, POS systems and APIs using Apache Kafka.                                                      |
| Bronze    | Preserve original transactions.                 | Store raw payment events, transaction IDs, timestamps and source information.                                                  |
| Silver    | Clean and enrich transactions.                  | Remove duplicates, validate amounts, standardize currencies and timestamps, and enrich transactions with customer information. |
| Gold      | Support fraud detection and business analytics. | Calculate fraud scores, identify suspicious transactions, generate alerts and aggregate payment metrics.                       |

### **2. Storage formats for each layer**

| Layer  | Storage format                    | Reason                                                                              |
| ------ | --------------------------------- | ----------------------------------------------------------------------------------- |
| Bronze | Delta Lake with raw JSON payloads | Preserves original events and supports historical reprocessing.                     |
| Silver | Delta Lake                        | Provides ACID transactions, schema enforcement, deduplication and reliable updates. |
| Gold   | Delta Lake                        | Supports fast analytical queries, aggregations and incremental updates.             |

Delta Lake uses Parquet internally, providing compressed columnar storage along with transaction management.

### **3. Handling late events and real-time processing requirements**

| Technique             | Explanation                                                                                                |
| --------------------- | ---------------------------------------------------------------------------------------------------------- |
| Event-time processing | Use the actual transaction timestamp instead of the time when Spark receives the transaction.              |
| Watermarking          | Allow delayed events to update window-based calculations within a defined time limit, such as two minutes. |
| Windowing             | Group transactions into time intervals to identify suspicious transaction patterns.                        |
| Deduplication         | Use unique transaction IDs to prevent processing the same payment multiple times.                          |
| Checkpointing         | Save processing progress so the pipeline can recover after failures.                                       |
| Stream processing     | Use Spark Structured Streaming with short trigger intervals to process transactions within seconds.        |
| Late-event recovery   | Preserve raw events in Bronze and reprocess excessively late transactions when required.                   |
| Real-time alerts      | Publish suspicious transaction alerts directly to a Kafka topic without waiting for dashboard refreshes.   |
| Autoscaling           | Increase processing resources during periods of high transaction volume.                                   |

### **Example of fraud detection**

| Fraud detection rule       | Example                                                                   |
| -------------------------- | ------------------------------------------------------------------------- |
| Transaction frequency      | More than five transactions from the same account within 10 seconds.      |
| Unusual transaction amount | A payment significantly higher than the customer's normal spending.       |
| Unusual location           | Transactions from geographically distant locations within a short period. |
| Repeated failures          | Multiple failed payment attempts within one minute.                       |

**Important:** Fraud detection should not wait until the watermark expires. Transactions should be evaluated immediately using available information, while late-arriving events can update previous calculations. The actual processing latency must be validated through performance testing.

**Conclusion:** This Medallion Architecture provides scalable storage, reliable transaction processing, handling of out-of-order events and near-real-time fraud detection while supporting historical analysis and financial reporting.
