### Part (b): Weight Initialization (Xavier vs. He)

### i. Purpose of Weight Initialization

- **Breaking symmetry:** If all weights start identical (e.g., all zeros), every neuron in a layer computes the same output and receives the same gradient — neurons become redundant
  - Random initialization breaks this symmetry so **each neuron learns different features**
- **Preserving signal variance:** Good init keeps activation variance (forward pass) and gradient variance (backward pass) roughly constant across layers
  - Prevents signals from **shrinking to zero** or **blowing up to infinity**

> [!IMPORTANT]
> Initialization is about controlling variance flow through the network — too small and signal dies, too large and it explodes.

### ii. When Each Method Is Preferred

- **Xavier (Glorot) Initialization:**
  - Preferred for **symmetric, saturating activations** like **Sigmoid** and **Tanh**
  - Scales weights using $\text{Var}(W) = \frac{2}{n_{\text{in}} + n_{\text{out}}}$ (or $\frac{1}{n_{\text{in}}}$)
  - Assumes the activation is **roughly linear around zero**
- **He (Kaiming) Initialization:**
  - Preferred for **ReLU** and variants (**Leaky ReLU**, **PReLU**)
  - ReLU zeroes roughly half its inputs (all negatives), **cutting output variance in half**
  - He compensates by **doubling the weight variance**: $\text{Var}(W) = \frac{2}{n_{\text{in}}}$

> [!TIP]
> Rule of thumb: **Xavier → Sigmoid/Tanh**, **He → ReLU family**. The factor-of-2 difference exists precisely because ReLU kills half the signal.

### iii. How Improper Initialization Leads to Unstable Training

- **Weights too small:**
  - Activations shrink toward zero through deeper layers
  - Gradients vanish during backprop
  - Network **stalls and learns nothing**
- **Weights too large:**
  - Activations grow exponentially across layers
  - Sigmoid/Tanh neurons get pushed into **saturated flat regions** (vanishing gradients)
  - Or gradients **explode** — `NaN` losses and wildly unstable updates

> [!CAUTION]
> Both failure modes look like "the network won't train," but the fix is opposite: too-small needs more variance, too-large needs less. Match the init to your activation.
