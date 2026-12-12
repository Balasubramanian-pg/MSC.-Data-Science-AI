## Set A — Question 3

### Part (a): Diagnosing Training Issues

* **i. Gradients in the first few layers are nearly zero**
* **Most Likely Cause:** **Vanishing Gradient Problem.** This typically happens in deep networks using saturating activation functions (like Sigmoid or Tanh) or poor weight initialization, where multiplying many small derivatives ($< 1$) via the chain rule shrinks the gradient exponentially as it flows backward to early layers.
* **Practical Solution:** Switch to non-saturating activation functions like **ReLU** (or add **Residual/Skip Connections** or **Batch Normalization**).
* **Justification:** ReLU has a constant derivative of $1$ for positive inputs, preventing gradients from shrinking exponentially during backpropagation so early layers continue to receive meaningful weight updates.


* **ii. Many ReLU neurons always produce zero output**
* **Most Likely Cause:** **Dying ReLU Problem.** When a large negative gradient update pushes a neuron's weights/bias such that its pre-activation input ($z = Wx + b$) is always negative for all training examples, ReLU outputs $0$ and its derivative is also $0$. The neuron can never recover because its weights stop updating.
* **Practical Solution:** Replace standard ReLU with **Leaky ReLU** (or **Parametric ReLU / ELU**) and/or **lower the learning rate**.
* **Justification:** Leaky ReLU assigns a small non-zero slope (e.g., $\alpha = 0.01$) to negative inputs ($f(z) = \alpha z$ for $z < 0$). This keeps a small gradient flowing even for negative pre-activations, allowing the neuron to recover and continue learning.


* **iii. Training loss decreases slowly despite many epochs**
* **Most Likely Cause:** **Learning rate is too small** (or unscaled input features / flat plateaus in the loss landscape).
* **Practical Solution:** **Increase the learning rate** or switch to an **adaptive optimizer** like **Adam** (or **RMSProp** / **SGD with Momentum**).
* **Justification:** A tiny learning rate forces weights to take minuscule steps each iteration, making progress painfully slow. Adaptive optimizers like Adam scale step sizes per parameter and use momentum to accelerate movement across flat regions and ravines, speeding up convergence.





---

### Part (b): Batch vs. Mini-Batch vs. Stochastic Gradient Descent

| Aspect | Batch Gradient Descent (BGD) | Mini-Batch Gradient Descent | Stochastic Gradient Descent (SGD) |
| --- | --- | --- | --- |
| **Update Frequency** | Once per epoch (uses the entire dataset of size $N$). | Once per mini-batch (uses a subset of size $b$, typically $32$–$256$). | Once per training example ($b = 1$). |
| **Computational Efficiency** | **Low for large datasets.** Requires loading and processing the entire dataset in memory before making a single weight update, though matrix operations are well-vectorized. | **High (best balance).** Leverages GPU/CPU parallelization and vectorized matrix operations while keeping memory usage manageable. | **Low hardware utilization.** Very fast per individual update, but loses vectorization efficiency because it processes one sample at a time. |
| **Convergence Behaviour** | **Smooth and deterministic.** Moves steadily toward a local minimum (or global minimum for convex losses), but can get stuck in sharp local minima or saddle points. | **Fast and stable.** Converges much faster than BGD in practice and settles near the minimum; usually paired with learning rate decay to stabilize at the end. | **Erratic / oscillatory.** Progresses rapidly early on, and the fluctuations can help escape shallow local minima, but it never fully settles at the exact minimum without decaying the learning rate. |
| **Noise in Gradient Updates** | **Zero noise** (exact gradient of the full training loss). | **Moderate noise.** Smooths out individual sample variance while retaining enough stochasticity to act as a mild regularizer. | **Very high noise.** Each single sample's gradient is a noisy estimate of the true gradient, causing the loss to fluctuate heavily from step to step.

 |


