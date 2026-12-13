#### (b) Continuous Integration (CI) vs. Continuous Deployment (CD) and Pipeline Benefits (5 Marks)

| Aspect | Continuous Integration (CI) | Continuous Deployment (CD) |
| --- | --- | --- |
| **Core Focus** | Frequently merging code changes into a shared branch and automatically building + running unit/integration tests. | Automatically releasing every change that passes CI and testing stages all the way to **production** without manual approval. |
| **Trigger & End Point** | Triggered on commits/pull requests; ends with a verified build/artifact and test report. | Triggered after successful CI/validation; ends with live deployment to production servers or environments. |
| **Relation to "Continuous Delivery"** | Prerequisite stage focused on integration and automated verification. | Extends Continuous Delivery by removing manual release gates for production rollout. |

* **Key Advantage of CI/CD Pipelines:** **Faster, safer releases with earlier bug detection.** Because code is integrated, built, and tested automatically on every change, defects are caught in small batches soon after they are written—reducing integration conflicts, manual release toil, and downtime risk.

