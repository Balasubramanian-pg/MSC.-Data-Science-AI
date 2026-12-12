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


