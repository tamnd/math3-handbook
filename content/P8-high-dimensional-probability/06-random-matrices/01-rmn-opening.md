---
title: The size of a table of noise
---

Let $A$ be a real $m \times n$ matrix with the singular values $s_1(A) \ge \cdots \ge s_n(A) \ge 0$. For $m < n$ we add zeros to the list, so that it always has $n$ members. The largest one is the norm $\lVert A \rVert$. The orthonormal basis of the singular value decomposition (@thm:svd) gives $\lvert Ax \rvert^2 = \sum_k s_k(A)^2 y_k^2$, where $y_k$ are the coordinates of $x$ in this basis. So
$$ s_1(A) = \lVert A \rVert = \max_{\lvert x \rvert = 1} \lvert Ax \rvert , \qquad s_n(A) = \min_{\lvert x \rvert = 1} \lvert Ax \rvert . $$ {#eq:rmn-extreme}
The matrix changes every length by a factor between these two numbers.

::: example ex:rmn-signs (A thousand rows of signs)
Let $m = 1{,}000$ and $n = 250$, and let the entries of $A$ be independent random signs. Fix a unit vector $x$. The coordinates of $Ax$ are independent with the mean $0$, the variance $1$ and a bounded sub-Gaussian norm (@eq:sgv-signs), so $\mathbb{P}\big( \big\lvert \lvert Ax \rvert - \sqrt m \big\rvert \ge t \big) \le 2e^{-ct^2}$, where $\sqrt m = 31.6$ (@eq:rvd-norm-tail). In the sample of @fig:rmn-opening the lengths for $250$ random unit vectors are between $29.8$ and $34.1$. The singular values are not concentrated in this way. They fill the interval from $16.1$ to $47.0$.

The ends of the interval are near $\sqrt m - \sqrt n = 15.8$ and $\sqrt m + \sqrt n = 47.4$. In $100$ samples $s_1(A)$ was between $46.4$ and $48.0$, and $s_{250}(A)$ between $15.5$ and $16.4$.
:::

::: figure fig:rmn-opening {fig=p8-rmn-opening width=1.0 panels=2}
One matrix of $1{,}000 \times 250$ random signs. (a) A histogram of the lengths $\lvert Ax \rvert$ for $250$ independent random unit vectors $x$. (b) A histogram of the $250$ singular values. The dashed lines are at $\sqrt m - \sqrt n$ and $\sqrt m + \sqrt n$, the solid line in each panel is at $\sqrt m$.
:::

A direction that does not depend on $A$ sees the length $\sqrt m$. The maximum in @eq:rmn-extreme is over all directions, also over those that depend on $A$, and it is larger by $\sqrt n$. A concentration inequality bounds $\lvert Ax \rvert$ for one $x$, and the union bound treats finitely many. The sphere has infinitely many points. How can a bound for one direction give a bound for all of them?

The answer has two parts. A finite set of about $e^{Cn}$ points comes close to every point of the sphere, and $\lvert Ax \rvert$ changes little between near points. The tail for one direction must then beat the number $e^{Cn}$. A Gaussian tail $e^{-t^2}$ does this for $t = C \sqrt n$, and this is the size of the deviation in @fig:rmn-opening.

::: check chk:rmn-opening
1. Let all entries of an $m \times n$ matrix be equal to the same random sign. What are its singular values?
2. The matrix of @ex:rmn-signs has $\sum_k s_k(A)^2 = \lVert A \rVert_F^2$. What is this number, and what is the root of the mean of the $s_k(A)^2$?
:::
