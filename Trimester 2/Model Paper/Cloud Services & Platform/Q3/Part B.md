#### (b) Key Differences: Docker Container vs. Virtual Machine & Amazon EBS vs. Amazon S3 (4 Marks)

##### 1. Docker Container vs. Virtual Machine (Any Two Differences)

* **OS Kernel & Isolation:** A **Virtual Machine (VM)** runs a full guest operating system with its own kernel on top of a hypervisor, giving stronger hardware-level isolation. A **Docker container** shares the host OS kernel and isolates processes/namespaces, making containers much lighter and faster to start.
* **Resource Overhead & Footprint:** **VMs** typically require gigabytes of storage and noticeable RAM/CPU overhead for each guest OS. **Containers** package only the application code, runtime, and dependencies, resulting in smaller image sizes and higher density per host.

##### 2. Amazon EBS vs. Amazon S3 (Any Two Differences)

* **Storage Model & Access Pattern:** **Amazon EBS (Elastic Block Store)** provides raw **block storage** volumes that attach to a single EC2 instance like a virtual hard drive (supporting file systems, OS boots, and random read/write I/O). **Amazon S3** is **object storage** accessed over HTTP/S APIs where files are stored as objects with metadata and unique keys.
* **Sharing & Scaling:** A standard **EBS** volume is tied to a specific Availability Zone and generally mounts to one EC2 instance at a time, scaling by resizing volumes or attaching additional disks. **S3** is accessible over the network from anywhere (with proper permissions) and scales automatically without provisioning disk size or managing file systems.

