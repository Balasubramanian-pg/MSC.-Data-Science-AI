## Set A — Question 2

<details>
<summary><strong>Question: The Backpropagation Algorithm</strong></summary>

Explain the backpropagation algorithm used for training neural networks. Describe the purpose of each of the following stages:

i. Forward pass  
ii. Loss computation  
iii. Backward pass  
iv. Weight update

</details>

---

## Set A — Question 2

### Part (a): The Backpropagation Algorithm

**Backpropagation** (backward propagation of errors) is the core algorithm used to train neural networks. It uses the **chain rule of calculus** to compute the gradient of the loss function with respect to every weight and bias in the network, allowing an optimizer (like Gradient Descent) to adjust them and reduce prediction error.

### i. Forward pass

Input data is fed into the network and passed layer by layer through weighted sums ($z = Wx + b$) and non-linear activation functions ($a = f(z)$) until it reaches the output layer to produce a prediction ($\hat{y}$). Intermediate values ($z$ and $a$) are cached because they are needed later to compute gradients.

### ii. Loss computation

The network's prediction ($\hat{y}$) is compared against the true target ($y$) using a loss function (e.g., MSE or Cross-Entropy). This produces a single scalar value $L$ that quantifies how wrong the model currently is.

### iii. Backward pass

Starting from the output layer and moving backward toward the input layer, the algorithm applies the chain rule to calculate how much each weight contributed to the total loss ($\frac{\partial L}{\partial W}$ and $\frac{\partial L}{\partial b}$).

### iv. Weight update

Using the gradients computed in the backward pass and a chosen learning rate ($\eta$), an optimizer updates each parameter in the opposite direction of its gradient to minimize the loss:

$$W_{\text{new}} = W_{\text{old}} - \eta \frac{\partial L}{\partial W}$$


