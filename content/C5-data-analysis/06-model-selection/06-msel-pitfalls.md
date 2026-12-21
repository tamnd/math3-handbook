---
title: Pitfalls
---

Cross-validation is honest only if every step that looks at the responses is repeated inside each fold. This section shows on simulated noise how large the error of a shortcut can be, and how nested cross-validation repairs it.

## Selection outside the folds

A common analysis has many measurements and few rows. It first keeps the measurements that differ most between the classes, and then cross-validates a classifier on the kept measurements. The selection has used the labels of all rows, including the rows that each fold later holds out.

We simulate data without any signal. Each of 50 data sets, with the seeds 1 to 50, has 50 rows. The generator SplitMix64 with the seed of the set draws three things in this order. First comes a label 0 or 1 per row by a fair coin, then 1000 standard normal features per row, then the 10 folds of @alg:msel-kfold. The features are independent of the labels, so every classifier has the true error rate 1/2.

The classifier is the nearest centroid rule: it assigns a row to the class whose mean of the kept features is nearer. It keeps the $m$ features with the largest difference of the two class means. We cross-validate it in two ways.

- Outside: choose the $m$ features once on all 50 rows, then run 10-fold cross-validation of the rule on these features.
- Inside: in each fold, choose the $m$ features on the 45 training rows of the fold, and measure the rule on the 5 rows held out.

::: figure fig:msel-pitfall {fig=c5-msel-pitfall width=0.85}
The 10-fold cross-validated error rate of the nearest centroid rule on simulated noise, against the number $m$ of kept features on a logarithmic scale. Each point is the mean over 50 data sets with 50 rows and 1000 features each. With the features chosen inside the folds the estimate stays near the true error 1/2 (dotted). With the features chosen once on all rows it falls toward 0.
:::

With the selection inside the folds, the mean error rate lies between 0.47 and 0.52 for every $m$, as it should. With the selection outside, it is 0.307 for $m = 1$ and 0.010 for $m = 100$. The second analysis would report an almost perfect classifier for pure noise. Among 1000 features of noise, some differ between the two classes of 50 given rows by chance, and the selection finds them with the help of the rows that it will later predict.

::: pitfall pit:msel-select-outside (Selection before cross-validation)
Every choice made with the responses belongs inside the folds: the choice of the measurements, of the degree, of a weight, and also standardization or imputation that use the data. If a choice is made once on all rows, cross-validation measures how well the choice fits these rows, not how well the method predicts new ones. P2 gave the same warning for intervals after a choice (@pit:ols-select-then-test).
:::

## Nested cross-validation

The error of the chosen model is a second trap. In @sec:msel-cv the least cross-validated error of the lasso, 0.422, is the least of 100 noisy values, so it is biased downward as an estimate of the error of the chosen fit. The choice and the estimate need different data.

Both can happen inside one data set, by **nested cross-validation**. The outer loop splits the rows into $K$ folds. For each outer fold, an inner cross-validation on the other rows chooses the model, the chosen model is fitted to these rows, and its loss is measured on the outer fold. The mean of the outer losses estimates the error of the whole procedure, the choice included. With $K = 10$ outer folds and 10 inner folds and 100 weights, it needs $10 \cdot 10 \cdot 100$ fits plus the 10 refits, which warm starts make cheap for the lasso.

The outer estimate measures a procedure, not one fitted model. Each outer fold may choose a different weight. The final model is the choice of the inner procedure on all the rows, and the nested estimate is its honest error.

## Rows that are not exchangeable

Cross-validation assumes that the rows are independent draws, so that a held-out row is like a new row. Two common cases break this.

- Time order. If the rows are measurements over time, a random fold lets the fit use the future to predict the past. Hold out blocks of time, and fit only on earlier blocks.
- Groups. If several rows come from one patient, one car model or one wine maker, a random fold puts rows of one group on both sides. Assign whole groups to the folds.

In both cases a random split gives an error estimate that is too small, for the same reason as above: the fit has seen something close to the row that it predicts.

::: check chk:msel-pitfalls
1. A program standardizes all 1199 training wines and then runs 10-fold cross-validation. Which rows took part in the standardization of the first fold that should not have?
2. Why does the inside error in @fig:msel-pitfall not fall below 1/2 as $m$ grows?
3. With 5 outer folds and 10 inner folds and a grid of 20 models, how many fits does nested cross-validation need?
:::
