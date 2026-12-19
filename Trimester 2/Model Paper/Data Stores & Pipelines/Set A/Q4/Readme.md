## **Question**

Assume a Kafka topic **clicks** received the following three messages within the same 10-second window:

**Input messages:**

```
home
product
home
```

**Spark code:**

```python
import org.apache.spark.sql.functions._
import spark.implicits._

val df = spark.readStream
  .format("kafka")
  .option("kafka.bootstrap.servers", "localhost:9092")
  .option("subscribe", "clicks")
  .load()

val clicks = df.selectExpr("CAST(value AS STRING) as page")
  .withColumn("ts", current_timestamp())

val counts = clicks
  .groupBy(
    window($"ts", "10 seconds"),
    $"page"
  )
  .count()
  .orderBy("page")

val query = counts.writeStream
  .outputMode("complete")
  .format("console")
  .start()
```

**a)** Assuming all three messages fall into the same 10-second window, what is the output for each page and count? (You can ignore the exact window start/end times.) **(7 Marks)**

**b)** Briefly explain why the output has those counts for home and product based on how the `groupBy(window($"ts", "10 seconds"), $"page")` works. **(3 Marks)**

## **Answer**

### **a) Expected output (7 Marks)**

Since all three messages arrive within the same 10-second window, Spark groups the messages by their page names and calculates the number of occurrences.

**Input data:**

| Message | Page    | Window   |
| ------- | ------- | -------- |
| 1       | home    | Window 1 |
| 2       | product | Window 1 |
| 3       | home    | Window 1 |

**Expected console output:**

| Window   | Page    | Count |
| -------- | ------- | ----- |
| Window 1 | home    | 2     |
| Window 1 | product | 1     |

The `home` page appears twice, while the `product` page appears once.

### **b) Explanation (3 Marks)**

The `groupBy()` function groups incoming messages based on two conditions: the 10-second time window and the page name.

| Function                      | Explanation                                                   |
| ----------------------------- | ------------------------------------------------------------- |
| `window($"ts", "10 seconds")` | Groups messages into 10-second time intervals.                |
| `$"page"`                     | Groups messages having the same page name within each window. |
| `.count()`                    | Counts the number of messages in each group.                  |
| `.orderBy("page")`            | Sorts the results alphabetically by page name.                |
| `.outputMode("complete")`     | Displays the entire aggregated result after each trigger.     |

**Visual representation:**
<img width="679" height="416" alt="image" src="https://github.com/user-attachments/assets/3f5bedb3-cf6d-4c36-8e86-30c506a8318d" />

**Conclusion:** Since all three messages belong to the same time window, Spark creates two groups based on their page names. Therefore, the count for `home` is **2**, and the count for `product` is **1**.
