<details>
<summary><strong>Question: Diagnosing Training Behavior</strong></summary>

A neural network shows the following behavior during training:

| Epoch | Training Loss | Validation Loss |
|-------|---------------|-----------------|
| 5     | 0.82          | 0.85            |
| 10    | 0.51          | 0.57            |
| 20    | 0.19          | 0.73            |
| 30    | 0.08          | 1.02            |

Answer the following:

i. What problem is occurring?  
ii. Suggest any two techniques to address this issue.  
iii. Explain why these techniques improve model performance.

</details>

---

### Part (b): Diagnosing Training Behavior

Looking at the table, from Epoch 5 to 10 both training and validation loss drop together, but from Epoch 20 to 30 **training loss keeps dropping** ($0.19 \to 0.08$) while **validation loss rises sharply** ($0.73 \to 1.02$).

### i. Problem occurring

**Overfitting.** The network is memorizing the training data—including its noise and specific quirks—instead of learning generalizable patterns, which causes its performance on unseen validation data to degrade.

### ii. Two techniques to address it

1. **Dropout** (or **L2 Regularization / Weight Decay**)
2. **Early Stopping** (or **Data Augmentation**)

### iii. Why these techniques improve model performance

**Dropout:** Randomly deactivates a fraction of neurons during each training step. This prevents neurons from co-adapting or relying too heavily on specific features, forcing the network to learn redundant, more robust representations that generalize better to unseen data.

**Early Stopping:** Monitors the validation loss during training and halts training as soon as validation loss stops improving (around Epoch 10 here), restoring the best weights. This prevents the model from spending extra epochs memorizing training noise.

*(If you prefer **L2 Regularization** instead: it adds a penalty proportional to the square of the weights, $\lambda \sum w^2$, to the loss function. This discourages large weights, keeping the decision boundary smoother and less sensitive to noise.)*
