## 4 (b) An online grocery platform studies customer baskets and discovers the association rule {Coffee} → {Coffee Filters}.

### (i) Explain what this association rule indicates and why association rule mining is useful to the platform. [2 Marks]

> **Callout:** The rule **{Coffee} → {Coffee Filters}** means: **customers who buy Coffee often also buy Coffee Filters**.

- **Coffee** is the **antecedent** — the “if” item.
- **Coffee Filters** is the **consequent** — the “then” item.
- The rule suggests a **co-purchase pattern** between the two products.
- It does **not** prove that coffee causes filter purchases.
- Association rule mining is useful because it helps the platform find:
  - **frequently bought together** products
  - **cross-selling opportunities**
  - **bundle and promotion ideas**
  - **product placement and recommendation strategies**

> **Callout:** Association rules help the platform understand **basket patterns** and improve **recommendations, bundling, and promotions**.

---

### (ii) Define support, confidence and lift for this rule. Explain what a lift below 1 would suggest about the relationship between the two products. [5 Marks]

> **Callout:** For rule **{Coffee} → {Coffee Filters}**:
> - **Support** = how common the rule is
> - **Confidence** = how often filters are bought when coffee is bought
> - **Lift** = whether filters are bought **more or less often than expected**

### Support

- **Support** = fraction of all baskets that contain **both Coffee and Coffee Filters**.
- Formula:  
  **Support({Coffee} → {Coffee Filters}) = P(Coffee AND Coffee Filters)**
- It measures **how frequent** the item combination is in the whole dataset.

> **Callout:** Support = **how common the pair is**.

### Confidence

- **Confidence** = fraction of Coffee baskets that also contain Coffee Filters.
- Formula:  
  **Confidence({Coffee} → {Coffee Filters}) = P(Coffee Filters | Coffee)**  
  = **Support(Coffee AND Coffee Filters) / Support(Coffee)**
- It measures **how reliable** the rule is when Coffee is bought.

> **Callout:** Confidence = **if Coffee is bought, how often are Filters also bought?**

### Lift

- **Lift** = confidence divided by the normal popularity of Coffee Filters.
- Formula:  
  **Lift({Coffee} → {Coffee Filters}) = Confidence / Support(Coffee Filters)**  
  = **P(Coffee AND Coffee Filters) / (P(Coffee) × P(Coffee Filters))**
- It compares the observed co-purchase rate with the rate expected if the two products were independent.

> **Callout:** Lift = **observed co-purchase vs expected co-purchase**.

### What lift means

- **Lift > 1**: Coffee and Coffee Filters are bought together **more often than expected** — positive association.
- **Lift = 1**: No association — they are bought together **as often as expected by chance**.
- **Lift < 1**: They are bought together **less often than expected** — negative association or avoidance.

> **Callout:** A **lift below 1** would suggest **Coffee and Coffee Filters are less likely to be bought together than expected by chance**. The rule would be **weak or misleading**, and the platform should **not** treat it as a positive cross-sell pattern.

### Important note

- A rule can have **high confidence but low lift**.
- So always check **support, confidence, and lift together**.
- Also check whether the rule is based on enough baskets.

> **Callout:** Final answer: **Support = P(Coffee AND Filters); Confidence = P(Filters | Coffee); Lift = Confidence / P(Filters). Lift below 1 means negative association — the pair occurs less often than expected.**

---

### (iii) Suggest one business action that could be considered using the rule. Mention one reason the platform should validate the finding before acting on it. [3 Marks]

> **Callout:** The rule can suggest a **cross-selling action**, but it must be **validated first**.

### Business action

- **Recommend Coffee Filters when a customer adds Coffee to the basket.**
- Or create a **coffee + filters bundle**.
- Or place Coffee Filters **near Coffee** on the product page.
- Or send a **targeted promotion** to coffee buyers.

> **Callout:** Example action: **show Coffee Filters as a recommended add-on when Coffee is in the basket**.

### Why validate before acting

- The rule may be based on **few baskets** or a **small sample**.
- The association may be due to **seasonality, promotions, or confounders**.
- It may not be **causal** — buying coffee does not necessarily cause filter purchases.
- The rule may have **low lift** or weak business value.
- The platform should check:
  - **support and confidence**
  - **lift**
  - **profit margins**
  - **A/B test results**
  - **customer segments and seasonality**

> **Callout:** Validate with **larger data and A/B testing** before changing recommendations or promotions.

### Final answer

> **Callout:** A sensible action is to **recommend or bundle Coffee Filters with Coffee**. But the platform should first validate the rule because association is **not causation**, and the pattern may be weak, seasonal, or based on too few baskets.
