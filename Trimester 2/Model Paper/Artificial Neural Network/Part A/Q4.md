# Set A — Question 4

### Part (a): Why Fully Connected Networks Struggle with Images & How CNNs Solve It

**Why Fully Connected Neural Networks (FCNNs / MLPs) are poorly suited for image classification:**

1. **Parameter explosion:** Flattening even a modest $224 \times 224 \times 3$ RGB image produces $150,528$ input features. Connecting that to a single hidden layer of $1,000$ neurons requires over $150$ million weights in just the first layer, causing massive memory overhead and severe overfitting.
2. **Loss of spatial structure:** Flattening a 2D image into a 1D vector destroys the spatial relationships between neighboring pixels (e.g., edges, textures, and shapes).
3. **Lack of translation invariance:** An FCNN learns separate weights for every pixel position. If a cat shifts slightly to the right in an image, the FCNN treats it as a completely different pattern and must re-learn it from scratch.

**How Convolutional Neural Networks (CNNs) overcome these limitations:**

* **i. Local receptive fields:** Instead of connecting every neuron to every pixel in the image, each neuron in a convolutional layer connects only to a small, localized patch (e.g., $3 \times 3$ or $5 \times 5$) of the input. This preserves 2D spatial structure and allows early layers to detect local patterns like edges and corners, which deeper layers combine into higher-level object parts.
* **ii. Weight sharing:** The same small filter (kernel) slides across the entire image, reusing the exact same set of weights at every spatial location. This drastically reduces the number of trainable parameters and gives CNNs **translation equivariance**—a feature detector (like an edge or eye detector) works regardless of where the object appears in the image.
* **iii. Pooling layers:** Pooling (such as Max Pooling or Average Pooling) downsamples feature maps by summarizing small local neighborhoods (e.g., taking the maximum value in each $2 \times 2$ block). This reduces spatial dimensions and computational cost, controls overfitting, and provides **local translation invariance** (small shifts or distortions in the input do not significantly change the pooled output).



---

### Part (b): Automated Hyperparameter Tuning Approaches

| Aspect | Grid Search | Random Search | Bayesian Optimization |
| --- | --- | --- | --- |
| **Search Strategy** | Exhaustively evaluates every possible combination from a predefined discrete grid of hyperparameter values. | Samples hyperparameter combinations randomly (from specified distributions or ranges) for a fixed number of trials. | Builds a probabilistic **surrogate model** (e.g., Gaussian Process or Tree-structured Parzen Estimator) of the objective function and uses an **acquisition function** to intelligently pick the next most promising point based on past results. |
| **Computational Cost** | **Very high (exponential).** Scales as $k^d$ (where $k$ is values per parameter and $d$ is the number of hyperparameters)—suffers severely from the curse of dimensionality. | **Fixed / controllable.** You set a fixed budget of $N$ trials; each trial is independent and easily parallelizable. | **Low in total trials, higher per-step overhead.** Requires far fewer expensive model evaluations to find good hyperparameters, though updating the surrogate model adds slight overhead and is inherently sequential. |
| **Effectiveness in High-Dimensional Spaces** | **Poor.** Wastes most of its budget testing unimportant hyperparameters at identical values of the important ones. | **Good.** Explores a much wider variety of distinct values for every hyperparameter within the same budget, making it far more likely to hit optimal values for the few hyperparameters that actually matter most. | **Very high (best for moderate-to-high dimensions).** Focuses exploration on promising regions while balancing exploration vs. exploitation, though standard Gaussian Processes can struggle in very high dimensions ($>20$) without specialized variants.

 |


