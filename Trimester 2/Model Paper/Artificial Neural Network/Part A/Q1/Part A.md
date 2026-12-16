# Set A — Question 1

<details>
<summary><strong>Question: Neural Networks as Universal Function Approximators</strong></summary>

Neural networks are often called Universal Function Approximators. Explain this statement. In your answer discuss:

i. The role of hidden layers  
ii. Why nonlinear activation functions are essential  
iii. How network depth and width influence expressive power

</details>

### Part (a): Neural Networks as Universal Function Approximators

The **Universal Approximation Theorem** states that a feed-forward neural network with at least one hidden layer containing a finite number of neurons and using a non-linear activation function can approximate any continuous function on a compact (bounded and closed) subset of $\mathbb{R}^n$ to any desired degree of accuracy.

In practical terms, given enough capacity and the right weights, a neural network can learn almost any input-to-output mapping, no matter how irregular or curved.

### i. The role of hidden layers

Hidden layers act as **feature extractors and representation builders**. <br>
Instead of trying to map raw inputs directly to the final output, hidden layers transform the input space into intermediate representations. <br> 
In a single hidden layer, each neuron creates a localized "bump" or step-like region; the output layer then combines these bumps to reconstruct the target curve. <br>
In multi-layer networks, early hidden layers capture simple patterns (like edges or basic combinations), while deeper layers compose those into complex, abstract features.

### ii. Why nonlinear activation functions are essential

Without nonlinear activation functions (such as ReLU, Sigmoid, or Tanh), every layer only performs an affine transformation ($Wx + b$). A composition of linear functions is still just a single linear function. Nonlinear activations "bend" and "fold" the input space, allowing the network to approximate curves, corners, and non-linear relationships rather than being restricted to flat hyperplanes.

### iii. How network depth and width influence expressive power

**Width (number of neurons per layer):** Controls how many features or piecewise linear regions a single layer can represent simultaneously. Increasing width allows a shallow network to approximate more complex functions, though it often requires an exponentially large number of neurons to match what a deeper network can do.

**Depth (number of hidden layers):** Controls the **hierarchical complexity** of the representations. Deeper networks can represent complex functions far more efficiently (with exponentially fewer parameters) than wide, shallow networks by reusing intermediate features across layers.
