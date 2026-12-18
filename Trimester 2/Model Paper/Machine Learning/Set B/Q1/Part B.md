## 1 (b) A Decision Tree classifier is being used to predict whether an online transaction is fraudulent based on transaction amount, device type, location mismatch and account age.

### (i) Explain how a Decision Tree chooses a split and how information gain or Gini impurity helps identify a useful feature. [3 Marks]

> **Callout:** A Decision Tree splits data by choosing the feature and threshold that make the child groups **purer**.

- The tree starts with all training transactions at the **root node**.
- At each node, it tests possible **splits** using the available features.
- Example splits:
  - **Transaction amount > 500**
  - **Device type = New**
  - **Location mismatch = Yes**
  - **Account age < 30 days**
- For each possible split, the tree measures how well the split separates **fraudulent** from **non-fraudulent** transactions.
- It chooses the split that gives the **best separation**.
- This is done using a **purity measure** such as **Information Gain** or **Gini Impurity**.

### Information Gain

- **Information Gain** measures how much **uncertainty decreases** after a split.
- **Higher information gain = better split**.
- The tree prefers the feature that reduces uncertainty the most.

> **Callout:** Information Gain: **big reduction in uncertainty = useful feature**.

### Gini Impurity

- **Gini Impurity** measures how **mixed** the classes are in a node.
- **Lower Gini = purer node**.
- The tree chooses the split that gives the **largest reduction in Gini impurity**.
- Gini = 0 means the node is **pure** — all transactions are one class.
- Gini = 0.5 means the node is **maximally mixed** for binary classification.

> **Callout:** Gini: **lower impurity = better split**.

### Simple example

- Suppose splitting by **Location mismatch** gives child nodes that are mostly fraud vs mostly non-fraud.
- Splitting by **Transaction amount** gives child nodes that are still very mixed.
- The tree will prefer **Location mismatch** because it gives **higher information gain** or **lower Gini impurity**.

> **Callout:** Final answer: **The tree tries possible splits and chooses the one that best separates the classes, using Information Gain or Gini Impurity to measure purity.**

---

### (ii) The tree classifies nearly all training transactions correctly but makes many errors on new transactions. Explain the likely problem and describe two ways to reduce it. [4 Marks]

> **Callout:** Likely problem = **overfitting**.

### Likely problem

- The tree performs **very well on training data**.
- But it performs **poorly on new/test data**.
- This is the classic sign of **overfitting**.
- The tree has learned **too many specific details and noise** in the training data.
- It has become **too complex**.
- It may have very **deep branches** and **small leaf nodes**.
- It memorizes training transactions instead of learning general fraud patterns.

> **Callout:** Overfitting = **memorized training data, poor generalization**.

### Two ways to reduce overfitting

#### 1. Pre-pruning / early stopping

- Limit how much the tree can grow.
- Set a **maximum depth**.
- Set a **minimum number of samples per split**.
- Set a **minimum number of samples per leaf**.
- Set a **minimum impurity decrease** required for a split.
- This stops the tree from creating tiny, overly specific branches.

> **Callout:** Pre-pruning = **stop the tree before it becomes too complex**.

#### 2. Post-pruning

- Let the tree grow fully.
- Then **remove or simplify branches** that do not improve performance on validation data.
- This reduces complexity and improves generalization.
- Examples: **cost-complexity pruning**, **reduced-error pruning**.

> **Callout:** Post-pruning = **grow first, then cut weak branches**.

### Other helpful methods

- Use **cross-validation** to tune tree depth and pruning settings.
- Use a **validation set** to check generalization.
- Use **more training data** if possible.
- Use an **ensemble method** such as Random Forest to reduce variance.

> **Callout:** Final answer: **The problem is overfitting. Reduce it with pre-pruning (max depth, min samples) or post-pruning (remove weak branches), and tune using validation/cross-validation.**

---

### (iii) Explain how a Decision Tree's decision path can help an analyst communicate a prediction. State one limitation of this interpretability. [3 Marks]

> **Callout:** A decision path is the **sequence of if/else rules** from the root to a leaf.

### How the decision path helps communicate a prediction

- The decision path shows **why** the tree made a prediction.
- It lists the **conditions** that led to the final leaf.
- Example path:
  - **Location mismatch = Yes**
  - **Account age < 30 days**
  - **Transaction amount > 500**
  - → **Predicted: Fraudulent**
- An analyst can explain this to a business user in **simple rule form**.
- It helps with **transparency** and **trust**.
- It can help identify **which features influenced the decision**.
- It supports **auditing** and **case review** for fraud decisions.

> **Callout:** Decision path = **human-readable explanation of the prediction**.

### One limitation of this interpretability

- The path shows **correlation/conditions**, not **causation**.
- A deep tree can produce a path that is **too long and complex** for a human to follow easily.
- The tree may be **unstable**: small data changes can change the path.
- Different trees can give different explanations.
- The path explains the **model’s logic**, but it may not reflect the **true real-world reason** for fraud.

> **Callout:** Limitation: **The path explains the tree’s decision, not necessarily the real cause; deep trees can be hard to interpret and unstable.**

### Final answer

> **Callout:** A decision path communicates a prediction as a clear set of if/else conditions. But interpretability is limited because the path may be complex, unstable, and does not prove causation.
