### Part (b): The Vanishing Gradient Problem

The **vanishing gradient problem** occurs during backpropagation when the gradients of the loss function become exponentially smaller as they are propagated backward from the output layer to the earlier (shallow) layers. As a result, weights in the early layers receive near-zero updates and effectively stop learning.

**Why it becomes more severe with depth:**
During the backward pass, computing the gradient for an early layer requires multiplying the local derivatives of every layer between it and the output (via the chain rule). If the network uses saturating activation functions like **Sigmoid** (whose maximum derivative is $0.25$) or **Tanh** (whose derivative is $\le 1$, and near $0$ at extreme inputs), multiplying many numbers smaller than $1$ together causes the product to shrink exponentially toward zero as the number of layers $L$ grows (e.g., $0.25^{10} \approx 9.5 \times 10^{-7}$).

**Two practical techniques to mitigate it:**

1. **Use Non-Saturating Activation Functions (e.g., ReLU or Leaky ReLU):** For positive inputs, ReLU has a constant derivative of $1$ ($f'(z) = 1$ for $z > 0$). Multiplying by $1$ across layers prevents the gradient from shrinking exponentially during backpropagation.
2. **Residual Connections (Skip Connections) or Batch Normalization:**
* **Residual Connections (ResNets):** Add a direct shortcut path ($y = F(x) + x$) that lets gradients flow straight backward through the addition operation without being repeatedly attenuated by intermediate layer weights and activations.
* **Batch Normalization:** Normalizes layer inputs to have zero mean and unit variance, keeping activations in the non-saturating region where derivatives remain healthy and stable.


