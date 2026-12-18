## Q.3 Consider a dataset with the following attributes: age (numeric), gender (binary), income (numeric), education level (categorical), and occupation (categorical). Assume that you have generated a set of rules using a rule-based classifier. The rules are:

Rule 1: If age <= 35 and gender = Male and education level = Bachelor's degree, then the predicted class is Class A.

Rule 2: If age > 35 and gender = Female and occupation = Executive, then the predicted class is Class B.

Rule 3: If age <= 30 and income >= 50000, then the predicted class is Class A.

Rule 4: If age > 30 and age <= 40 and gender = Female, then the predicted class is Class B.

Rule 5: If age > 40 and income < 30000 and education level = High school, then the predicted class is Class C.

### (a) Calculate the coverage and accuracy for each rule. [5 marks]

> **Callout:** **Important:** The question gives the rules and attributes, but it does **not** give the actual dataset records or counts.  
> So **numeric coverage and accuracy cannot be calculated** from the information given. Any exact numbers would be invented.

### What you need to calculate coverage and accuracy

- Let **N** = total number of examples in the dataset.
- For each rule **r**:
  - **Cᵣ** = number of examples that satisfy the rule’s “IF” part.
  - **Tᵣ** = number of those covered examples whose actual class equals the rule’s predicted class.

Then:

- **Coverage = Cᵣ / N**
- **Accuracy = Tᵣ / Cᵣ**

> **Callout:** Coverage tells **how often the rule applies**.  
> Accuracy tells **how often the rule is correct when it applies**.

### Rule-by-rule calculation template

| Rule | Covered examples count | Correctly classified covered examples | Coverage | Accuracy |
|---|---:|---:|---|---|
| Rule 1 | C₁ = count(age ≤ 35 AND gender = Male AND education = Bachelor's) | T₁ = count(same AND class = A) | C₁ / N | T₁ / C₁ |
| Rule 2 | C₂ = count(age > 35 AND gender = Female AND occupation = Executive) | T₂ = count(same AND class = B) | C₂ / N | T₂ / C₂ |
| Rule 3 | C₃ = count(age ≤ 30 AND income ≥ 50000) | T₃ = count(same AND class = A) | C₃ / N | T₃ / C₃ |
| Rule 4 | C₄ = count(age > 30 AND age ≤ 40 AND gender = Female) | T₄ = count(same AND class = B) | C₄ / N | T₄ / C₄ |
| Rule 5 | C₅ = count(age > 40 AND income < 30000 AND education = High school) | T₅ = count(same AND class = C) | C₅ / N | T₅ / C₅ |

> **Callout:** If **Cᵣ = 0**, the rule covers no examples, so accuracy is **undefined / not applicable**.

### Simple example of how to fill the table

- Suppose **N = 200**.
- If Rule 3 covers **40** examples and **32** of them are actually Class A:
  - Coverage = 40 / 200 = **0.20 = 20%**
  - Accuracy = 32 / 40 = **0.80 = 80%**

> **Callout:** The same method must be used for each rule, but the actual counts must come from the dataset.

### Final answer for part (a)

- **Coverage and accuracy cannot be numerically computed without the dataset counts.**
- The correct formulas are:
  - **Coverage(r) = covered examples / total examples**
  - **Accuracy(r) = correctly classified covered examples / covered examples**

> **Callout:** In an exam, state clearly: **“Numerical values cannot be calculated because the dataset is not provided; the formulas and required counts are as follows.”**

---

### (b) Assess the quality of the rules based on their coverage and accuracy. [5 marks]

> **Callout:** A good rule should have **good coverage and good accuracy**. But these two often trade off.

### How to judge rule quality

- **High coverage + high accuracy** = **best rule**.
  - It applies to many examples and is usually correct.
- **High accuracy + low coverage** = **precise but rare rule**.
  - It is reliable when used, but it does not help much overall.
- **High coverage + low accuracy** = **broad but unreliable rule**.
  - It applies to many examples but makes many mistakes.
- **Low coverage + low accuracy** = **poor rule**.
  - It is rare and unreliable; usually should be removed.

> **Callout:** Coverage alone is not enough. Accuracy alone is not enough. A useful rule needs a good balance.

### Quality assessment based only on rule structure

Since no dataset is given, we can only comment on the **structure** of the rules:

- **Rule 1**: Has **3 conditions**. Likely **moderate coverage**. Accuracy unknown. It is fairly specific.
- **Rule 2**: Has **3 conditions**. Likely **low to moderate coverage** because it requires female + executive + age > 35. Accuracy unknown.
- **Rule 3**: Has only **2 conditions**. Likely **higher coverage** than the 3-condition rules. Accuracy unknown. Because it is broader, it may be less precise.
- **Rule 4**: Has **3 conditions** including an age range. Likely **moderate coverage**. Accuracy unknown.
- **Rule 5**: Has **3 conditions** including income and education. Likely **low coverage** because it is very specific. Accuracy unknown.

> **Callout:** These are only structural comments. The real quality must be judged using the actual **coverage and accuracy values** from the dataset.

### Rule overlap and possible conflict

- **Rule 1 and Rule 3** can overlap: both predict **Class A**.
  - Example: age ≤ 30, male, bachelor’s, income ≥ 50000.
  - Same class, so **no conflict**.
- **Rule 2 and Rule 4** can overlap: both predict **Class B**.
  - Example: age 36–40, female, executive.
  - Same class, so **no conflict**.
- **Rule 2 and Rule 5** can overlap but predict **different classes**:
  - Example: age > 40, female, executive, income < 30000, high school.
  - Rule 2 predicts **Class B**; Rule 5 predicts **Class C**.
  - This is a **possible conflict**.

> **Callout:** Rule conflicts can lower the quality of a rule-based classifier. They must be resolved by rule ordering, priority, pruning, or conflict resolution.

### Overall quality conclusion

- The rules **cannot be fully ranked as good or bad without coverage and accuracy values**.
- A rule with **high accuracy and reasonable coverage** should be kept.
- A rule with **very low coverage** may be removed or merged.
- A rule with **low accuracy** should be pruned even if coverage is high.
- Rules that **conflict with other rules** should be checked carefully.

> **Callout:** Final answer: **Coverage and accuracy are the key quality measures. Without the dataset, exact values cannot be calculated. In general, keep rules with high accuracy and good coverage, and remove or fix rules with low accuracy, very low coverage, or conflicts.**
