#### Instructions

## 1. Assignment Objective  

This assignment assesses your ability to develop an end-to-end supervised classification workflow using a real-world dataset. 

- You will investigate and prepare raw data, 
- Establish a reliable validation strategy, 
- Train and interpret multiple  classifiers, and 
- Recommend a final model based on evidence. 
The emphasis is on sound analytical decisions and clear reasoning, not simply on producing code or maximizing a single score.  

> [!NOTE]
> Core models: Logistic Regression, Decision Tree, Rule-Based Classification, and k-Nearest Neighbours (kNN).

## 2. General Instructions  

Select exactly one dataset from the approved options in Section 3. Each option supports a binary classification task.  
- Use Python. You may use pandas, NumPy, Matplotlib, Seaborn, and scikit-learn. You may use another rule-learning package only if you document its installation and method.  
- Download the data from the linked source and acknowledge the dataset creator/source in your report. Follow any access, licence, or attribution requirements stated on the source page. 
- Do not copy a pre-built notebook or another person’s analysis. Write your own workflow, explanations, visualizations, and conclusions. Cite any external material, code, or reference used.
- Keep the original raw dataset unchanged. Perform transformations in code so that your work can be reproduced from the raw file.  
- Use a fixed random seed and report it. Keep a separate test set untouched until final model comparison.  
- For every major preprocessing or modelling choice, state what you did, why you did it, and what evidence supports the decision.

