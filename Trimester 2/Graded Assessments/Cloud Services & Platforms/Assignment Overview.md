# AWS Serverless File Processing Pipeline — Assignment Overview

Here is a clear, step-by-step action checklist for your AWS Serverless Data Processing Pipeline assignment, followed by a complete technical validation of the baseline Lambda script.
## Part 1: Step-by-Step Action Checklist

Keep all resources inside the **exact same AWS Region** (such as `us-east-1` or `ap-south-1`) so S3 event notifications, Lambda triggers, DynamoDB tables, and CloudWatch logs connect seamlessly.
### Step 1: IAM User Setup (Part A)

1. Sign in to the AWS Console using your **Root User**, open **IAM → Users → Create user**, and set the username to **`Assignment`**.
![Pasted image 20261117223159.png](Assets/Pasted%20image%2020261117223159.png)
2. Select **Provide user access to the AWS Management Console** → choose _I want to create an IAM user_ → set a custom password.
    ![Pasted image 20261117223247.png](Assets/Pasted%20image%2020261117223247.png)    
3. On the permissions step, select **Attach policies directly → Create policy → JSON**, paste a least-privilege policy granting only the permissions required for S3, Lambda, DynamoDB, CloudWatch Logs, and `iam:PassRole` (see JSON below), and attach it to `Assignment`:
    
![Pasted image 20261117223402.png](Assets/Pasted%20image%2020261117223402.png)

```JSON
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "S3PipelineAccess",
      "Effect": "Allow",
      "Action": [
        "s3:CreateBucket",
        "s3:ListAllMyBuckets",
        "s3:ListBucket",
        "s3:GetBucketLocation",
        "s3:PutObject",
        "s3:GetObject",
        "s3:PutBucketNotification",
        "s3:GetBucketNotification"
      ],
      "Resource": "*"
    },
    {
      "Sid": "LambdaPipelineAccess",
      "Effect": "Allow",
      "Action": [
        "lambda:CreateFunction",
        "lambda:UpdateFunctionCode",
        "lambda:UpdateFunctionConfiguration",
        "lambda:GetFunction",
        "lambda:ListFunctions",
        "lambda:AddPermission",
        "lambda:GetPolicy"
      ],
      "Resource": "*"
    },
    {
      "Sid": "DynamoDBPipelineAccess",
      "Effect": "Allow",
      "Action": [
        "dynamodb:CreateTable",
        "dynamodb:DescribeTable",
        "dynamodb:ListTables",
        "dynamodb:Scan",
        "dynamodb:Query",
        "dynamodb:GetItem",
        "dynamodb:PutItem"
      ],
      "Resource": "*"
    },
    {
      "Sid": "CloudWatchLogsReadAccess",
      "Effect": "Allow",
      "Action": [
        "logs:DescribeLogGroups",
        "logs:DescribeLogStreams",
        "logs:GetLogEvents",
        "logs:FilterLogEvents"
      ],
      "Resource": "*"
    },
    {
      "Sid": "IAMRoleManagement",
      "Effect": "Allow",
      "Action": [
        "iam:CreateRole",
        "iam:AttachRolePolicy",
        "iam:PutRolePolicy",
        "iam:GetRole",
        "iam:ListRoles",
        "iam:GetUser",
        "iam:ListAttachedUserPolicies",
        "iam:ListUserPolicies"
      ],
      "Resource": "*"
    },
    {
      "Sid": "ScopedPassRoleToLambda",
      "Effect": "Allow",
      "Action": "iam:PassRole",
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "iam:PassedToService": "lambda.amazonaws.com"
        }
      }
    }
  ]
}
```

