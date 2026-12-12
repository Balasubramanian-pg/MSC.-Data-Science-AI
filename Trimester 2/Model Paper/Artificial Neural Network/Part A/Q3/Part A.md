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





