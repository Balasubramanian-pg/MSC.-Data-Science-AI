# Set A — Question 1



### Part (a): Neural Networks as Universal Function Approximators

The **Universal Approximation Theorem** states that a feed-forward neural network with at least one hidden layer containing a finite number of neurons—and using a non-linear activation function—can approximate any continuous function on a compact (bounded and closed) subset of $\mathbb{R}^n$ to any desired degree of accuracy.

In practical terms, given enough capacity and the right weights, a neural network can learn almost any input-to-output mapping, no matter how irregular or curved.

* **i. The role of hidden layers:** Hidden layers act as **feature extractors and representation builders**. Instead of trying to map raw inputs directly to the final output, hidden layers transform the input space into intermediate representations. In a single hidden layer, each neuron creates a localized "bump" or step-like region; the output layer then combines these bumps to reconstruct the target curve. In multi-layer networks, early hidden layers capture simple patterns (like edges or basic combinations), while deeper layers compose those into complex, abstract features.
* **ii. Why nonlinear activation functions are essential:** Without nonlinear activation functions (such as ReLU, Sigmoid, or Tanh), every layer only performs an affine transformation ($Wx + b$). A composition of linear functions is still just a single linear function. Nonlinear activations "bend" and "fold" the input space, allowing the network to approximate curves, corners, and non-linear relationships rather than being restricted to flat hyperplanes.
* **iii. How network depth and width influence expressive power:**
* **Width (number of neurons per layer):** Controls how many features or piecewise linear regions a single layer can represent simultaneously. Increasing width allows a shallow network to approximate more complex functions, though it often requires an exponentially large number of neurons to match what a deeper network can do.
* **Depth (number of hidden layers):** Controls the **hierarchical complexity** of the representations. Deeper networks can represent complex functions far more efficiently (with exponentially fewer parameters) than wide, shallow networks by reusing intermediate features across layers.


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
