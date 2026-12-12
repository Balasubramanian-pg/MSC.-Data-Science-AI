Here is the detailed breakdown for **Question 2** from both **Set A** and **Set B**.

---

## Set A — Question 2



### Part (a): The Backpropagation Algorithm

**Backpropagation** (backward propagation of errors) is the core algorithm used to train neural networks. It uses the **chain rule of calculus** to compute the gradient of the loss function with respect to every weight and bias in the network, allowing an optimizer (like Gradient Descent) to adjust them and reduce prediction error.

* **i. Forward pass:** Input data is fed into the network and passed layer by layer through weighted sums ($z = Wx + b$) and non-linear activation functions ($a = f(z)$) until it reaches the output layer to produce a prediction ($\hat{y}$). Intermediate values ($z$ and $a$) are cached because they are needed later to compute gradients.
* **ii. Loss computation:** The network's prediction ($\hat{y}$) is compared against the true target ($y$) using a loss function (e.g., MSE or Cross-Entropy). This produces a single scalar value $L$ that quantifies how wrong the model currently is.
* **iii. Backward pass:** Starting from the output layer and moving backward toward the input layer, the algorithm applies the chain rule to calculate how much each weight contributed to the total loss ($\frac{\partial L}{\partial W}$ and $\frac{\partial L}{\partial b}$).
* **iv. Weight update:** Using the gradients computed in the backward pass and a chosen learning rate ($\eta$), an optimizer updates each parameter in the opposite direction of its gradient to minimize the loss:

$$W_{\text{new}} = W_{\text{old}} - \eta \frac{\partial L}{\partial W}$$


### Part (b): Diagnosing Training Behavior

Looking at the table, from Epoch 5 to 10 both training and validation loss drop together, but from Epoch 20 to 30 **training loss keeps dropping** ($0.19 \to 0.08$) while **validation loss rises sharply** ($0.73 \to 1.02$).

* **i. Problem occurring:** **Overfitting.** The network is memorizing the training data—including its noise and specific quirks—instead of learning generalizable patterns, which causes its performance on unseen validation data to degrade.
* **ii. Two techniques to address it:**
1. **Dropout** (or **L2 Regularization / Weight Decay**)
2. **Early Stopping** (or **Data Augmentation**)


* **iii. Why these techniques improve model performance:**
* **Dropout:** Randomly deactivates a fraction of neurons during each training step. This prevents neurons from co-adapting or relying too heavily on specific features, forcing the network to learn redundant, more robust representations that generalize better to unseen data.
* **Early Stopping:** Monitors the validation loss during training and halts training as soon as validation loss stops improving (around Epoch 10 here), restoring the best weights. This prevents the model from spending extra epochs memorizing training noise.
* *(If you prefer **L2 Regularization** instead: it adds a penalty proportional to the square of the weights, $\lambda \sum w^2$, to the loss function. This discourages large weights, keeping the decision boundary smoother and less sensitive to noise.)*



