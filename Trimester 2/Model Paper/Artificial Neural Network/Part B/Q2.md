## Set B — Question 2

### Part (a): Role of the Loss Function & MSE vs. Cross-Entropy

The **loss function** (or cost function) measures the discrepancy between a neural network's predicted output ($\hat{y}$) and the actual ground truth ($y$). It serves as the **objective** that guides training: without a differentiable loss function, the network has no way to know whether its predictions are improving or which direction to adjust its weights during backpropagation.

| Aspect | Mean Squared Error (MSE) | Cross-Entropy Loss |
| --- | --- | --- |
| **Typical Use Case** | **Regression** tasks (predicting continuous values like house prices or temperature). | **Classification** tasks (binary classification with Sigmoid, or multi-class with Softmax). |
| **Formula** | $L = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2$ | $L = -\sum_{c} y_c \log(\hat{y}_c)$ |
| **How It Measures Error** | Computes the average squared Euclidean distance between predicted and actual values. Squaring penalizes larger errors much more heavily than smaller ones. | Measures the dissimilarity between the true probability distribution ($y$) and the predicted probability distribution ($\hat{y}$). Heavily penalizes confident wrong predictions (as $\hat{y} \to 0$ for the true class, $-\log(\hat{y}) \to \infty$). |
| **Influence on Learning** | Produces smooth, convex gradients for linear outputs, making regression optimization stable. However, if used with Sigmoid/Softmax in classification, gradients become very small when predictions are confidently wrong (saturation), causing slow learning. | Pairs cleanly with Sigmoid/Softmax: the derivative simplifies to $(\hat{y} - y)$, avoiding the saturation slowdown. This yields strong gradients when predictions are far off, leading to faster and more reliable convergence in classification. |

---

### Part (b): The Vanishing Gradient Problem

The **vanishing gradient problem** occurs during backpropagation when the gradients of the loss function become exponentially smaller as they are propagated backward from the output layer to the earlier (shallow) layers. As a result, weights in the early layers receive near-zero updates and effectively stop learning.

**Why it becomes more severe with depth:**
During the backward pass, computing the gradient for an early layer requires multiplying the local derivatives of every layer between it and the output (via the chain rule). If the network uses saturating activation functions like **Sigmoid** (whose maximum derivative is $0.25$) or **Tanh** (whose derivative is $\le 1$, and near $0$ at extreme inputs), multiplying many numbers smaller than $1$ together causes the product to shrink exponentially toward zero as the number of layers $L$ grows (e.g., $0.25^{10} \approx 9.5 \times 10^{-7}$).

**Two practical techniques to mitigate it:**

1. **Use Non-Saturating Activation Functions (e.g., ReLU or Leaky ReLU):** For positive inputs, ReLU has a constant derivative of $1$ ($f'(z) = 1$ for $z > 0$). Multiplying by $1$ across layers prevents the gradient from shrinking exponentially during backpropagation.
2. **Residual Connections (Skip Connections) or Batch Normalization:**
* **Residual Connections (ResNets):** Add a direct shortcut path ($y = F(x) + x$) that lets gradients flow straight backward through the addition operation without being repeatedly attenuated by intermediate layer weights and activations.
* **Batch Normalization:** Normalizes layer inputs to have zero mean and unit variance, keeping activations in the non-saturating region where derivatives remain healthy and stable.

