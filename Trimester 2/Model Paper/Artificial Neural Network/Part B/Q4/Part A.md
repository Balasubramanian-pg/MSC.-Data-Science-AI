## Set B — Question 4

### Part (a): Sequential Data & Long Short-Term Memory (LSTM) Networks

**Why traditional feed-forward neural networks perform poorly on sequential data:**

1. **Fixed input/output size:** Feed-forward networks require fixed-length input vectors and cannot naturally handle variable-length sequences (like sentences, audio clips, or time-series logs).
2. **No memory of past inputs:** Each input is processed independently; the network has no internal state to remember previous time steps or temporal order.
3. **No parameter sharing across time:** A pattern appearing at time step $t = 2$ and time step $t = 10$ would require separate weights to be learned at each position.

**How LSTM networks overcome these limitations:**
LSTMs are a specialized type of Recurrent Neural Network (RNN) designed to process sequences step-by-step while capturing **long-range dependencies** without suffering from the vanishing gradient problem that plagues standard RNNs.

* **Role of the Memory Cell (Cell State, $C_t$):** The cell state acts like a **conveyor belt** running straight through the entire sequence. Information can travel down it across many time steps with only minor linear interactions (element-wise addition and multiplication). This uninterrupted path allows gradients to flow backward across long sequences without vanishing.
* **Role of Gating Mechanisms:** Three sigmoid-based gates regulate what information enters, stays in, or leaves the memory cell at each time step $t$:
1. **Forget Gate ($f_t$):** Decides what fraction of the previous cell state $C_{t-1}$ to discard (outputs values between $0$ for "completely forget" and $1$ for "completely keep").
2. **Input Gate ($i_t$):** Decides what new candidate information ($\tilde{C}_t$, created via $\tanh$) from the current input $x_t$ and previous hidden state $h_{t-1}$ should be written into the cell state:

$$C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$$


3. **Output Gate ($o_t$):** Decides what part of the updated cell state $C_t$ should be exposed as the current hidden state ($h_t = o_t \odot \tanh(C_t)$) for making predictions and passing to the next time step.

