### Part (b): Influence of Learning Rate and Batch Size on Training

* **i. Learning Rate ($\eta$):**
* **Influence on training:** Controls the step size taken in the direction of the negative gradient during each weight update ($w_{\text{new}} = w - \eta \nabla L$). It is arguably the single most important hyperparameter for determining whether and how quickly a network converges.
* **Problems if poorly chosen:**
* **Too high:** Weight updates overshoot the minimum, causing the loss to oscillate wildly or **diverge** (exploding to `NaN`).
* **Too low:** Training progresses extremely slowly, wasting compute and risking getting trapped in suboptimal local minima or flat saddle points.




* **ii. Batch Size ($B$):**
* **Influence on training:** Determines how many training samples are processed before computing the average gradient and performing one weight update. It controls the trade-off between **gradient accuracy**, **hardware utilization (GPU parallelism)**, and **generalization**.
* **Problems if poorly chosen:**
* **Too large:** Consumes excessive GPU memory, requires more epochs to make the same number of weight updates, and tends to converge to **sharp minima** that generalize poorly to unseen test data.
* **Too small:** Produces very noisy gradient estimates that cause unstable, erratic loss curves; underutilizes GPU vectorization (slowing down wall-clock time per epoch); and can destabilize Batch Normalization statistics.

