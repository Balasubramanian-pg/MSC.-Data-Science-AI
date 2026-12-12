## Set B — Question 3

### Part (a): Diagnosing Training Issues

* **i. The training loss oscillates significantly and does not converge**
* **Most Likely Cause:** **Learning rate is too high** (overshooting the minimum).
* **Practical Solution:** **Reduce the learning rate** or use a **learning rate scheduler** (e.g., step decay or cosine annealing) / **gradient clipping**.
* **Justification:** When the step size $\eta$ is too large, weight updates jump right past the bottom of the loss valley to the opposite slope, causing the loss to bounce back and forth rather than settling into a minimum. Reducing $\eta$ allows smaller, controlled steps toward convergence.


* **ii. Both training and validation losses remain high**
* **Most Likely Cause:** **Underfitting (High Bias).** The model is too simple to capture the underlying patterns in the data (e.g., too few layers/neurons, excessive regularization, or insufficient training epochs).
* **Practical Solution:** **Increase model capacity** (add more layers or neurons), **train for more epochs**, or **reduce regularization** (e.g., lower Dropout rate or L2 penalty).
* **Justification:** Giving the network more representational capacity and less restrictive penalties enables it to learn the complex relationships in the training data, bringing both training and validation losses down.


* **iii. Validation accuracy is much lower than training accuracy**
* **Most Likely Cause:** **Overfitting (High Variance).** The model has memorized the training data—including its noise—and fails to generalize to unseen data.
* **Practical Solution:** Apply **regularization** (such as **Dropout** or **L2 weight decay**), use **Early Stopping**, or add **Data Augmentation**.
* **Justification:** Regularization techniques constrain the model's complexity (e.g., Dropout prevents neuron co-adaptation; L2 shrinks large weights), forcing the network to learn generalizable features rather than memorizing specific training examples.





---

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

