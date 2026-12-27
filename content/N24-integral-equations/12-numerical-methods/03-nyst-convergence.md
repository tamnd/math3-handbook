---
title: Why the method converges
---

Let a convergent sequence of rules on $[a, b]$ be given, as in @sec:fdet-series. The rule number $n$ has the nodes $x_{n,j}$ and the weights $w_{n,j}$, the sums $\sum_j |w_{n,j}|$ have a common bound $W$, and the rules converge to the integral for each continuous function. The rules of Gauss, the trapezoid rules and the rules of Simpson are of this kind. The weights are positive there, so $\sum_j |w_{n,j}| = b - a$. For arbitrary weights the bound follows from the convergence, by the theorem of Banach and Steinhaus (@prop:omap-quadrature).

Let $K_n$ be the operators @eq:nyst-operator of these rules. They do not converge to $K$ in the norm. They have two weaker properties, and together these are enough.

::: definition def:nyst-collectively-compact (Collectively compact)
Let $X$ be a Banach space. A sequence of operators $K_n \in B(X)$ is **[[collectively-compact|collectively compact]]** if the set
$$ \mathcal{S} = \{ K_n u : n \ge 1 , \; u \in X , \; \lVert u \rVert \le 1 \} $$
has a compact closure.
:::

Each single operator of such a sequence is compact. The word *collectively* says that one compact set holds the images of the unit ball under all of them.

