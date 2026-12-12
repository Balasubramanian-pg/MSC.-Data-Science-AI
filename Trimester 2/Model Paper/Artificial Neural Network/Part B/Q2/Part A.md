## Set B — Question 2

### Part (a): Role of the Loss Function & MSE vs. Cross-Entropy

The **loss function** (or cost function) measures the discrepancy between a neural network's predicted output ($\hat{y}$) and the actual ground truth ($y$). It serves as the **objective** that guides training: without a differentiable loss function, the network has no way to know whether its predictions are improving or which direction to adjust its weights during backpropagation.

| Aspect | Mean Squared Error (MSE) | Cross-Entropy Loss |
| --- | --- | --- |
| **Typical Use Case** | **Regression** tasks (predicting continuous values like house prices or temperature). | **Classification** tasks (binary classification with Sigmoid, or multi-class with Softmax). |
| **Formula** | $L = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2$ | $L = -\sum_{c} y_c \log(\hat{y}_c)$ |
| **How It Measures Error** | Computes the average squared Euclidean distance between predicted and actual values. Squaring penalizes larger errors much more heavily than smaller ones. | Measures the dissimilarity between the true probability distribution ($y$) and the predicted probability distribution ($\hat{y}$). Heavily penalizes confident wrong predictions (as $\hat{y} \to 0$ for the true class, $-\log(\hat{y}) \to \infty$). |
| **Influence on Learning** | Produces smooth, convex gradients for linear outputs, making regression optimization stable. However, if used with Sigmoid/Softmax in classification, gradients become very small when predictions are confidently wrong (saturation), causing slow learning. | Pairs cleanly with Sigmoid/Softmax: the derivative simplifies to $(\hat{y} - y)$, avoiding the saturation slowdown. This yields strong gradients when predictions are far off, leading to faster and more reliable convergence in classification. |
