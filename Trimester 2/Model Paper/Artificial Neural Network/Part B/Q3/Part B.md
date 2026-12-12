### Part (b): Weight Initialization (Xavier vs. He)

* **i. Purpose of weight initialization:**
* **Breaking symmetry:** If all weights are initialized to the same value (e.g., all zeros), every neuron in a layer computes the exact same output and receives the exact same gradient, making multiple neurons completely redundant. Random initialization breaks this symmetry so each neuron can learn different features.
* **Preserving signal variance:** Good initialization keeps the variance of activations (in the forward pass) and gradients (in the backward pass) roughly constant across layers, preventing signals from shrinking to zero or blowing up to infinity.


* **ii. When each initialization method is preferred:**
* **Xavier (Glorot) Initialization:** Preferred for **symmetric, saturating activation functions** like **Sigmoid** and **Tanh**. It scales weights using $\text{Var}(W) = \frac{2}{n_{\text{in}} + n_{\text{out}}}$ (or $\frac{1}{n_{\text{in}}}$), assuming the activation is roughly linear around zero.
* **He (Kaiming) Initialization:** Preferred for **ReLU** and its variants (**Leaky ReLU**, **PReLU**). Because ReLU zeroes out roughly half of its inputs (all negative values), it cuts the output variance in half. He initialization compensates by doubling the weight variance: $\text{Var}(W) = \frac{2}{n_{\text{in}}}$.


* **iii. How improper initialization leads to unstable training:**
* **Weights initialized too small:** Activations shrink toward zero as they pass through deeper layers, and gradients vanish during backpropagation—causing the network to stall and learn nothing.
* **Weights initialized too large:** Activations grow exponentially across layers, pushing Sigmoid/Tanh neurons into saturated flat regions (vanishing gradients) or causing **exploding gradients** (`NaN` losses) where weight updates become wildly unstable.


