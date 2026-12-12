### Part (b): Batch vs. Mini-Batch vs. Stochastic Gradient Descent

| Aspect | Batch Gradient Descent (BGD) | Mini-Batch Gradient Descent | Stochastic Gradient Descent (SGD) |
| --- | --- | --- | --- |
| **Update Frequency** | Once per epoch (uses the entire dataset of size $N$). | Once per mini-batch (uses a subset of size $b$, typically $32$–$256$). | Once per training example ($b = 1$). |
| **Computational Efficiency** | **Low for large datasets.** Requires loading and processing the entire dataset in memory before making a single weight update, though matrix operations are well-vectorized. | **High (best balance).** Leverages GPU/CPU parallelization and vectorized matrix operations while keeping memory usage manageable. | **Low hardware utilization.** Very fast per individual update, but loses vectorization efficiency because it processes one sample at a time. |
| **Convergence Behaviour** | **Smooth and deterministic.** Moves steadily toward a local minimum (or global minimum for convex losses), but can get stuck in sharp local minima or saddle points. | **Fast and stable.** Converges much faster than BGD in practice and settles near the minimum; usually paired with learning rate decay to stabilize at the end. | **Erratic / oscillatory.** Progresses rapidly early on, and the fluctuations can help escape shallow local minima, but it never fully settles at the exact minimum without decaying the learning rate. |
| **Noise in Gradient Updates** | **Zero noise** (exact gradient of the full training loss). | **Moderate noise.** Smooths out individual sample variance while retaining enough stochasticity to act as a mild regularizer. | **Very high noise.** Each single sample's gradient is a noisy estimate of the true gradient, causing the loss to fluctuate heavily from step to step.|



