---
title: The best fit is not the best model
---

A model is for new data. This section defines the error on the training data and the error on new data, and shows how far apart they can be.

## Training cars and test cars

We take the 392 complete cars of Chapter 2 and draw one uniform number per car, in the order of the file, from the generator SplitMix64 with the seed 7. The 50 cars with the smallest numbers are the training cars, and the other 342 are the test cars. As in @sec:linm-basis, the horsepower is mapped onto $[-1, 1]$ by $t = (2\,\text{hp} - 276)/184$, and the fit of degree $d$ is least squares on the columns $1, t, \dots, t^d$.

The training cars have between 46 and 200 horsepower. Ten test cars have more than 200 horsepower, so the test set also asks for predictions outside the range of the training data.

::: definition def:msel-training-error (Training error)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be the training data, and let $\hat f$ be the function fitted to them. With the squared loss, the **training error** of $\hat f$ is
$$ \overline{\operatorname{err}} = \frac{1}{n} \sum_{i=1}^n \big(y_i - \hat f(x_i)\big)^2 . $$
:::

::: lean def:msel-training-error
:::

::: definition def:msel-test-error (Test error)
Let the pairs $(x_i, y_i)$ be independent draws of a random pair $(X, Y)$, and let $(X^0, Y^0)$ be a new draw, independent of them. The **test error** of the fitted function is
$$ \operatorname{Err}_{\mathcal T} = E\big[(Y^0 - \hat f(X^0))^2 \mid \mathcal T\big] , $$ {#eq:msel-test-error}
where $\mathcal T$ is the training data. Its mean over the training sets is the expected test error $\operatorname{Err} = E\,\operatorname{Err}_{\mathcal T}$. The test error is also called the generalization error.
:::

::: lean def:msel-test-error
:::

A test set of $m$ new pairs estimates $\operatorname{Err}_{\mathcal T}$ by the mean squared error $\frac{1}{m}\sum_k (y^0_k - \hat f(x^0_k))^2$. For a classifier the loss is $0$ for a right label and $1$ for a wrong one. Then the test error is the misclassification rate on new data, and the count of errors on a test set of $m$ pairs estimates $m$ times it. Chapter 5 calls that count the test errors (@sec:clf-opening).

## Training error and test error against the degree

@fig:msel-fits shows three of the fits, and @fig:msel-opening gives both errors for the degrees 1 to 12.

::: figure fig:msel-fits {fig=c5-msel-fits width=0.85}
The polynomial fits of degree 1, 3 and 12 of the fuel economy on the horsepower, fitted to the 50 training cars (dark). The 342 test cars are grey. The curve of degree 12 bends toward single training cars, and between 180 and 200 horsepower it leaves the frame, with 433 miles per gallon at 195 horsepower. Past 200 horsepower it falls below the frame.
:::

The training error falls at every step, from 25.4 at degree 1 to 17.2 at degree 12. It must fall: the columns of degree $d$ are among the columns of degree $d + 1$, so the larger fit can do whatever the smaller fit does. The test error falls from 24.5 at degree 1 to 19.1 at degree 2. Then it rises at every step: 19.5 at degree 3, 5268 at degree 8 and $6.6 \cdot 10^{8}$ at degree 12.

The large errors come from the ends. At 200 horsepower, the largest value in the training data, the fits of degree 1, 3 and 12 give 6.8, 11.3 and 10.0 miles per gallon. Beyond it the curve of degree 12 falls to $-357781$ at 230 horsepower, and the ten cars above 200 horsepower carry most of its test error. Between the training cars it swings too: it reaches 433 at 195 horsepower, where no training car lies.

A fit that follows the noise of its training data, so that a simpler fit of the same family predicts new data better, is said to show **overfitting**. The degree is a measure of complexity. As it rises, the fit can follow more of the truth, and also more of the noise. The training error rewards both, and the test error rewards only the first.

## What the rest of the chapter does

The test set chose degree 2. But a test set that has chosen a model can no longer measure it honestly, as @sec:rgl-choose already noted for the wines. And often there is no test set to spare: the data are few, and every row is needed for the fit. So the rest of the chapter estimates the test error from the training data.

::: check chk:msel-opening
1. A model predicts every car by the mean fuel economy of the training cars. Is its training error larger or smaller than that of the line?
2. Why can the training error of degree 12 not exceed the training error of degree 11?
3. The ten test cars above 200 horsepower are removed from the test set. Would you expect degree 12 to win then?
:::
