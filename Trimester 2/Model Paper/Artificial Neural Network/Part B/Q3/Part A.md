## Set B — Question 3

### Part (a): Diagnosing Training Issues

### i. Training Loss Oscillates and Does Not Converge

- **Most likely cause:** **Learning rate is too high** (overshooting the minimum)
- **Practical solution:** **Reduce the learning rate**, or use a **learning rate scheduler** (step decay, cosine annealing) / **gradient clipping**

> [!NOTE]
> **Justification:** When step size $\eta$ is too large, updates jump past the bottom of the loss valley onto the opposite slope, so loss bounces back and forth instead of settling. A smaller $\eta$ gives controlled steps toward convergence.

> [!TIP]
> Gradient clipping is the quick fix when oscillation turns into exploding gradients.

### ii. Both Training and Validation Losses Stay High

- **Most likely cause:** **Underfitting (High Bias)** — model too simple for the data (too few layers/neurons, excessive regularization, too few epochs)
- **Practical solution:** **Increase model capacity** (more layers/neurons), **train longer**, or **reduce regularization** (lower Dropout rate or L2 penalty)

> [!NOTE]
> **Justification:** More representational capacity and looser penalties let the network learn the complex relationships in the training data, pulling *both* training and validation losses down.

> [!WARNING]
> High training loss is the tell — if the model can't even fit the training set, it's not an overfitting problem.

### iii. Validation Accuracy Much Lower Than Training Accuracy

- **Most likely cause:** **Overfitting (High Variance)** — model memorized training data (including noise) and fails to generalize
- **Practical solution:** Apply **regularization** (**Dropout** or **L2 weight decay**), use **Early Stopping**, or add **Data Augmentation**

> [!NOTE]
> **Justification:** Regularization constrains model complexity — Dropout prevents neuron co-adaptation and L2 shrinks large weights — forcing the network to learn generalizable features instead of memorizing specific examples.

> [!CAUTION]
> A large train–validation gap is the classic overfitting signature; don't "fix" it by adding capacity.