4. **Take Screenshot 1 & 2:** Capture the `Assignment` user summary page (showing user details and console access) and the **Permissions** tab showing your attached policy.
![Pasted image 20261117223600.png](Assets/Pasted%20image%2020261117223600.png)![Pasted image 20261117223659.png](Assets/Pasted%20image%2020261117223659.png)![Pasted image 20261117223712.png](Assets/Pasted%20image%2020261117223712.png)![Pasted image 20261117223739.png](Assets/Pasted%20image%2020261117223739.png)![Pasted image 20261117223802.png](Assets/Pasted%20image%2020261117223802.png)![Pasted image 20261117223954.png](Assets/Pasted%20image%2020261117223954.png)
Created the Policy
![Pasted image 20261117224248.png](Assets/Pasted%20image%2020261117224248.png)
![Pasted image 20261117224303.png](Assets/Pasted%20image%2020261117224303.png)
5. **Sign out of the Root account** completely and sign back in using the **IAM sign-in URL** with the `Assignment` user.
    ![Pasted image 20261117224403.png](Assets/Pasted%20image%2020261117224403.png)![Pasted image 20261117224425.png](Assets/Pasted%20image%2020261117224425.png)![Pasted image 20261117224454.png](Assets/Pasted%20image%2020261117224454.png)Successfully assigned Permission
    ![Pasted image 20261117224532.png](Assets/Pasted%20image%2020261117224532.png)
      
    

### Step 2: Architecture Diagram & Explanation (Part B)

