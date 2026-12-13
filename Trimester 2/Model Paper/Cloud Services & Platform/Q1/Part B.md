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
* Because NAT traffic is outbound-initiated, external servers can only reply to active connections started by the private instance; outside users cannot initiate new inbound connections directly to the private 
