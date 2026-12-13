### Q3 (10 Marks)

#### (a) AWS Architecture for an Image-Sharing Application (6 Marks)

| Requirement | Recommended AWS Service | Justification |
| --- | --- | --- |
| **Store uploaded images** | **Amazon S3** | Provides highly durable, virtually unlimited object storage for large binary image files, integrates easily with web/mobile clients, and supports lifecycle rules and static/CDN delivery. |
| **Run application servers** | **Amazon EC2** (or **Amazon ECS** / **AWS Elastic Beanstalk**) | Hosts the backend API and web tier with configurable compute capacity, OS/runtime control, and easy horizontal scaling behind a load balancer. |
| **Store user profile information** | **Amazon DynamoDB** (or **Amazon RDS**) | Offers low-latency, scalable storage for structured user profiles, account metadata, and social relationships (DynamoDB for flexible key-value/NoSQL scale; RDS for relational integrity and complex joins). |
| **Monitor CPU usage** | **Amazon CloudWatch** | Collects real-time compute metrics (such as EC2 CPU utilization), sets threshold alarms, and triggers scaling or notification actions. |
| **Automatically execute code when an image is uploaded** | **AWS Lambda** | Runs event-driven serverless code automatically in response to an S3 `ObjectCreated` event—ideal for generating thumbnails, extracting metadata, or moderating images without managing idle servers. |
| **Store application logs** | **Amazon CloudWatch Logs** (or **Amazon S3**) | Centralizes, indexes, and retains application and server logs for troubleshooting and auditing (CloudWatch Logs for real-time search/alerts; S3 for long-term archival). |
