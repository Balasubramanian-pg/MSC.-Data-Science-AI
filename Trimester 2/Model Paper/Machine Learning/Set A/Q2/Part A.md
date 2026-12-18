## Q.2.2 Consider a binary classification problem where we have 50 positive examples and 50 negative examples. Compute the GINI index for this dataset. Give a short description of your interpretation of this value for this data

> **Callout:** This dataset is **perfectly balanced**: 50 positive and 50 negative.

### Step 1: Total examples

- Total = 50 + 50 = **100**
- Positive proportion = 50/100 = **0.5**
- Negative proportion = 50/100 = **0.5**

### Step 2: Gini index formula

- **Gini = 1 − (p₁² + p₂²)**
- Gini = 1 − (0.5² + 0.5²)
- Gini = 1 − (0.25 + 0.25)
- Gini = 1 − 0.50
- **Gini = 0.50**

> **Callout:** **Answer: Gini index = 0.50**

### Interpretation

- A Gini value of **0.5** means the dataset is **maximally impure** for a binary classification problem.
- The classes are **equally mixed**: 50% positive and 50% negative.
- A node with this value is **not pure** — it does not favor one class over the other.
- For binary classification, Gini ranges from **0 to 0.5**:
  - **0** = pure node (all examples same class)
  - **0.5** = maximum impurity (perfectly balanced classes)

> **Callout:** This is the **worst-case / most mixed** Gini value for a two-class dataset. It means the data is **perfectly balanced** and gives **no class preference** at this node.
