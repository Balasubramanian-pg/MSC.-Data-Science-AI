
## Set B — Question 1

### Part (a): Importance of Activation Functions

> [!IMPORTANT]
> Without nonlinear activations, a deep network collapses into a **single-layer linear model** — extra layers add computation but no learning power.

### i. Introducing Nonlinearity

- Activation functions apply a nonlinear transform $f(\cdot)$ to each neuron's weighted sum: $a = f(Wx + b)$
- This breaks linearity and lets neurons **selectively fire, saturate, or create piecewise-linear kinks** (e.g., ReLU zeroing negatives)
- Result: the network can model **complex, nonlinear real-world patterns**

> [!TIP]
> ReLU is a good intuition: it's linear for positives but introduces a kink at 0, and stacking kinks builds complexity.

### ii. Why Stacking Linear Layers Doesn't Help

- Layer 1: $h = W_1 x + b_1$; Layer 2: $y = W_2 h + b_2$
- Substituting gives:

$$y = W_2(W_1 x + b_1) + b_2 = (W_2 W_1)x + (W_2 b_1 + b_2) = W_{\text{eff}}x + b_{\text{eff}}$$

- Matrix multiplication is **associative** → any stack of linear layers reduces to one $W_{\text{eff}}$, $b_{\text{eff}}$
- The model can still only learn **linear relationships**

> [!WARNING]
> Depth without nonlinearity is an illusion — you're paying for layers that mathematically do nothing extra.

### iii. Learning Complex Decision Boundaries

- A linear model separates classes only with a **straight line** (2D) or **flat hyperplane** (higher dims)
- It **cannot solve non-linearly separable problems** like XOR
- Nonlinear activations across layers **warp the input space**, making classes separable
- Enables **curved, circular, or arbitrarily complex** decision boundaries

> [!NOTE]
> The XOR problem is the classic proof: no single hyperplane can separate it, but a network with nonlinearities can.
