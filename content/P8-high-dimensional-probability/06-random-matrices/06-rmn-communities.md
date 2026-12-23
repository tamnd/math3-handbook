---
title: Two groups in a network
---

A network of $n$ people is a table: $a_{ij} = 1$ if $i$ and $j$ know each other, and $0$ if not. Suppose that the people are in two groups, and that two people of the same group know each other more often. We see the table and not the groups. Can we find them?

::: definition def:rmn-block-model (Two groups of the same size) {lean="none: a random graph with two groups is not in Mathlib"}
Let $n$ be even, $0 < q < p \le 1$, and let $v \in \{-1, 1\}^n$ have the sum $0$. The two groups are $\{ i : v_i = 1 \}$ and $\{ i : v_i = -1 \}$. The **stochastic block model** is the random symmetric matrix $A$ with independent entries $a_{ij} \in \{0, 1\}$ for $i \le j$, where $\mathbb{P}(a_{ij} = 1)$ is $p$ if $i$ and $j$ are in the same group and $q$ if not.
:::

The diagonal has the probability $p$ too, which makes the mean simple. In a network without loops the diagonal is $0$. This changes the matrix by a diagonal matrix with a norm of at most $1$.

With $e = (1, \ldots, 1)$ the mean is
$$ \bar A = \mathbb{E} A = \frac{p + q}{2} \, e e^{\mathsf T} + \frac{p - q}{2} \, v v^{\mathsf T} . $$ {#eq:rmn-mean-matrix}
The vectors $e$ and $v$ are orthogonal and $\lvert e \rvert^2 = \lvert v \rvert^2 = n$. So $\bar A$ has the eigenvalues $n \frac{p+q}{2}$ and $n \frac{p-q}{2}$, and all others are $0$. The signs of the second eigenvector $v / \sqrt n$ are the two groups. The table that we see is $\bar A$ plus noise. When is an eigenvector of $A$ near the one of $\bar A$?

::: theorem thm:rmn-davis-kahan (Davis-Kahan theorem for one eigenvector) {lean="none: not in Mathlib"}
Let $S$ and $T$ be real symmetric $n \times n$ matrices with the eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n$ of $S$ and $\lambda_1' \ge \cdots \ge \lambda_n'$ of $T$. Fix $k$, and suppose that $\gamma = \min_{j \ne k} \lvert \lambda_j - \lambda_k \rvert > 0$. Let $x$ and $y$ be unit vectors with $Sx = \lambda_k x$ and $Ty = \lambda_k' y$, and let $\alpha \in [0, \frac\pi2]$ be the angle between the lines through $x$ and $y$. Then
$$ \sin \alpha \le \frac{2 \lVert S - T \rVert}{\gamma} , \qquad \min_{s \in \{-1, 1\}} \lvert x - s y \rvert \le \frac{2 \sqrt2 \, \lVert S - T \rVert}{\gamma} . $$ {#eq:rmn-davis-kahan}
:::

This is a form of the **Davis-Kahan theorem**. An eigenvector is known only up to the sign, so the second bound has the best of two signs.

::: proof
By Weyl's inequality (@cor:man-weyl) $\lvert \lambda_k' - \lambda_k \rvert \le \lVert S - T \rVert$. So
$$ \lvert (S - \lambda_k) y \rvert \le \lvert (S - T) y \rvert + \lvert (T - \lambda_k') y \rvert + \lvert \lambda_k' - \lambda_k \rvert \le 2 \lVert S - T \rVert . $$
Write $y = \langle y, x \rangle x + h$ with $h$ orthogonal to $x$. Then $\lvert \langle y, x \rangle \rvert = \cos \alpha$ and $\lvert h \rvert = \sin \alpha$. The vector $h$ is a combination of eigenvectors of $S$ for the other eigenvalues (@thm:spectral-real), so $\lvert (S - \lambda_k) y \rvert = \lvert (S - \lambda_k) h \rvert \ge \gamma \lvert h \rvert$. This is the first bound. For the sign $s$ with $s \langle x, y \rangle = \cos \alpha$, $\lvert x - s y \rvert^2 = 2 - 2 \cos \alpha \le 2 (1 - \cos^2 \alpha) = 2 \sin^2 \alpha$.
:::

The gap is necessary. For $\gamma = 0$ the eigenvector $x$ itself is not determined, and a small change of $S$ can turn it by any angle. @fig:rmn-angle has an example with $\gamma = 1$.

::: figure fig:rmn-angle {fig=p8-rmn-angle width=0.85 panels=2}
(a) The unit eigenvectors $x$ of $S = \operatorname{diag}(2, 1)$ and $y$ of $T = S + E$ for the largest eigenvalue, where $E$ has zeros on the diagonal and $0.3$ beside it. The angle is $\alpha = 15.5$ degrees, and the grey line is a part of the unit circle. (b) The solid line is $\sin \alpha$ if the entry of $E$ is $r$ in place of $0.3$, so that $\lVert E \rVert = r$. The dashed line is the bound $2r$.
:::

::: theorem thm:rmn-communities (Finding two groups) {lean="none: rests on thm:rmn-upper"}
Let $A$ be the table of @def:rmn-block-model, and let $\mu = \min(q, p - q)$. Let $w$ be a unit eigenvector of $A$ for the second largest eigenvalue. For a sign $s \in \{-1, 1\}$ count the people $i$ for which $s w_i$ does not have the sign of $v_i$. With a probability of at least $1 - 2e^{-n}$ this number is at most $C / \mu^2$ for one of the two signs. The constant $C = 1{,}152$ is enough.
:::

::: proof
*Step 1: the noise.* Let $E = A - \bar A$ and let $x$ be a unit vector. Then
$$ \langle Ex, x \rangle = \sum_i E_{ii} x_i^2 + \sum_{i < j} 2 E_{ij} x_i x_j $$
is a sum of independent terms with mean $0$. Each $E_{ij}$ is in an interval of length $1$. The squares of the weights have the sum $\sum_i x_i^4 + 4 \sum_{i<j} x_i^2 x_j^2 \le 2 \lvert x \rvert^4 = 2$. By Hoeffding's inequality (@thm:hoeffding) $\mathbb{P}( \lvert \langle Ex, x \rangle \rvert \ge u ) \le 2e^{-u^2}$. As in the proof of @thm:rmn-upper, now with one net of $9^n$ points, $u^2 = n \log 9 + t^2$ and @eq:rmn-net-symmetric,
$$ \mathbb{P}\big( \lVert E \rVert \le 3 (\sqrt n + t) \big) \ge 1 - 2e^{-t^2} \qquad (t \ge 0) , $$ {#eq:rmn-noise}
since $2 \sqrt{\log 9} < 3$. With $t = \sqrt n$ this is $\lVert E \rVert \le 6 \sqrt n$ with a probability of at least $1 - 2e^{-n}$.

*Step 2: the gap.* The second eigenvalue $n \frac{p-q}{2}$ of $\bar A$ has the distance $nq$ from the first one and $n \frac{p-q}{2}$ from $0$. So $\gamma \ge n \mu / 2$, and $\gamma > 0$.

*Step 3: the count.* By @thm:rmn-davis-kahan there is a sign $s$ with $\big\lvert \frac{v}{\sqrt n} - s w \big\rvert \le 2 \sqrt2 \cdot \frac{6 \sqrt n}{n \mu/2} = \frac{24 \sqrt2}{\mu \sqrt n}$. We multiply by $\sqrt n$ and take squares:
$$ \sum_{i=1}^n \big( v_i - s \sqrt n \, w_i \big)^2 \le \frac{1{,}152}{\mu^2} . $$
If $s w_i$ does not have the sign $v_i = \pm 1$, then the term number $i$ is at least $1$. So there are at most $1{,}152/\mu^2$ such $i$.
:::

The number of errors does not grow with $n$, for fixed $p$ and $q$. The constant is far too large for small networks: for $\mu = 0.1$ the bound is $115{,}200$ people. In a real sample the method does much better.

::: example ex:rmn-network (Four hundred people)
Let $n = 400$, $p = 0.3$ and $q = 0.1$. The eigenvalues of $\bar A$ are $400 \cdot 0.2 = 80$ and $400 \cdot 0.1 = 40$. In the sample of @fig:rmn-network the three largest eigenvalues of $A$ are $81.3$, $41.3$ and $15.2$, and the noise has the norm $\lVert E \rVert = 15.3$. The signs of the second eigenvector give the two groups without an error. @exr:rmn-errors counts the errors for smaller $p - q$.
:::

::: figure fig:rmn-network {fig=p8-rmn-network width=1.0 panels=3}
One table with $n = 400$, $p = 0.3$ and $q = 0.1$. (a) The part of the table for the first $100$ people, with a dot for each $1$. (b) The same part after a sort of these people by the entries of the second eigenvector $w$. (c) The sorted entries of $\sqrt n \, w$ for all people. The dashed lines are at $-1$ and $1$, the values for $\bar A$.
:::

Many large networks have probabilities $p$ and $q$ that tend to $0$ as $n$ grows. For them the bound @eq:rmn-noise is too weak, since it does not use that the entries have a small variance. Chapter 7 repairs this.

::: check chk:rmn-communities
1. Where does the proof use $q > 0$? Which eigenvector causes trouble for $q = 0$?
2. Why can the theorem not say which group is which?
3. Let $S = \operatorname{diag}(1, 1)$. Find for each unit vector $y$ a matrix $T$ near $S$ that has $y$ as the eigenvector for its largest eigenvalue.
:::