::: proposition prop:nyst-collective (Nyström's operators) {lean="none: the library has no quadrature rules for integral equations"}
Let $k$ be continuous on $[a, b]^2$, and let the operators $K_n$ belong to a convergent sequence of rules. Then $K_n u \to Ku$ in the maximum norm for each $u \in C[a, b]$, and the sequence $K_n$ is collectively compact.
:::

::: proof
Let $M = \max |k|$ and $\omega(\delta) = \sup \{ |k(x, y) - k(x', y)| : |x - x'| \le \delta \}$. By the uniform continuity of $k$ we have $\omega(\delta) \to 0$ as $\delta \to 0$. For $\lVert u \rVert \le 1$,
$$ \lVert K_n u \rVert \le WM , \qquad |(K_n u)(x) - (K_n u)(x')| \le W \, \omega(|x - x'|) . $$
So $\mathcal{S}$ is bounded and equicontinuous. By @thm:asc-arzela-ascoli its closure is compact.

Let $u$ be fixed. For each $x$ the function $k(x, \cdot) u$ is continuous, so $(K_n u)(x) \to (Ku)(x)$. This is convergence at each point. For the maximum norm let $\varepsilon > 0$, and choose points $p_1, \dots, p_r$ such that each $x$ has a distance of at most $\delta$ to one of them, with $(W + b - a) \, \omega(\delta) \lVert u \rVert \le \varepsilon$. For $n$ large the difference $K_n u - Ku$ is at most $\varepsilon$ at the points $p_i$, and so it is at most $2\varepsilon$ everywhere.
:::

@fig:nyst-compact shows the difference between the two sets. The functions $u$ in the unit ball are arbitrary. Their images under all operators $K_n$ lie in one narrow family of curves.

::: figure fig:nyst-compact {fig=n24-nyst-compact width=0.95}
Left: 12 continuous functions $u$ with $\lVert u \rVert \le 1$. Right: their images $K_n u$ for the kernel $\frac12 e^{xy}$ and the trapezoid rules with $n = 4$, $8$ and $16$ steps. All 36 curves have slopes of at most $.52$, so a few of them are close to all others.
:::

::: lemma lem:nyst-product (Products converge in the norm) {lean="none: the library has no collectively compact sequences"}
Let $K_n \in B(X)$ be collectively compact, and let $K_n u \to Ku$ for each $u \in X$. Then $K$ is compact, $\sup_n \lVert K_n \rVert < \infty$, and
$$ \lVert (K_n - K) K_n \rVert \to 0 , \qquad \lVert (K_n - K) K \rVert \to 0 . $$
:::

::: proof
The closure $\overline{\mathcal{S}}$ is compact, so it is bounded, and $\sup_n \lVert K_n \rVert < \infty$. For $\lVert u \rVert \le 1$ the limit $Ku$ of $K_n u$ lies in $\overline{\mathcal{S}}$. So $K$ is bounded, and it is compact.

Let $T_n = K_n - K$ and $c = \sup_n \lVert T_n \rVert < \infty$. Let $\varepsilon > 0$. Since $\overline{\mathcal{S}}$ is compact, there are finitely many $s_1, \dots, s_r \in \overline{\mathcal{S}}$ such that each $s \in \overline{\mathcal{S}}$ has a distance of at most $\varepsilon$ to one of them. Then
$$ \lVert T_n s \rVert \le \lVert T_n (s - s_i) \rVert + \lVert T_n s_i \rVert \le c \, \varepsilon + \max_{i \le r} \lVert T_n s_i \rVert . $$
The last term tends to 0, because there are finitely many $s_i$ and $T_n s_i \to 0$ for each of them. So $\sup_{s \in \overline{\mathcal{S}}} \lVert T_n s \rVert \to 0$. For $\lVert u \rVert \le 1$ both $K_n u$ and $Ku$ lie in $\overline{\mathcal{S}}$. This gives the two limits.
:::

The lemma says why $\lVert (K_n - K) K_n \rVert$ is small and $\lVert K_n - K \rVert$ is not. The bad functions of @prop:nyst-no-norm have narrow valleys. The functions $K_n u$ have a common modulus of continuity, and none of them can have such valleys. On a compact set convergence at each element is uniform convergence.

## The theorem of Anselone

For $\lVert K_n - K \rVert \to 0$ the inverse of $I - K_n$ would come from the Neumann series around $(I - K)^{-1}$. We have only the products. So we need a formula in which $K_n - K$ always stands before $K_n$.

::: theorem thm:nyst-anselone (Anselone) {lean="none: the library has no collectively compact sequences"}
Let $X$ be a Banach space, let $K_n \in B(X)$ be collectively compact, and let $K_n u \to Ku$ for each $u \in X$. Suppose that $u - Ku = 0$ has only the solution $u = 0$. Then $L = (I - K)^{-1}$ exists in $B(X)$, and
$$ \delta_n = \lVert L \rVert \, \lVert (K_n - K) K_n \rVert \to 0 . $$

1. For each $n$ with $\delta_n < 1$ the operator $I - K_n$ is a bijection of $X$, and
$$ \lVert (I - K_n)^{-1} \rVert \le \frac{1 + \lVert L \rVert \, \lVert K_n \rVert}{1 - \delta_n} . $$ {#eq:nyst-anselone-inverse}
2. Let $g \in X$, $u = Lg$ and $u_n = (I - K_n)^{-1} g$. Then
$$ \frac{\lVert K_n u - Ku \rVert}{1 + \lVert K_n \rVert} \le \lVert u_n - u \rVert \le \lVert (I - K_n)^{-1} \rVert \, \lVert K_n u - Ku \rVert . $$ {#eq:nyst-anselone-error}

In particular $u_n \to u$, and there are numbers $n_0$ and $C$ that do not depend on $g$ with $\lVert u_n - u \rVert \le C \lVert K_n u - Ku \rVert$ for all $n \ge n_0$.
:::

::: proof
The plan has four steps.

1. A guess for the inverse of $I - K_n$ comes from the identity $(I - K)^{-1} = I + (I - K)^{-1} K$.
2. The guess is a left inverse, up to an error that contains only $(K_n - K) K_n$.
3. So $I - K_n$ is one to one. It is onto by Fredholm's alternative, since $K_n$ is compact.
4. The equation for $u_n - u$ has the right side $K_n u - Ku$.

*Step 1.* By @lem:nyst-product $K$ is compact. By @thm:fred-alternative $I - K$ is a bijection with a bounded inverse $L$, and $L = I + LK$. The lemma also gives $\delta_n \to 0$. Let $B_n = I + LK_n$.

*Step 2.* We compute
$$ B_n (I - K_n) = I - K_n + L K_n - L K_n K_n = I - L \big( (I - K) K_n - K_n + K_n K_n \big) = I - L (K_n - K) K_n . $$ {#eq:nyst-left-inverse}
In the second step $K_n$ is written as $L (I - K) K_n$.

*Step 3.* Let $v \in X$ and $h = v - K_n v$. By @eq:nyst-left-inverse $v = B_n h + L (K_n - K) K_n v$, so $\lVert v \rVert \le \lVert B_n \rVert \lVert h \rVert + \delta_n \lVert v \rVert$. If $\delta_n < 1$, then
$$ \lVert v \rVert \le \frac{\lVert B_n \rVert}{1 - \delta_n} \, \lVert v - K_n v \rVert \qquad (v \in X) . $$
So $I - K_n$ is one to one. Since $K_n$ is compact, @thm:fred-alternative says that it is onto. The inequality is then the bound @eq:nyst-anselone-inverse, because $\lVert B_n \rVert \le 1 + \lVert L \rVert \lVert K_n \rVert$.

*Step 4.* From $u_n - K_n u_n = g = u - Ku$ we get
$$ (I - K_n)(u_n - u) = g - u + K_n u = K_n u - Ku . $$ {#eq:nyst-error-equation}
This gives both inequalities of @eq:nyst-anselone-error, the first one with $\lVert I - K_n \rVert \le 1 + \lVert K_n \rVert$. By @lem:nyst-product the numbers $\lVert K_n \rVert$ have a bound $\kappa$. Take $n_0$ with $\delta_n \le \frac12$ for $n \ge n_0$, and $C = 2 (1 + \lVert L \rVert \kappa)$.
:::

Step 3 used the compactness of $K_n$ a second time. A left inverse shows only that an operator is one to one. The right shift on $\ell^2$ has a left inverse and is not onto.

The theorem reduces the question about the equation to a question about one integral. The number $\lVert K_n u - Ku \rVert$ is the largest error of the rule for the functions $y \mapsto k(x, y) u(y)$, where $u$ is the exact solution. The method is as good as the rule, and by the first inequality of @eq:nyst-anselone-error it is not better. The operator $K$ need not be small. The theorem needs only that $I - K$ is one to one.

## A bound that a program can check

The numbers in the theorem can be computed. Let $e_n(x, s)$ be the error of the rule for the function $y \mapsto k(x, y) k(y, s)$, that is $\sum_i w_i k(x, x_i) k(x_i, s) - \int_a^b k(x, y) k(y, s) \, dy$. Then $((K_n - K) K_n u)(x) = \sum_j w_j e_n(x, x_j) u(x_j)$. As in @eq:nyst-operator-norm this gives
$$ \lVert (K_n - K) K_n \rVert = \max_{a \le x \le b} \, \sum_{j} |w_j| \, |e_n(x, x_j)| . $$ {#eq:nyst-defect}

::: example ex:nyst-bound (The bound for the kernel of Section 1)
For $k(x, y) = \frac12 e^{xy}$ on $[0, 1]$ we have $\lVert K \rVert = \frac12 (e - 1) = .8591$. So $\lVert L \rVert \le \frac{1}{1 - .8591} = 7.10$. We take this number for $\lVert L \rVert$ in the theorem. A program computes @eq:nyst-defect for the trapezoid rule, with maxima over 201 points.

| steps | $\lVert K_n - K \rVert$ | $\lVert (K_n - K) K_n \rVert$ | $\delta_n$ | $\lVert K_n u - Ku \rVert$ | bound for $\lVert u_n - u \rVert$ | $\lVert u_n - u \rVert$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.79 | .1426 | 1.012 | .500 | none | 2.21 |
| 2 | 1.74 | .0321 | .228 | .131 | 1.23 | .355 |
| 4 | 1.72 | .0078 | .055 | .0331 | .250 | .0814 |
| 8 | 1.72 | .0019 | .014 | .0083 | .0599 | .0199 |
| 16 | 1.72 | .0005 | .0034 | .0021 | .0148 | .0050 |

The second column does not tend to 0. The third one falls like the error of the rule. The theorem applies from 2 steps on, and its bound is about three times the true error.
:::

Here $\lVert K \rVert < 1$, and a Neumann series would also do. In general $\lVert L \rVert$ is not known. Then a program can compute the matrix $(I - A)^{-1}$ for some $n$ and take its norm as an estimate for $\lVert L \rVert$. If this estimate is large, an eigenvalue of $K$ is close to 1, and we need more nodes.

::: pitfall pit:nyst-small-n (The bound begins at $n_0$)
For $n < n_0$ the matrix $I - A$ can be singular, though the equation has one solution for each $g$. Take $k(x, y) = \frac12 \cdot \frac{1}{1 + (x - y)^2}$ on $[-1, 1]$, where $\lVert K \rVert = \arctan 1 = .785$, and the rule with the one node 0 and the weight 2. It is the rule of Gauss with one node, and it is exact for linear functions. But the matrix $I - A$ is the number $1 - 2 \cdot \frac12 = 0$. With two nodes the method works, and @ex:nyst-gauss-rate has its errors. A result for one $n$ proves nothing. Compute with $n$ and with $2n$ nodes and compare.
:::

::: check chk:nyst-convergence
1. Why does the lemma say nothing about $\lVert K_n - K \rVert$? Which set would have to be compact?
2. Let $X$ have finite dimension. Show that each bounded sequence of operators is collectively compact, and that $K_n u \to Ku$ for each $u$ gives $\lVert K_n - K \rVert \to 0$.
3. Which step of the proof of @thm:nyst-anselone fails for operators $K_n$ that are bounded, with $\lVert (K_n - K) K_n \rVert \to 0$, but not compact?
:::
