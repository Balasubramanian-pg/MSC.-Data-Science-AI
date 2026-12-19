## **Question (5 Marks)**

**Scenario:** A social media platform collects posts, likes, comments and user interactions (2 TB/day). Data is highly unstructured and rapidly evolving.

- Design the data pipeline using Medallion Architecture.
- Explain how you will handle schema evolution and unstructured data.
- Describe how the Gold layer supports trending analytics.

## **Answer**

### **1. Data pipeline using Medallion Architecture**

Medallion Architecture organizes data into three layers: Bronze, Silver and Gold. Each layer progressively improves the quality and usability of data.

<img width="592" height="593" alt="image" src="https://github.com/user-attachments/assets/8a8c0453-8e6f-438e-9af1-4eee8428f4ee" />

| Layer             | Purpose                     | Data stored and processing                                                                                |
| ----------------- | --------------------------- | --------------------------------------------------------------------------------------------------------- |
| Bronze (Raw)      | Preserve original data.     | Store raw posts, comments, JSON logs, images, videos and user interactions in a Data Lake.                |
| Silver (Cleaned)  | Improve data quality.       | Remove duplicates, handle missing values, extract hashtags, standardize timestamps and validate user IDs. |
| Gold (Aggregated) | Support business analytics. | Calculate trending hashtags, popular posts, engagement rates and active user counts.                      |

Apache Kafka can handle continuous data ingestion, while Apache Spark and Delta Lake can support scalable processing of 2 TB of daily data.

### **2. Handling schema evolution and unstructured data**

Schema evolution occurs when the structure of incoming data changes over time.

| Challenge                 | Solution                                                                          |
| ------------------------- | --------------------------------------------------------------------------------- |
| New fields introduced     | Use controlled schema evolution in Delta Lake to accommodate valid new columns.   |
| Unexpected schema changes | Use rescued data columns or quarantine invalid records for further investigation. |
| Unstructured text         | Use text processing and NLP to extract hashtags, keywords and sentiment.          |
| Images and videos         | Store original media in object storage and extract relevant metadata.             |
| Large data volume         | Use distributed processing and incremental data processing with Apache Spark.     |

Preserving original data in the Bronze layer ensures that historical records can be reprocessed whenever the schema or business requirements change.

### **3. How the Gold layer supports trending analytics**

The Gold layer contains aggregated, business-ready data that enables fast and near-real-time analytics.

| Analytics           | Description                                                           |
| ------------------- | --------------------------------------------------------------------- |
| Trending hashtags   | Identify hashtags with rapidly increasing usage within a time window. |
| Popular posts       | Rank posts based on likes, comments and shares.                       |
| Engagement analysis | Calculate user engagement rates.                                      |
| Active users        | Calculate hourly and daily active users.                              |
| Sentiment analysis  | Summarize positive, negative and neutral comments.                    |

For example, Spark Structured Streaming can aggregate hashtag usage within five-minute windows and compare it with previous windows to identify emerging trends.

**Conclusion:** Medallion Architecture enables the platform to handle large-scale, rapidly changing social media data while maintaining data quality, preserving historical information and supporting near-real-time trending analytics.