## 3. Dataset Selection  
Choose one dataset from the list below. The target column shown is the recommended classification outcome; verify  
its exact spelling and coding in the downloaded file.  
[Dataset](https://lumen.bitspilani-digital.edu.in/content/enforced/7215-T1-26_MDSDF405/Machine_Learning_Classification_Assignment.docx.pdf)

## 4. Task A — Data Understanding and Preprocessing  

Build a defensible preparation workflow before fitting any classifier. 
Include code, output evidence, and short written explanations for the following items.  
- A1. Dataset overview: Report the number of rows and columns, variable names, data types, target definition, and the number and percentage of observations in each target class. Summarize the main patterns you notice from exploratory analysis. 
- A2. Data quality audit: Identify missing values (including placeholders such as ?, Unknown, or blank strings), exact and near-duplicate records, inconsistent category labels, invalid values, and possible outliers. Quantify each issue rather than only displaying a few examples. 
- A3. Treatment decisions: For every issue identified in A2, explain whether you will impute, standardize, merge categories, remove, cap, transform, or retain the affected data. Justify the decision and discuss the risk of information loss or distortion. Do not remove outliers automatically.
- A4. Attribute classification: Classify every predictor as nominal, ordinal, binary, discrete numeric, continuous numeric, or date/time, as appropriate. Explain at least four non-obvious classifications (for example, an integer-coded category, a count variable, an ordered category, or an identifier).
- A5. Feature preparation: Handle missing values using suitable methods for numeric and categorical columns. Explain why mean, median, mode, a separate “Unknown” category, or row/column removal is appropriate in each case.  
    - Encode categorical variables. Distinguish nominal from ordinal variables and explain the encoding selected for each.  
    - Scale numeric variables where appropriate. Compare or justify StandardScaler and MinMaxScaler. State which algorithms are sensitive to scale and why.
    - Create at least two meaningful derived features from the selected dataset. Explain their business or analytical relevance and ensure that they can be computed using information available at prediction time.
    - Identify columns that should be excluded, such as pure identifiers, redundant fields, post-outcome information, or leakage variables. Explain each exclusion.
 - A6. Data splitting: Create training and test sets. Use a stratified split for classification unless you justify another approach. State the split ratio, random seed, and why the strategy is suitable. For data with a meaningful time dimension, discuss whether a time-based split would provide a more realistic estimate.
 - A7. Leakage-safe workflow: Explain how you ensure that imputation, encoding, feature selection, and scaling are fitted on training data only. Implement preprocessing in a reproducible pipeline or an equivalent structure. Do not use test- set information during fitting or tuning.
 - A8. Class imbalance: Determine whether the target is imbalanced. Explain how imbalance could affect accuracy and other metrics. State whether you will use class weights, resampling, or no balancing intervention, and justify the choice. Any resampling must be applied to the training data only.  
## 5. Task B — Logistic Regression: Training and Evaluation  

- B1. Train a Logistic Regression classifier using the prepared training data. Establish a baseline model and report the key configuration, including regularization and solver choices.
- B2. Evaluate the model on the test set using a confusion matrix and the following measures: accuracy, precision, recall (sensitivity), specificity, negative predictive value (NPV), F1-score, and ROC-AUC. Include PR-AUC where class imbalance is material. Define the positive class clearly.
- B3. Tune the regularization strength C using at least four values spanning weaker and stronger regularization (for example, 0.01, 0.1, 1, and 10). Use cross-validation on the training set. Present the results and explain how regularization affects model complexity and generalization.
- B4. Interpret the final model: identify at least five influential coefficients, explain the direction of their relationship with the predicted class, and discuss the limitations of interpreting coefficients when predictors are correlated or encoded  into multiple columns.
- B5. Discuss the decision threshold. Compare the default 0.50 threshold with at least one alternative selected using validation data. Explain the effect on false positives, false negatives, precision, and recall. Do not choose a threshold by optimizing on the test set.
## 6. Task C — Decision Tree: Training, Tuning and Interpretation  
 - C1. Train a Decision Tree Classifier using the same training and test partitions used for Logistic Regression.
 - C2. Evaluate it using a confusion matrix, accuracy, precision, recall, specificity, negative predictive value (NPV), F1- score, and ROC-AUC. Use the same positive-class definition and metric calculation approach as in Task B.
 - C3. Tune max_depth, min_samples_split, and min_samples_leaf. Show how changing each parameter affects training and validation performance. Explain the resulting underfitting or overfitting behaviour using the bias-variance trade- off.
 - C4. Visualize the final pruned/tuned tree. Make the plot readable by controlling depth or displaying a useful subset of levels. State the feature names and class labels.
 - C5. Trace at least two root-to-leaf decision paths. Translate the conditions into plain language and explain how each path leads to a predicted class. Include the number or proportion of training examples covered by each path, where available.
 - C6. Identify the most influential features according to the tree. Explain why impurity-based feature importance should be interpreted cautiously, especially for high-cardinality or correlated predictors.

## 7. Task D — Rule-Based Classification  
    
- Create a classifier that expresses predictions as understandable IF–THEN rules. Use one of the following approaches:  
    - Option 1 (recommended): Convert the tuned Decision Tree from Task C into a set of root-to-leaf rules.  
    - Option 2: Use a rule-induction method such as RIPPER (for example, a compatible implementation of the  
    algorithm). Clearly identify the package, algorithm, and configuration.

- D1. Present at least five readable IF–THEN rules. Each rule must include its conditions and predicted class. If the method produces more than five rules, summarize the complete rule set or explain how the displayed rules were selected.  
- D2. Explain rule precedence, overlap, and what happens when no rule matches. If you create a default rule, state how its predicted class is selected.
- D3. Evaluate the rule-based classifier on the untouched test set using a confusion matrix, accuracy, precision, recall, specificity, negative predictive value (NPV), F1-score, and ROC-AUC where the method provides suitable scores. Report rule coverage or the percentage of records receiving a non-default prediction.
- D4. Compare the rule set with the full Decision Tree. Discuss interpretability, number of rules, coverage, complexity, and any loss in predictive performance. Explain when a simpler rule set may be preferable.

## 8. Task E — k-Nearest Neighbours (kNN)  

- E1. Train a kNN classifier using the scaled feature set. Evaluate at k = 1, 3, 5, 7, 9, and 11. Keep the train/test split and evaluation procedure consistent with the earlier models. 
- E2. Plot validation accuracy and at least one class-sensitive metric (F1-score or recall) against k. Identify the value of k that performs best under your stated selection criterion.
- E3. Demonstrate the effect of feature scaling empirically. Fit kNN once without scaling and compare the result with the scaled version. Explain how variables with larger numeric ranges can dominate distance calculations.
- E4. Explain how changing k affects bias and variance. Discuss why a very small k may be sensitive to noise and why a very large k may oversmooth local patterns.
- E5. Briefly comment on the effect of distance metric and neighbour weighting. Compare at least two reasonable configurations (for example, Euclidean versus Manhattan distance, or uniform versus distance weighting), using validation data for selection.
## 9. Task F — Final Model Comparison and Selection  
 
 - Compare the final Logistic Regression, Decision Tree, Rule-Based, and kNN models on the same held-out test set. A model must not be selected solely because it has the highest accuracy.
- F1. Create one comparison table containing, at minimum, accuracy, precision, recall, specificity, NPV, F1-score, ROC- AUC, and the selected decision threshold (where relevant). Clearly indicate when a metric is unavailable for a rule learner.
- F2. Choose the best model for the dataset and intended use case. Define the priority of the evaluation criteria before making the choice. For example, explain whether false negatives or false positives are more costly and how that affects the preferred metric.
- F3. Defend your recommendation by considering predictive performance, interpretability, stability, computational cost, ease of deployment, and the consequences of model errors. Explain why the runner-up model was not selected.
- F4. State the limitations of your analysis and identify two improvements you would investigate with more time or  
    additional data.

## 10. Submission Requirements  

- A clearly structured Jupyter Notebook (.ipynb) containing executable code, outputs, plots, and markdown explanations. The notebook must run from top to bottom after the dataset path is configured.
    - A concise report (PDF or DOCX) summarizing the problem, dataset, preprocessing decisions, model configurations, evaluation results, model comparison, and final recommendation. Include references and the dataset source link.  
    - A final comparison table for all four model families and the requested interpretation evidence (tree diagram, decision paths, and rule set).
    - A short reproducibility note listing Python version, important package versions, random seed, and any non- standard libraries used.  
    - Use clear chart titles, axis labels, legends, and readable metric tables. Ensure that all reported metrics correspond to the same test set unless a different evaluation split is explicitly justified.

> [!NOTE]
> Submission quality check: 
> - The notebook should distinguish training, validation/cross-validation, and test results.  
> - The test set is for final evaluation only. 
> - Any preprocessing or resampling that learns from data must be fitted using the training portion, not the full dataset.

## 11. Final Reminder

The quality of the submission will be judged by the clarity of the reasoning, the correctness of the experimental process, the strength of the interpretation, and how convincingly the final model is matched to the intended use case.  
Dataset source links are provided in Section 3; include the relevant citation and attribution in your own report.



