---
title: Benign or malignant
---

The Wisconsin diagnostic data of Street, Wolberg and Mangasarian describe 569 breast tumours, 212 malignant and 357 benign [@street1993]. A thin needle took cells from each tumour, and a program measured the cell nuclei in an image. There are 10 quantities, such as the radius, the texture, the area and the concave points, a measure of the number of concave parts of the outline. For each, the data give the mean over the nuclei, the standard error and the mean of the three largest values. So each tumour has 30 measurements. Most of the chapter uses the 10 means; @sec:clf-logistic and @sec:clf-irls also use all 30.

## Classifiers and test errors

Let the classes be $1, \dots, K$. A classifier is a function $g$ from $\mathbb{R}^p$ to $\{1, \dots, K\}$: it assigns the class $g(x)$ to the measurements $x$. For the tumours $K = 2$, and we write the classes as 1 for malignant and 0 for benign. A method builds $g$ from training data $(x_1, y_1), \dots, (x_n, y_n)$, where $y_i$ is the class of $x_i$.

The error of $g$ on its own training data is optimistic. The rule that copies the class of the nearest training point makes no error on the training data, but it makes 14 errors on new tumours (@sec:clf-knn). So we hold back a test set. We shuffle the 569 tumours by the method of Fisher and Yates with the generator of Chapter 7 and the seed 20261111. The first 169 tumours form the test set, with 59 malignant, and the other 400 form the training set, with 153 malignant. This is the split of Chapter 11. Each measurement is standardized by the mean and the standard deviation of the 400 training tumours (@def:dmx-standardized). The test error of a classifier is the number of test tumours that it assigns to the wrong class, and the test error rate is that number divided by 169.

## A rule with one measurement

The simplest rule compares one measurement with a threshold. Among the 10 means, the mean concave points separates the training tumours best. The rule "malignant when the mean concave points exceeds 0.04846" makes 37 errors on the 400 training tumours. No other threshold on any of the 10 means makes fewer. @fig:clf-opening draws the threshold as a dashed line.

On the 169 test tumours the rule makes 13 errors. They are of two kinds. A table that counts the test points of each class by the class that the rule assigns is the **confusion matrix** of the rule. For this rule it is:

| true class | called malignant | called benign | total |
| --- | --- | --- | --- |
| malignant | 56 | 3 | 59 |
| benign | 10 | 100 | 110 |

The 10 benign tumours called malignant are [[false-positive|false positives]], and the 3 malignant tumours called benign are false negatives. A false positive leads to more tests; a false negative leaves a cancer untreated. So the two kinds of error have different costs, and @sec:clf-bayes moves the threshold for them. @sec:clf-roc follows the two kinds of error as the threshold moves.

The rest of the chapter uses all 10 means at once. The errors that it reaches on the same test set are 9 for linear discriminant analysis, 10 for quadratic discriminant analysis, 12 for the logistic model and 10 for 15 nearest neighbours. With all 30 measurements and a small penalty, the logistic model makes 2 (@sec:clf-irls).

::: check chk:clf-opening
1. What fraction of the training tumours does the rule of the dashed line classify correctly? What fraction of the test tumours?
2. The test set has 59 malignant tumours among 169. How many errors does the rule "always benign" make on it?
3. Why may the threshold not be chosen to make the fewest errors on the test set?
:::
