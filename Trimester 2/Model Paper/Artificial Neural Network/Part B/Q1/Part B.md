### Part (b): Gradient Descent Weight Update

> [!NOTE]
> The gradient descent update rule is:

$$w_{\text{new}} = w - \eta \frac{\partial L}{\partial w}$$

Given: $w = 1.5$ and $\frac{\partial L}{\partial w} = 0.8$

### i. Updated Weight for $\eta = 0.05$

- $w_{\text{new}} = 1.5 - (0.05 \times 0.8) = 1.5 - 0.04 = \mathbf{1.46}$

### ii. Updated Weight for $\eta = 0.5$

- $w_{\text{new}} = 1.5 - (0.5 \times 0.8) = 1.5 - 0.4 = \mathbf{1.1}$

> [!TIP]
> A larger $\eta$ moves the weight much further per step — $0.4$ vs. just $0.04$. Whether that's good or bad depends on the loss surface.

### iii. Effect of a Much Larger Learning Rate

- Oversized steps cause the update to **jump past the minimum**
- The weight **overshoots the optimal value** rather than settling
- Loss can **oscillate wildly** back and forth across the valley
- In the worst case, the network **diverges** (explodes toward infinity) and never converges

> [!CAUTION]
> Too-large learning rates are a common cause of training failure — loss blowing up to `NaN` or jumping erratically is the classic symptom.

> [!IMPORTANT]
> A well-chosen learning rate settles smoothly into the minimum; too small is slow, too large is unstable.
