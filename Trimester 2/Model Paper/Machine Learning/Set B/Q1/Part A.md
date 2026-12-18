## 1 (a) A food-delivery company wants to predict whether an order will be delivered later than the promised time. Its historical dataset contains OrderValue, DistanceToRestaurant, RestaurantPreparationTime, WeatherCondition, DeliveryPartnerExperience, OrderPlacedTime and LateDelivery (Yes/No).

### (i) Identify the target variable and explain the machine learning task. Distinguish the target from the input features. [3 Marks]

> **Callout:** **Target variable = LateDelivery (Yes/No).**

- The **target variable** is the thing we want to predict.
- Here, the target is **LateDelivery**.
- It has two possible values: **Yes** or **No**.
- So this is a **binary classification** problem.
- It is **supervised learning** because the historical dataset already has known answers for LateDelivery.

> **Callout:** **Machine learning task = supervised binary classification.**

### Target vs input features

- **Input features** are the information used to make the prediction.
- The input features are:
  - **OrderValue**
  - **DistanceToRestaurant**
  - **RestaurantPreparationTime**
  - **WeatherCondition**
  - **DeliveryPartnerExperience**
  - **OrderPlacedTime**
- The **target** is **LateDelivery**.
- The features are also called **independent variables** or **predictors**.
- The target is also called the **dependent variable** or **class label**.

> **Callout:** Features = “what we know before delivery.”  
> Target = “what we want to predict.”

### Simple example

- If an order has **long distance**, **bad weather**, and **long preparation time**, the model may predict **LateDelivery = Yes**.
- The model learns the relationship between the features and the target from historical data.

---

### (ii) WeatherCondition contains inconsistent category labels, while RestaurantPreparationTime has missing values. Recommend appropriate preprocessing steps for these issues. [4 Marks]

> **Callout:** Two separate problems: **inconsistent categories** and **missing numeric values**.

### A. WeatherCondition — inconsistent category labels

- Inconsistent labels mean the same weather may be written in different ways.
- Examples: **“Rain”, “rainy”, “RAIN”, “Raining”**.
- These should be treated as the **same category**.

Recommended steps:

- **Inspect all unique values** in WeatherCondition.
- **Standardize the labels**:
  - Convert to lowercase.
  - Remove extra spaces.
  - Fix spelling errors.
  - Map synonyms to one canonical label.
- Example mapping:
  - “Rain”, “rainy”, “RAIN” → **Rain**
  - “Sunny”, “clear” → **Clear**
- **Validate** the cleaned labels.
- Then apply **encoding** such as **one-hot encoding** if the model needs numeric input.

> **Callout:** Clean the categories **before encoding**. Do not one-hot encode messy labels directly.

### B. RestaurantPreparationTime — missing values

- RestaurantPreparationTime is a **numeric** feature.
- Missing values must be handled before training.

Recommended steps:

- **Check how many values are missing**.
- If very few missing:
  - **Impute with the median** (or mean).
  - Median is often better because it is **robust to outliers**.
- If many missing:
  - Consider **dropping the feature** if it is not useful.
  - Or use a **model-based imputation** method.
- Add a **missing-value indicator** column if missingness itself may be informative.
- **Fit the imputation method only on the training set**, then apply it to the test set.

> **Callout:** Do **not** calculate the median using the test set. That causes **data leakage**.

### Summary table

| Issue | Feature | Recommended preprocessing |
|---|---|---|
| Inconsistent category labels | WeatherCondition | Standardize, clean, map synonyms, then encode |
| Missing numeric values | RestaurantPreparationTime | Impute with median/mean, or model-based; add missing indicator if useful |

> **Callout:** Final answer: **Clean and standardize WeatherCondition categories; impute RestaurantPreparationTime missing values using training-set statistics such as the median.**

---

### (iii) Explain why the test set should remain separate from model training and how data leakage could lead to an overly optimistic evaluation. [3 Marks]

> **Callout:** The test set is like a **final exam**. It must not be seen during training.

### Why the test set should remain separate

- The test set is used to **estimate how well the model performs on unseen data**.
- If the model is trained on the test set, the evaluation is **not fair**.
- A separate test set gives an **unbiased estimate** of real-world performance.
- It helps detect **overfitting**.
- It supports **fair model selection** and comparison.

> **Callout:** Training data = “study material.”  
> Test data = “final exam questions.”  
> Do not study from the exam questions.

### What is data leakage?

- **Data leakage** happens when information from the test set or target leaks into training.
- The model gets access to information it should **not** have during training.
- This can make the model look **much better** than it really is.

### Examples of data leakage

- Fitting **scalers, imputers, or encoders** on the **whole dataset** before splitting.
- Using the **test set** for feature selection.
- Using **future information** to predict past events.
- Including a feature that is **directly derived from the target**.
- Duplicate rows appearing in both train and test sets.
- Tuning hyperparameters on the **test set** instead of a validation set.

> **Callout:** Data leakage = **test information sneaks into training**.

### How leakage causes overly optimistic evaluation

- The model may **memorize** test-related patterns.
- The test score becomes **artificially high**.
- The model may perform **poorly on truly new data**.
- The evaluation no longer reflects real deployment performance.

> **Callout:** Final answer: **Keep the test set separate so evaluation is unbiased. Data leakage gives the model unfair information, producing an overly optimistic score that may not hold in real use.**
