### Q1 (10 Marks)

#### (a) Purpose and Need of Core AWS Services for a Web Application (5 Marks)

1. **Amazon EC2 (Elastic Compute Cloud)**
* **Purpose:** Provides resizable virtual servers (instances) in the cloud to run application code, web servers, or backend services.
* **Why needed:** A web application needs compute capacity with control over the operating system, runtime environment, and scaling so it can process user requests and handle traffic spikes.


2. **Amazon VPC (Virtual Private Cloud)**
* **Purpose:** Provisions a logically isolated virtual network within AWS where you define your own IP address ranges, subnets, route tables, and network gateways.
* **Why needed:** It separates your application's network resources from other AWS tenants and lets you group components (such as public web tiers vs. private databases or backend servers) for security and traffic control.


3. **Security Group**
* **Purpose:** Acts as a stateful virtual firewall at the instance level that controls inbound and outbound network traffic based on protocols, ports, and source/destination IP ranges or security groups.
* **Why needed:** It restricts access so only authorized traffic—such as HTTP/HTTPS (ports 80/443) from the internet to web servers, or database traffic (e.g., port 3306/5432) from app servers—is allowed. Because it is stateful, return traffic for allowed connections is permitted automatically.


4. **Internet Gateway (IGW)**
* **Purpose:** A horizontally scaled, redundant VPC component that enables communication between resources inside a VPC and the public internet.
* **Why needed:** A VPC is isolated by default; without an Internet Gateway attached to the VPC and referenced in a public subnet's route table, instances with public IP addresses cannot reach or be reached from the internet.


5. **Amazon S3 (Simple Storage Service)**
* **Purpose:** An object storage service designed for high durability, availability, and scalability to store and retrieve files ("objects") such as static assets, media, backups, and user uploads.
* **Why needed:** Storing static files (images, CSS, JS, downloadable media) or backups on S3 offloads storage from EC2 instances, simplifies scaling, and provides durable, cost-effective storage independent of server lifecycles.



---

#### (b) Outbound Internet Access from a Private Subnet Without Inbound Exposure (5 Marks)

To allow instances in a **private subnet** to download software updates from the internet while blocking unsolicited inbound connections from outside users, use a **NAT Gateway** (or NAT instance) placed in a **public subnet**:

1. **Subnet & Gateway Setup:**
* Place the application servers in a **private subnet** (no public IP addresses; no direct route to an Internet Gateway).
* Place a **NAT Gateway** inside a **public subnet** that has a route to an **Internet Gateway (IGW)** and an Elastic IP address attached.


2. **Route Table Configuration:**
* Configure the **private subnet's route table** so default outbound traffic (`0.0.0.0/0`) is routed to the **NAT Gateway** ID.
* Ensure the **public subnet's route table** routes `0.0.0.0/0` to the **Internet Gateway**.


3. **Security Group & Network ACL Rules:**
* Keep the application instances' **Security Group** restrictive (no inbound rules allowing direct public internet traffic from `0.0.0.0/0`; allow outbound traffic to required update endpoints/ports).
* Because NAT traffic is outbound-initiated, external servers can only reply to active connections started by the private instance; outside users cannot initiate new inbound connections directly to the private instance.
