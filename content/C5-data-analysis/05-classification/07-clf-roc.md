---
title: Measuring a classifier
---

The error rate counts both kinds of error as equal, and it depends on one threshold. Most of our classifiers give a score $s(x)$ and call class 1 when $s(x) > c$: the posterior of LDA, the linear predictor $x^T \hat\beta$, the fraction of malignant neighbours. This section measures the scores themselves.

## Sensitivity, specificity and the ROC curve

Call the malignant tumours positive. For a threshold $c$, the [[test-sensitivity|sensitivity]] is the fraction of positives with $s > c$, and the [[test-specificity|specificity]] is the fraction of negatives with $s \le c$. A lower $c$ raises the sensitivity and lowers the specificity. The ROC curve shows all thresholds at once.

::: definition def:clf-roc (ROC curve)
Let $s_1, \dots, s_n$ be scores of points with classes $y_i \in \{0, 1\}$, with $n_1 \ge 1$ points of class 1 and $n_0 \ge 1$ of class 0. For a threshold $c$, put
$$ F(c) = \frac{\#\{i : y_i = 0, \ s_i > c\}}{n_0} , \qquad T(c) = \frac{\#\{i : y_i = 1, \ s_i > c\}}{n_1} . $$
The **ROC curve** is the broken line through the points $(F(c), T(c))$ in the order of falling $c$, from $(0, 0)$ to $(1, 1)$. A group of equal scores gives one straight segment. The **area under the ROC curve** (**AUC**) is the area between this line and the horizontal axis.
:::

::: lean def:clf-roc
:::

$F(c)$ is one minus the specificity, the rate of [[false-positive|false positives]], and $T(c)$ is the sensitivity. The name comes from radar, where it described the receiver operating characteristic of a detector.

::: algorithm alg:clf-roc (ROC curve and AUC)
Input: scores $s_i$ with classes $y_i \in \{0, 1\}$, both classes present.
1. Sort the indices by falling score.
2. Set $(x, y) = (0, 0)$ and $A = 0$.
3. For each group of equal scores, in the sorted order, let $a$ be its number of class 1 points and $b$ its number of class 0 points. Add $\frac{b}{n_0} \big( y + \frac{a}{2 n_1} \big)$ to $A$, then move to $(x + b / n_0, \, y + a / n_1)$ and record the point.
4. Return the recorded points and $A$.
:::

The cost is $O(n \log n)$, for the sort. The functions `ROC` and `Trapezoid` of the package `classify` follow these steps.

## The area as a probability

::: theorem thm:clf-auc (The AUC counts pairs)
The AUC equals
$$ \frac{1}{n_0 n_1} \sum_{i : y_i = 1} \ \sum_{j : y_j = 0} \Big( \mathbf{1}\{s_i > s_j\} + \tfrac12 \mathbf{1}\{s_i = s_j\} \Big) . $$ {#eq:clf-auc}
So it is the probability that a random positive scores above a random negative, with ties counted as one half.
:::

::: proof
Number the groups of equal scores $g = 1, 2, \dots$ in the order of falling score, and let group $g$ have $a_g$ positives and $b_g$ negatives. Let $P_g$ be the number of positives in the groups before $g$. The segment of group $g$ starts at the height $P_g / n_1$ and ends at $(P_g + a_g) / n_1$, over a width $b_g / n_0$. The area under it is a trapezoid,
$$ \frac{b_g}{n_0} \cdot \frac{P_g + a_g / 2}{n_1} = \frac{1}{n_0 n_1} \Big( b_g P_g + \tfrac12 a_g b_g \Big) . $$
Here $b_g P_g$ is the number of pairs of a negative in group $g$ and a positive with a higher score. Also, $a_g b_g$ is the number of pairs of a negative and a positive both in group $g$. Each pair of a positive and a negative is counted once, at the group of its negative. Summing over $g$ gives @eq:clf-auc.
:::

::: lean thm:clf-auc
:::

The sum in @eq:clf-auc is the Mann-Whitney statistic divided by $n_0 n_1$. An AUC of 1 means that every positive scores above every negative, and 1/2 is the value of a score with no information. The AUC does not change when a strictly increasing function is applied to the scores, so it measures the ranking and not the probabilities.

## Four classifiers on the test tumours

We fit LDA, QDA, the logistic model and 15-NN on the 10 mean measurements of the 400 training tumours, and score the 169 test tumours, 59 malignant and 110 benign. The scores are the posterior $\hat p(x)$ for LDA and QDA, the linear predictor for the logistic model and the malignant fraction for 15-NN. Each rule uses the threshold $1/2$ on its probability. The table gives the errors at that threshold, and @fig:clf-roc draws all thresholds.

| Classifier | Errors | Sensitivity | Specificity | AUC |
|---|---|---|---|---|
| LDA | 9 | 0.898 | 0.973 | 0.9844 |
| QDA | 10 | 0.915 | 0.955 | 0.9895 |
| logistic | 12 | 0.949 | 0.918 | 0.9881 |
| 15-NN | 10 | 0.949 | 0.936 | 0.9865 |

::: figure fig:clf-roc {fig=c5-clf-roc width=0.95}
The ROC curves of LDA, QDA, the logistic model and 15-NN on the 169 test tumours, 59 malignant and 110 benign, with the 10 mean measurements. Only the corner with a false positive rate up to 0.4 and a sensitivity from 0.6 is drawn. The dots mark the thresholds of the table. The AUCs are 0.9844, 0.9895, 0.9881 and 0.9865.
:::

LDA makes the fewest errors and QDA has the largest AUC. The differences are a tumour or two. With an error rate near 0.06 on 169 tumours, the standard error of the rate is about $\sqrt{0.06 \cdot 0.94 / 169} = 0.018$, three tumours. The test set cannot rank these four classifiers.

The curves answer two questions of screening. To catch all 59 malignant test tumours, LDA and the logistic model must also flag 31 of the 110 benign ones, QDA 28 and 15-NN 48. If at most 5 benign tumours may be flagged, LDA and QDA catch 56 of the 59 malignant ones, the logistic model 55 and 15-NN 53. These thresholds are read off the test set, so the counts are optimistic, as the choice of $k$ in @sec:clf-knn was.

For screening, a doctor would move along the curve towards a higher sensitivity, as @prop:clf-cost-threshold says for unequal costs. That proposition needs good probabilities, not only a good ranking. A classifier is calibrated if, among the points to which it gives the probability $0.8$, about 80 percent are positive. The AUC does not see calibration, and 15-NN, whose probabilities take only 16 values, is a poor guide to it.

## What we did not cover

Decision trees, random forests and boosting split the space into boxes and vote. Neural networks learn features and end with the softmax of @def:clf-softmax. Support vector machines, the other main linear classifier, are in Chapter 11 (@sec:krn-svm). Naive Bayes estimates each $f_k$ as a product of one-dimensional densities. The theory that bounds the test error by the training error belongs to C12 Mathematics of Machine Learning. The books in the notes treat all of these.

::: check chk:clf-roc
1. What are the ROC curve and the AUC of a classifier whose scores put every positive above every negative?
2. Why does replacing $s$ by $e^s$ not change the ROC curve?
3. If the threshold $c$ lies below every score, what are the sensitivity and the specificity?
:::
