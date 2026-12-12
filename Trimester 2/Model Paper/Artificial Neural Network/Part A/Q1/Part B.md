### Part (b): Softmax Probability & Predicted Class

Given the logits $z = [2, 1, 0]$ and the values $e^2 = 7.39$, $e^1 = 2.72$, and $e^0 = 1$:

**i. Softmax Probability for Each Class**

The Softmax formula for class $i$ is:


$$P(y = i \mid z) = \frac{e^{z_i}}{\sum_{j=1}^{3} e^{z_j}}$$

1. **Compute the denominator (sum of exponentials):**

$$\sum_{j=1}^{3} e^{z_j} = e^2 + e^1 + e^0 = 7.39 + 2.72 + 1 = 11.11$$


2. **Compute each class probability (rounded to 3 decimal places):**
* **Class 1 ($z_1 = 2$):** $\frac{7.39}{11.11} \approx \mathbf{0.665}$
* **Class 2 ($z_2 = 1$):** $\frac{2.72}{11.11} \approx \mathbf{0.245}$
* **Class 3 ($z_3 = 0$):** $\frac{1}{11.11} \approx \mathbf{0.090}$



*(Quick sanity check: $0.665 + 0.245 + 0.090 = 1.000$.)*

**ii. Predicted Class**

The predicted class is **Class 1** (the first class, corresponding to logit $z_1 = 2$), because it has the highest Softmax probability ($0.665$).

