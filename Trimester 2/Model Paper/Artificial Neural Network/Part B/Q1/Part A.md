
## Set B — Question 1

### Part (a): Importance of Activation Functions

If a multi-layer neural network used only linear activation functions, the entire deep network would mathematically collapse into a **single-layer linear model** (equivalent to basic linear or logistic regression). Adding more layers would add computation without adding any learning power.

* **i. Introducing nonlinearity:** Activation functions apply a non-linear transformation $f(\cdot)$ to each neuron's weighted sum ($a = f(Wx + b)$). This breaks linearity and allows neurons to selectively fire, saturate, or create piecewise linear kinks (e.g., ReLU setting negative values to $0$), which lets the network model complex, non-linear real-world patterns.
* **ii. Why stacking multiple linear layers does not increase expressiveness:** Suppose Layer 1 computes $h = W_1 x + b_1$ and Layer 2 computes $y = W_2 h + b_2$. Substituting $h$ into the second equation gives:

$$y = W_2(W_1 x + b_1) + b_2 = (W_2 W_1)x + (W_2 b_1 + b_2) = W_{\text{eff}}x + b_{\text{eff}}$$



Because matrix multiplication is associative, any number of stacked linear layers reduces to a single weight matrix $W_{\text{eff}}$ and bias vector $b_{\text{eff}}$. The model can still only learn linear relationships.
* **iii. Learning complex decision boundaries:** A linear model can only separate classes with a straight line (in 2D) or a flat hyperplane (in higher dimensions). It cannot solve non-linearly separable problems like XOR. By combining non-linear activations across multiple layers, a neural network warps the input space so that classes become separable, forming curved, circular, or arbitrarily complex decision boundaries.

---

### Part (b): Gradient Descent Weight Update

The gradient descent update rule is:


$$w_{\text{new}} = w - \eta \frac{\partial L}{\partial w}$$

Given $w = 1.5$ and $\frac{\partial L}{\partial w} = 0.8$:

**i. Updated weight for $\eta = 0.05$:**


$$w_{\text{new}} = 1.5 - (0.05 \times 0.8) = 1.5 - 0.04 = \mathbf{1.46}$$

**ii. Updated weight for $\eta = 0.5$:**


$$w_{\text{new}} = 1.5 - (0.5 \times 0.8) = 1.5 - 0.4 = \mathbf{1.1}$$

**iii. Effect of using a much larger learning rate:**
A learning rate that is too large causes the weight updates to take oversized steps down the loss surface. Instead of settling smoothly into the minimum, the model will **overshoot the optimal weight**, causing the loss to **oscillate wildly** back and forth across the valley—or even **diverge** (explode toward infinity), preventing the network from ever converging.

