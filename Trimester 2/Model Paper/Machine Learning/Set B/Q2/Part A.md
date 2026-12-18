## 2 (a) A vehicle-insurance provider wants to classify submitted claims as Fast-Track or Manual-Review using claim amount, vehicle age, repair estimate and number of previous claims. It proposes an IF–THEN rule system.

### (i) Write one sensible IF–THEN rule using the given attributes and identify its antecedent and consequent. [3 Marks]

> **Callout:** A rule has two parts: **IF = antecedent** and **THEN = consequent**.

### Sensible rule

- **IF** claim amount ≤ 2,000  
- **AND** repair estimate ≤ 2,500  
- **AND** number of previous claims = 0  
- **THEN** classify the claim as **Fast-Track**

### Identify the parts

- **Antecedent:**  
  - claim amount ≤ 2,000  
  - AND repair estimate ≤ 2,500  
  - AND number of previous claims = 0

- **Consequent:**  
  - **Fast-Track**

> **Callout:** **Antecedent = the condition. Consequent = the predicted class.**

### Why this rule is sensible

- Small claim amount and small repair estimate are **low-risk signs**.
- No previous claims is also a **low-risk sign**.
- Such claims are reasonable candidates for **Fast-Track**.
- Claims that do not meet these conditions can go to **Manual-Review**.

> **Callout:** This rule is simple, uses the given attributes, and matches the business idea of fast-tracking low-risk claims.

---

### (ii) Explain how rule priority or rule specificity can resolve situations in which multiple rules match the same claim. What fallback approach could be used when no rule applies? [3 Marks]

> **Callout:** Multiple rules may match the same claim. We need a **conflict-resolution method**.

### Rule priority

- Each rule is given a **priority order**.
- The rule with the **highest priority** is applied first.
- Lower-priority rules are ignored for that claim.
- Example:
  - Rule A: IF claim amount > 10,000 THEN Manual-Review — **high priority**
  - Rule B: IF number of previous claims = 0 THEN Fast-Track — **low priority**
  - If both match, **Rule A wins** because high-value claims need review.

> **Callout:** Rule priority = **“first rule in the list wins.”**

### Rule specificity

- The **most specific rule** wins.
- A specific rule has **more conditions** or **narrower conditions**.
- A general rule has fewer conditions.
- Example:
  - Rule A: IF claim amount ≤ 2,000 THEN Fast-Track — **general**
  - Rule B: IF claim amount ≤ 2,000 AND previous claims = 0 AND vehicle age < 5 THEN Fast-Track — **specific**
  - If both match, **Rule B wins** because it is more specific.

> **Callout:** Rule specificity = **“the rule with more conditions wins.”**

### Fallback when no rule applies

- Use a **default class**.
- In this workflow, a safe default is **Manual-Review**.
- Manual-Review is safer than Fast-Track because a human can check the claim.
- Other fallback options:
  - Send the claim to a **human expert**.
  - Use a **default rule** such as “IF no rule matches THEN Manual-Review.”
  - Use a **nearest-rule** or **voting** approach if available.

> **Callout:** Best fallback here: **if no rule applies, classify as Manual-Review.**

---

### (iii) Discuss two advantages and one limitation of using a rule-based classifier in this workflow. [4 Marks]

> **Callout:** Rule-based classifiers are **easy to explain**, but they can be **brittle**.

### Advantage 1: Easy to understand and explain

- Rules are written as **IF–THEN statements**.
- Business users can read and check them.
- Example: “Small claim + no previous claims → Fast-Track.”
- This supports **transparency** and **trust**.
- It is useful for **auditing** insurance decisions.

> **Callout:** Advantage: **clear, human-readable decisions.**

### Advantage 2: Easy to update with business knowledge

- The insurance company can **add or change rules** when policy changes.
- Example: change the Fast-Track limit from 2,000 to 2,500.
- No need to retrain a complex model.
- Experts can inject **domain knowledge** directly.
- This is useful for **compliance** and **business rules**.

> **Callout:** Advantage: **easy to modify and control.**

### Limitation: Rules can be brittle and incomplete

- Rules may **not cover all cases**.
- Many rules can **conflict** with each other.
- Rules may become **hard to maintain** when there are too many.
- They may **generalize poorly** to new patterns.
- A small change in data or thresholds can break performance.
- They cannot easily learn **complex interactions** unless many rules are written.

> **Callout:** Limitation: **rule systems can be rigid, incomplete, and hard to maintain.**

### Final answer

> **Callout:** A rule-based classifier is **interpretable and easy to update**, which is good for insurance claim triage. But it can be **brittle, incomplete, and conflict-prone**, so it needs good priority/specificity rules and a safe fallback such as **Manual-Review**.
