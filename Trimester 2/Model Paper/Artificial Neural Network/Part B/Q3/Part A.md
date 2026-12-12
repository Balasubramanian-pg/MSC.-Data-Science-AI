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


