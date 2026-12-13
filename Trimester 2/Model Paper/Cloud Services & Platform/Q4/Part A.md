### Q4 (10 Marks)

#### (a) How Five DevOps Stages Improve Software Quality (5 Marks)

1. **Build**
* Compiles code, resolves dependencies, and packages artifacts automatically from version control in a repeatable environment.
* **Quality impact:** Eliminates "works on my machine" discrepancies and catches broken imports, syntax issues, and dependency conflicts immediately.


2. **Testing**
* Runs automated unit, integration, API, and regression tests (plus optional security/lint checks) on every change.
* **Quality impact:** Catches functional regressions and edge-case bugs early before code reaches staging or production, keeping defect rates low.


3. **Deployment**
* Automates provisioning, configuration, and rollout of build artifacts to target environments (using strategies like rolling, blue/green, or canary deployments).
* **Quality impact:** Removes error-prone manual deployment steps, enforces consistent environment configuration, and enables fast rollbacks if a release behaves unexpectedly.


4. **Monitoring**
* Tracks system metrics, application performance, error rates, and logs continuously in live environments.
* **Quality impact:** Surfaces performance bottlenecks, memory leaks, or silent failures quickly—often before users report widespread outages.


5. **Feedback**
* Routes telemetry, alerts, incident postmortems, and user/stakeholder insights back to developers and product teams.
* **Quality impact:** Closes the loop so teams fix root causes, harden fragile components, and refine requirements in upcoming iterations.



---

#### (b) Handling a CI Pipeline Failure During Automated Testing (5 Marks)

1. **Should the deployment continue? Why?**
* **No.** Deployment must stop immediately (block progression to staging/production).
* **Why:** A failing test indicates broken functionality, a regression, or an unmet requirement. Shipping unverified code risks production outages, corrupted data, degraded user experience, and costly emergency rollbacks.


2. **What should the developer do next?**
* Inspect the CI build logs and test failure output to reproduce the failure locally.
* Diagnose whether the issue comes from the new code change, an outdated test assertion, or a flaky/environment issue.
* Fix the root cause (or update invalid tests intentionally), run the test suite locally, and push a new commit to the branch to re-trigger the CI pipeline until all checks pass.


3. **Why are automated tests important before deployment?**
* They provide **fast, consistent, and repeatable verification** on every commit without relying on slow or error-prone manual checks.
* They act as a **quality gate** that catches regressions early when changes are small and easy to debug, protecting production stability and giving teams confidence to release frequently.
