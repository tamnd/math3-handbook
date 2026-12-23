---
title: The Golden-Thompson inequality
---

::: theorem thm:mci-golden-thompson (Golden-Thompson inequality) {lean="none: not in Mathlib"}
Let $A$ and $B$ be symmetric $n \times n$ matrices. Then
$$ \operatorname{tr} e^{A+B} \le \operatorname{tr}(e^A e^B) . $$ {#eq:mci-golden-thompson}
:::

This is the **Golden-Thompson inequality**. For commuting $A$ and $B$ it is an equality (@exr:mci-commuting). The proof cuts both exponentials into $q$ equal parts. For large $q$ the parts nearly commute, and $(e^{A/q} e^{B/q})^q$ is close to $e^{A+B}$. So it is enough to sort the $2q$ factors of the product, and to show that sorting makes the trace larger.

::: lemma lem:mci-sorting (Sorting the factors) {lean="none: not in Mathlib"}
Let $U$ and $V$ be positive semidefinite $n \times n$ matrices and $q = 2^k$ with $k \ge 0$. Then $\operatorname{tr}\big( (UV)^q \big) \le \operatorname{tr}(U^q V^q)$. Also $\lvert \operatorname{tr} Z^{2q} \rvert \le \operatorname{tr}\big( (ZZ^{\mathsf T})^q \big)$ for every real $n \times n$ matrix $Z$.
:::

::: proof
We use $\operatorname{tr}(XY) = \operatorname{tr}(YX)$, and the Cauchy-Schwarz inequality for the entries, $\lvert \operatorname{tr}(XY) \rvert \le \lVert X \rVert_F \lVert Y \rVert_F$. Call the first statement $a_k$ and the second one $b_k$. For $q = 1$ the statement $a_0$ is an equality, and $b_0$ is $\lvert \operatorname{tr}(ZZ) \rvert \le \lVert Z \rVert_F^2$. Let $k \ge 1$, and let $a_j$ and $b_j$ be true for $j < k$.

For $b_k$ put $W = Z^2$ and $r = q/2$. Then $b_{k-1}$ gives $\lvert \operatorname{tr} Z^{2q} \rvert = \lvert \operatorname{tr} W^{2r} \rvert \le \operatorname{tr}\big( (WW^{\mathsf T})^r \big)$. In $(WW^{\mathsf T})^r = (Z Z Z^{\mathsf T} Z^{\mathsf T})^r$ we move the first factor $Z$ to the end. With $U = ZZ^{\mathsf T}$ and $V = Z^{\mathsf T} Z$ the statement $a_{k-1}$ and Cauchy-Schwarz give
$$ \operatorname{tr}\big( (UV)^r \big) \le \operatorname{tr}(U^r V^r) \le \lVert U^r \rVert_F \lVert V^r \rVert_F = \big( \operatorname{tr} U^{q} \big)^{1/2} \big( \operatorname{tr} V^{q} \big)^{1/2} = \operatorname{tr}\big( (ZZ^{\mathsf T})^q \big) , $$
because $\operatorname{tr} V^q = \operatorname{tr} U^q$, again by a cyclic move.

For $a_k$ let $Z = UV$. By $b_{k-1}$, $\operatorname{tr}\big( (UV)^q \big) \le \operatorname{tr}\big( (UV^2U)^{q/2} \big) = \operatorname{tr}\big( (U^2 V^2)^{q/2} \big)$, and $a_{k-1}$ for $U^2$ and $V^2$ bounds this by $\operatorname{tr}(U^q V^q)$.
:::

::: proof (Proof of @thm:mci-golden-thompson)
Let $q = 2^k$, $U = e^{A/q}$ and $V = e^{B/q}$. Then $U^q = e^A$ and $V^q = e^B$, and @lem:mci-sorting gives
$$ \operatorname{tr}\big( (e^{A/q} e^{B/q})^q \big) \le \operatorname{tr}(e^A e^B) . $$
It remains to show that $(UV)^q \to e^{A+B}$ as $q \to \infty$. Let $E = e^{(A+B)/q}$ and $a = \lVert A \rVert + \lVert B \rVert$. The two exponential series agree with $I + (A + B)/q$ up to terms of the order $q^{-2}$, so $\lVert E - UV \rVert \le K/q^2$ with a $K$ that does not depend on $q$. The norms of $E$ and $UV$ are at most $e^{a/q}$. Now replace the factors one after the other:
$$ \lVert E^q - (UV)^q \rVert = \Big\lVert \sum_{j=0}^{q-1} E^j (E - UV) (UV)^{q-1-j} \Big\rVert \le q \, e^a \, \frac{K}{q^2} \to 0 . $$
The trace is a continuous function of the matrix.
:::

@fig:mci-golden shows both sides for the matrices of @ex:mci-two-traces. Here $\operatorname{tr}(e^{sA} e^{sB}) = 2 \cosh^2 s$ and $\operatorname{tr} e^{s(A+B)} = 2 \cosh(\sqrt2 s)$. The two series agree up to $s^3$, and the difference begins with $\frac13 s^4$. The two matrices that we multiply for a small $s$ are close to $I$, and matrices close to $I$ nearly commute.

::: figure fig:mci-golden {fig=p8-mci-golden width=0.85}
The traces of $e^{sA} e^{sB}$, dashed, and $e^{s(A+B)}$, solid, against $s$, for the matrices of @ex:mci-two-traces.
:::

::: example ex:mci-three (Three matrices)
The inequality $\operatorname{tr} e^{A+B+C} \le \lvert \operatorname{tr}(e^A e^B e^C) \rvert$ is false. The three matrices
$$ A = s \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} , \qquad B, C = \frac s2 \begin{bmatrix} -1 & \pm\sqrt3 \\ \pm\sqrt3 & 1 \end{bmatrix} $$
have the sum $0$, so $\operatorname{tr} e^{A+B+C} = 2$ for every $s$. For $\sinh s = \sqrt2$, that is, $s = 1.146$, the trace of $e^A e^B e^C$ is $0$ (@exr:mci-three).
:::

So @eq:mci-golden-thompson cannot be used on $N$ summands in one step. It splits off one factor, and the rest stays in one exponential. The next section works in this way.

::: check chk:mci-golden-thompson
1. Is $\operatorname{tr}(e^A e^B)$ always positive for symmetric $A$ and $B$?
2. Show that $\operatorname{tr}\big( (UV)^2 \big) \le \operatorname{tr}(U^2 V^2)$ for symmetric $U$ and $V$, by computing $\lVert UV - VU \rVert_F^2$.
3. In which step of the proof of @lem:mci-sorting is it used that $q$ is a power of $2$?
:::
