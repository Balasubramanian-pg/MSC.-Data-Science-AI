### Part (b): The Vanishing Gradient Problem

> [!IMPORTANT]
> **Vanishing gradients** occur during backpropagation when gradients shrink exponentially as they travel backward from the output layer to the shallow layers — early-layer weights get near-zero updates and effectively stop learning.

### Why It Becomes More Severe With Depth

- The gradient for an early layer requires **multiplying local derivatives of every layer** between it and the output (chain rule)
- Saturating activations make each factor small:
  - **Sigmoid**: max derivative is $0.25$
  - **Tanh**: derivative $\le 1$, near $0$ at extreme inputs
- Multiplying many factors smaller than $1$ shrinks the product **exponentially** with depth $L$
- Example: $0.25^{10} \approx 9.5 \times 10^{-7}$

> [!WARNING]
> Each extra layer multiplies another sub-1 factor — the signal dies before it reaches the early layers.

### Two Practical Mitigation Techniques

#### 1. Use Non-Saturating Activations (ReLU / Leaky ReLU)

- For positive inputs, ReLU has a constant derivative: $f'(z) = 1$ for $z > 0$
- Multiplying by $1$ across layers **prevents exponential shrinkage**
- Gradients stay healthy through deep stacks

#### 2. Residual Connections or Batch Normalization

- **Residual (skip) connections:** add a direct shortcut $y = F(x) + x$
  - Gradients flow straight backward through the addition **without being repeatedly attenuated** by intermediate weights/activations
- **Batch Normalization:** normalizes layer inputs to zero mean and unit variance
  - Keeps activations in the **non-saturating region** where derivatives remain stable

> [!TIP]
> ResNets and BatchNorm are often combined — skip connections give gradients a highway, while BatchNorm keeps activations in their well-behaved range.
