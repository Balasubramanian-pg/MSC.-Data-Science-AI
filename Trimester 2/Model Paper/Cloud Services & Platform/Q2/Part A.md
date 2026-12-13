### Q2 (10 Marks)

#### (a) Core Git Commands and Practical Examples (5 Marks)

1. **`git clone`**
* **Purpose:** Copies an existing remote Git repository (including its commit history, branches, and files) onto your local machine and configures `origin` pointing to the remote URL.
* **Practical Example:** Starting work on a team repository hosted on GitHub:
```bash
git clone https://github.com/company/web-app.git

```




2. **`git commit`**
* **Purpose:** Records staged changes from the index into the local repository history as a permanent snapshot with a descriptive commit message and author metadata.
* **Practical Example:** After staging modified files (`git add`), saving the snapshot locally:
```bash
git commit -m "Add login form validation"

```




3. **`git push`**
* **Purpose:** Uploads local commits and branch updates to a remote repository (such as GitHub or GitLab) so teammates and CI/CD pipelines can access them.
* **Practical Example:** Publishing a local `feature/login` branch to `origin`:
```bash
git push -u origin feature/login

```




4. **`git pull`**
* **Purpose:** Fetches changes from a remote tracking branch and merges (or rebases) them into your current local branch so your working copy stays up to date.
* **Practical Example:** Syncing your local `main` branch with the latest remote changes before starting new work:
```bash
git pull origin main

```




5. **`git branch`**
* **Purpose:** Lists, creates, renames, or deletes branches so developers can isolate features, bug fixes, or experiments without destabilizing the main codebase.
* **Practical Example:** Creating a new branch named `feature/search-filter`:
```bash
git branch feature/search-filter

```