1. Build a clean left-to-right diagram in [draw.io](https://www.drawio.com/) or Microsoft Word illustrating: `IAM User (Assignment)` → `Amazon S3 Bucket` → `AWS Lambda (Trigger)` → `Amazon CloudWatch Logs` + `Amazon DynamoDB (FileProcessingMetadata)` alongside the `IAM Execution Role`.
    
      
    
2. Write a concise explanation covering:
    
      
    - **Service Interactions:** How S3 `s3:ObjectCreated:*` events invoke Lambda, how Lambda reads the CSV via `boto3`, logs JSON metrics to CloudWatch via `stdout`, and writes items to DynamoDB via `put_item`.
        
          
        
    - **Security Enforcement:** Two-tier least-privilege isolation (`Assignment` user for console operations without Root access + a dedicated IAM Execution Role for Lambda so zero access keys are hardcoded) and S3 _Block all public access_.
        
          
        
    - **Why Event-Driven Design:** Zero idle server cost, automatic scaling on upload bursts, and loose decoupling between storage and compute (plus brief mention of memory/timeout trade-offs).
        
          
        

### Step 3: Provision DynamoDB, S3, and Lambda (Part C)

1. **DynamoDB (`Part C.3`):**
    - Open **DynamoDB → Tables → Create table**.
        ![Pasted image 20261117231017.png](Assets/Pasted%20image%2020261117231017.png)
    - **Table name:** `FileProcessingMetadata` (must match the script string character-for-character).        
    - **Partition key:** `file_name` (Type: **String**).
        ![Pasted image 20261117231148.png](Assets/Pasted%20image%2020261117231148.png)
    - Leave default settings and create the table. Confirm it initially has **0 items**.
	    ![Pasted image 20261117231231.png](Assets/Pasted%20image%2020261117231231.png)
        
2. **S3 (`Part C.1`):**
      ![Pasted image 20261117231346.png](Assets/Pasted%20image%2020261117231346.png)
    - Open **S3 → Create bucket** and enter a globally unique lowercase bucket name (e.g., `msc-dsai-pipeline-balasubramanianpg-2026`).
        ![Pasted image 20261117231436.png](Assets/Pasted%20image%2020261117231436.png)
    - Keep **Block all public access** enabled and create the bucket.
        ![Pasted image 20261117231517.png](Assets/Pasted%20image%2020261117231517.png)
        ![Pasted image 20261117231543.png](Assets/Pasted%20image%2020261117231543.png)
```embed
title: "Amazon Web Services Sign-In"
image: ""
description: ""
url: "https://591019227611-vpri7pt6.ap-southeast-2.console.aws.amazon.com/s3/buckets/msc-dsai-pipeline-balasubramanianpg-2026?region=ap-southeast-2&tab=objects"
favicon: ""
```

![Pasted image 20261117231723.png](Assets/Pasted%20image%2020261117231723.png)


3. **Lambda (`Part C.2`):**
    - Open **Lambda → Create function → Author from scratch**.
        ![Pasted image 20261117231808.png](Assets/Pasted%20image%2020261117231808.png)![Pasted image 20261117232235.png](Assets/Pasted%20image%2020261117232235.png)
    - **Function name:** `ProcessCSVMetadata` | **Runtime:** `Python 3.12` (or `3.11`).
      ![Pasted image 20261117232321.png](Assets/Pasted%20image%2020261117232321.png)
    - Under _Change default execution role_, select **Create a new role with basic Lambda permissions** (this automatically grants CloudWatch Logs permissions).
      ![Pasted image 20261117232629.png](Assets/Pasted%20image%2020261117232629.png)
		![Pasted image 20261117232956.png](Assets/Pasted%20image%2020261117232956.png)
    - Open the newly created role in **Configuration → Permissions** (click the role link) and attach scoped permissions for S3 read (`s3:GetObject` / `AmazonS3ReadOnlyAccess`) and DynamoDB write (`dynamodb:PutItem` / `AmazonDynamoDBFullAccess`).
        
      ![Pasted image 20261117233417.png](Assets/Pasted%20image%2020261117233417.png)![Pasted image 20261117233520.png](Assets/Pasted%20image%2020261117233520.png)
      ![Pasted image 20261117233554.png](Assets/Pasted%20image%2020261117233554.png)
	    User permisssions
	![Pasted image 20261117233847.png](Assets/Pasted%20image%2020261117233847.png)
    - Paste the baseline Python script into the **Code** editor and click **Deploy**.
        ```python
        import json
        import boto3
        import datetime
        import csv
        import io
        import os

        # ---------------------------------------------------------------------------
        # 1. INITIALIZE AWS CLIENTS OUTSIDE THE HANDLER
        #    Initializing outside lambda_handler reuses connections across warm
        #    invocations, reducing latency and API overhead.
        # ---------------------------------------------------------------------------
        s3_client = boto3.client('s3')                          # Low-level client to read files from S3
        dynamodb = boto3.resource('dynamodb')                   # High-level resource to interact with DynamoDB
        table = dynamodb.Table('FileProcessingMetadata')        # Target DynamoDB table (must already exist)


        def lambda_handler(event, context):
            """
            Triggered automatically whenever a new file is uploaded to the S3 bucket.
            Reads the CSV file, counts rows and columns, logs metrics to CloudWatch,
            and saves the metadata record into DynamoDB.
            """
            # -----------------------------------------------------------------------
            # 2. EXTRACT FILE DETAILS FROM THE S3 EVENT PAYLOAD
            #    S3 sends a JSON 'event' containing metadata about the uploaded file.
            # -----------------------------------------------------------------------
            record = event['Records'][0]
            bucket_name = record['s3']['bucket']['name']        # Name of the S3 bucket
            file_key = record['s3']['object']['key']            # Uploaded file name (e.g., 'sales_data.csv')
            file_size = record['s3']['object']['size']          # File size in bytes

            # Extract file extension (e.g., '.csv') and generate a UTC ISO timestamp
            file_extension = os.path.splitext(file_key)[1].lower()
            timestamp = datetime.datetime.utcnow().isoformat()

            rows = None
            columns = None

            # -----------------------------------------------------------------------
            # 3. VALIDATE FILE TYPE (REJECT NON-CSV FILES)
            # -----------------------------------------------------------------------
            if file_extension != '.csv':
                print(f"Unsupported file type: {file_extension}")
                return {"statusCode": 400, "body": "Only CSV files are supported"}

            # -----------------------------------------------------------------------
            # 4. DOWNLOAD & PARSE THE CSV FILE IN MEMORY
            # -----------------------------------------------------------------------
            response = s3_client.get_object(Bucket=bucket_name, Key=file_key)
            content = response['Body'].read().decode('utf-8')   # Read raw bytes and decode as UTF-8 text
            csv_reader = csv.reader(io.StringIO(content))       # Wrap string in StringIO so csv.reader can parse it

            data = list(csv_reader)                             # Convert all rows into a Python list of lists
            rows = len(data) - 1 if len(data) > 1 else 0        # Subtract 1 for the header row to get data row count
            columns = len(data[0]) if data else 0               # Count columns from the header row (row 0)

            # -----------------------------------------------------------------------
            # 5. LOG METRICS TO AMAZON CLOUDWATCH
            #    Everything printed via print() in Lambda is automatically sent to
            #    CloudWatch Logs under /aws/lambda/ProcessCSVMetadata.
            # -----------------------------------------------------------------------
            log_message = {
                "file_name": file_key,
                "file_type": file_extension,
                "file_size_bytes": file_size,
                "rows": rows,
                "columns": columns,
                "processed_at": timestamp
            }

            print("Processed File Metrics:", json.dumps(log_message))

            # -----------------------------------------------------------------------
            # 6. PERSIST METADATA INTO AMAZON DYNAMODB
            #    Writes one item to 'FileProcessingMetadata' using 'file_name' as PK.
            # -----------------------------------------------------------------------
            table.put_item(
                Item={
                    "file_name": file_key,
                    "processed_at": timestamp,
                    "file_type": file_extension,
                    "file_size_bytes": file_size,
                    "rows": rows,
                    "columns": columns
                }
            )

            # Return HTTP 200 status confirming successful processing
            return {
                "statusCode": 200,
                "body": json.dumps(log_message)
            }
        ```
        
    - Click **+ Add trigger** → choose **S3** → select your bucket → Event types: **All object create events (`s3:ObjectCreated:*`)** → acknowledge the recursive invocation checkbox → click **Add**.
          
    - **Take Screenshot 3:** Capture the Lambda _Function overview_ showing **S3 added as a trigger**.
       ![Pasted image 20261117233649.png](Assets/Pasted%20image%2020261117233649.png) 
### Step 4: Upload CSVs & Validate Outputs (Parts C.1, C.3 & D)

1. Prepare 2 small, valid `.csv` files with a header row and clean filenames **without spaces** (e.g., `sales_data.csv` and `customers.csv`).
    
2. Upload both `.csv` files to your S3 bucket.
    - **Take Screenshot 4:** Capture the S3 bucket **Objects** tab showing the uploaded `.csv` files.
    ![Pasted image 20261117234110.png](Assets/Pasted%20image%2020261117234110.png)           ![Pasted image 20261117234145.png](Assets/Pasted%20image%2020261117234145.png)
3. Open **CloudWatch → Log groups → `/aws/lambda/ProcessCSVMetadata`** → open the latest log stream.
    ![Pasted image 20261117234259.png](Assets/Pasted%20image%2020261117234259.png)
      
    - **Take Screenshot 5:** Capture the `Processed File Metrics: {...}` log line showing `file_name`, `rows`, `columns`, and `processed_at`.
        
        ![Pasted image 20261117234351.png](Assets/Pasted%20image%2020261117234351.png)![Pasted image 20261117234423.png](Assets/Pasted%20image%2020261117234423.png)  
1. Open **DynamoDB → Tables → `FileProcessingMetadata` → Explore table items**.
    ![Pasted image 20261117234542.png](Assets/Pasted%20image%2020261117234542.png)
      
    - **Take Screenshot 6:** Capture the populated items in the table.
        
          
        

### Step 5: Assemble & Export Final PDF

- Compile Parts A–D and all 6 screenshots into a single, clearly labeled PDF (**maximum 5 pages**) and upload it to the LMS before **5th December 2026**.
    
      
    

## Part 2: Technical Validation of the Baseline Lambda Script

**Verdict: The provided baseline script is syntactically valid and will execute cleanly in AWS Lambda (`Python 3.11` / `3.12`) without requiring code changes, provided specific operational conditions are met.**

  

### What Works Out-of-the-Box

- **Client & Resource Initialization:** `boto3` is pre-installed in all Python Lambda runtimes. Initializing `s3_client` and `dynamodb.Table('FileProcessingMetadata')` outside `lambda_handler` follows AWS best practices by reusing connections across warm invocations.
    
      
    
- **Metric Calculation:**
    
      
    - `rows = len(data) - 1 if len(data) > 1 else 0` accurately subtracts 1 for the header row and safely returns `0` for empty or header-only files.
        
          
        
    - `columns = len(data[0]) if data else 0` safely handles empty files without raising an `IndexError`.
        
          
        
- **Observability & Persistence:** `print("Processed File Metrics:", json.dumps(log_message))` writes structured JSON directly to CloudWatch Logs, and `table.put_item(...)` maps cleanly to the `file_name` (String) partition key and numeric fields (`file_size_bytes`, `rows`, `columns`).
    
      
    

### Known Edge Cases & Operational Caveats to Watch Out For

Because the instructions state _"Use the provided baseline script (do not rewrite from scratch)"_, keep the script intact and avoid these pitfalls during testing:

  

|**Potential Failure Point**|**Why It Happens in the Baseline Code**|**How to Avoid It When Testing**|
|---|---|---|
|**`NoSuchKey` on filenames with spaces or `+`**|S3 event notifications URL-encode object keys (e.g., `my file.csv` arrives in `record['s3']['object']['key']` as `my+file.csv`), and the script does not call `urllib.parse.unquote_plus()`.|Name your test CSV files using only letters, numbers, and underscores (e.g., `sales_data.csv`, `employees_2026.csv`).|
|**`UnicodeDecodeError` on Windows/Excel CSVs**|`.decode('utf-8')` will fail if a CSV saved from Excel contains non-UTF-8 characters (like Windows-1252 `cp1252` symbols).|Save test CSVs in standard **UTF-8** encoding.|
|**Python 3.12 Deprecation Warning**|`datetime.datetime.utcnow()` emits a `DeprecationWarning` in Python 3.12+ (it still executes and returns a valid ISO timestamp, so it will not break your run).|Safe to ignore—it prints a warning line in CloudWatch alongside your metrics.|
|**Same Filename Overwrites in DynamoDB**|`file_name` is the sole partition key in `FileProcessingMetadata`. Uploading a second file with the exact same name overwrites the existing item.|Use distinct filenames for each test upload (e.g., `dataset_1.csv`, `dataset_2.csv`) so both items appear in your DynamoDB screenshot.|
|**Memory Limits on Large Files**|`response['Body'].read().decode('utf-8')` loads the entire file into Lambda RAM at once.|Keep test CSV files small (a few KB to a few MB) and use default 128 MB–256 MB Lambda memory.|

_(Note: Mentioning these exact baseline trade-offs—URL-encoded keys, in-memory reading, and partition-key overwrites—in your **Part B / Reflection** section is an easy way to earn full marks on the **Analysis and Reasoning (25%)** and **Reflection and Insight (15%)** rubric criteria.)_


```embed
title: "Amazon Web Services Sign-In"
image: ""
description: ""
url: "https://591019227611-vpri7pt6.us-east-1.console.aws.amazon.com/iam/home#/roles/details/PowerUserRole?section=permissions"
favicon: ""
```

```embed
title: "Amazon Web Services Sign-In"
image: ""
description: ""
url: "https://591019227611-vpri7pt6.ap-southeast-2.console.aws.amazon.com/dynamodbv2/home?region=ap-southeast-2#item-explorer?maximize=true&table=FileProcessingMetadata"
favicon: ""
```