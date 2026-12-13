## (b) Handling a CI Pipeline Failure During Automated Testing (5 Marks)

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
