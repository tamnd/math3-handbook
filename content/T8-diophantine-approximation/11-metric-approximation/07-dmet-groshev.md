---
title: Systems of linear forms
---

Let $m, n \geq 1$. We now choose $nm$ numbers at random: the entries of a matrix $A$ with $n$ rows and $m$ columns, a point of the torus $\mathbb{T}^{nm} = [0, 1)^{nm}$. For $q \in \mathbb{Z}^m$ let $\lVert Aq\rVert$ be the largest distance of a coordinate of $Aq$ to the integers, and let $\lvert q\rvert$ be the largest absolute value of a coordinate of $q$. Dirichlet's theorem gives infinitely many $q$ with $\lVert Aq\rVert < \lvert q\rvert^{-m/n}$ or with $Aq \in \mathbb{Z}^n$ (@cor:dgeo-infinitely-many).

::: theorem thm:dmet-groshev (Khinchin and Groshev) {lean="none: Mathlib has only the convergent half, for one number"}
Let $\psi \geq 0$ not increase, and let $m \geq 2$. If $\sum_rr^{m-1}\psi(r)^n = \infty$, then for almost all $A$ there are infinitely many $q \in \mathbb{Z}^m$ with $\lVert Aq\rVert < \psi(\lvert q\rvert)$. If the sum converges, then almost no $A$ has infinitely many such $q$.
:::

This is the **Khinchin-Groshev theorem** [@groshev1938]. It is also true for $m = 1$. The case $m = n = 1$ is @cor:dmet-khinchin. Khinchin proved the case $m = 1$, $n \geq 2$ under the stronger condition that $q\psi(q)^n$ decreases [@khinchin1926]. The form for every $\psi$ that does not increase is in [@beresnevichvelani2009], and we state it without a proof. For $m \geq 2$ the proof is easier than for one number, because two vectors that are not parallel give independent sets (@fig:dmet-strips).

::: figure fig:dmet-strips {fig=t8-dmet-strips width=0.95}
The torus for $m = 2$, $n = 1$. Left: the strips $\lVert x + 2y\rVert < \frac18$. Middle: the strips $\lVert2x - y\rVert < \frac18$. Each set has the measure $\frac14$. Right: the intersection has the measure $\frac1{16} = \frac14 \cdot \frac14$.
:::

::: lemma lem:dmet-independent (Vectors that are not parallel) {lean="none: Mathlib has no such statement on the torus"}
Let $0 \leq \psi \leq \frac12$ and $B_q = \{ A \in \mathbb{T}^{nm} : \lVert Aq\rVert < \psi(\lvert q\rvert) \}$ for $q \in \mathbb{Z}^m$, $q \neq 0$. Then $\operatorname{leb}(B_q) = (2\psi(\lvert q\rvert))^n$. If $q$ and $q'$ are not parallel, then $\operatorname{leb}(B_q \cap B_{q'}) = \operatorname{leb}(B_q)\operatorname{leb}(B_{q'})$.
:::

::: proof
The conditions for the $n$ rows are the same, and each concerns its own row. So by the product measure (N6, @thm:fub-product-measure) both claims follow from the case $n = 1$. Let $x \in \mathbb{T}^m$ be the row.

If $q$ and $q'$ are not parallel, the linear map $T(x) = (x \cdot q, x \cdot q')$ from $\mathbb{R}^m$ to $\mathbb{R}^2$ is surjective. Modulo $1$ it gives a map from $\mathbb{T}^m$ to $\mathbb{T}^2$. For a Borel set $F \subseteq \mathbb{T}^2$ let $\nu(F)$ be the measure of the set of the $x \in \mathbb{T}^m$ with $T(x) \in F$. Then $\nu(F + T(y)) = \nu(F)$ for all $y$, since the measure of $\mathbb{T}^m$ does not change under translations. So $\nu$ is invariant under all translations of $\mathbb{T}^2$. Continue it with period $1$ to $\mathbb{R}^2$. By the uniqueness of the Lebesgue measure (N6, @thm:omeas-translation-unique) $\nu = \operatorname{leb}$. The two conditions $\lVert x \cdot q\rVert < \psi(\lvert q\rvert)$ and $\lVert x \cdot q'\rVert < \psi(\lvert q'\rvert)$ describe a product of two sets in $\mathbb{T}^2$, with the measure $2\psi(\lvert q\rvert) \cdot 2\psi(\lvert q'\rvert)$. The same argument with $x \mapsto x \cdot q$ gives the first claim.
:::

Now we can prove @thm:dmet-groshev.

::: proof
Let $\psi_1 = \min(\psi, \frac12)$. It does not increase. If $\psi(r) \geq \frac12$ for all $r$, then $\sum r^{m-1}\psi_1(r)^n = \infty$. Otherwise $\psi_1 = \psi$ from some place on. So the sums for $\psi$ and $\psi_1$ both converge or both diverge. In the convergent case $\psi$ tends to $0$, so for large $\lvert q\rvert$ the conditions for $\psi$ and $\psi_1$ are the same. In the divergent case a solution for $\psi_1$ is a solution for $\psi$. So let $\psi \leq \frac12$.

*Convergence.* If $\lvert q\rvert = r$, then one of the $m$ coordinates is $\pm r$, and the others have at most $2r + 1 \leq 3r$ values. So at most $2m3^{m-1}r^{m-1}$ vectors have $\lvert q\rvert = r$, and $\sum_q\operatorname{leb}(B_q)$ is at most a constant times $\sum_rr^{m-1}\psi(r)^n < \infty$. The lemma of Borel and Cantelli gives the claim.

*Divergence.* Let $P$ be the set of the primitive $q \in \mathbb{Z}^m$ whose first coordinate that is not $0$ is positive. Two different elements of $P$ are not parallel. For $r \geq 1$ the set $P$ contains all $q$ with $q_1 = r$, with $1 \leq q_2 \leq r$ prime to $r$, and with $0 \leq q_i \leq r$ for $i \geq 3$. So at least $\varphi(r)r^{m-2}$ elements of $P$ have $\lvert q\rvert = r$. By @eq:dmet-phi-block, for large $k$ the elements with $2^k < \lvert q\rvert \leq 2^{k+1}$ satisfy
$$ \sum_q\operatorname{leb}(B_q) \geq \psi(2^{k+1})^n2^{k(m-2)}\frac{4^k}2 = \tfrac12 \, 2^{km}\psi(2^{k+1})^n \geq 2^{-2m-1}\sum_{2^{k+1}<r\leq2^{k+2}}r^{m-1}\psi(r)^n . $$ {#eq:dmet-groshev-blocks}
In the last step the sum has $2^{k+1}$ terms, each at most $2^{(k+2)(m-1)}\psi(2^{k+1})^n$. So $\sum_{q\in P}\operatorname{leb}(B_q) = \infty$. The sets $B_q$ with $q \in P$ are independent in pairs. By @lem:dmet-quasi-independence almost every $A$ lies in infinitely many of them.
:::

We did not need a zero-one law: exact independence gives the full measure at once.

::: example ex:dmet-one-form (One linear form in two variables)
Let $m = 2$, $n = 1$ and $\psi(r) = r^{-2}$. For every $(x, y)$ Dirichlet's theorem gives infinitely many $q$ with $\lVert q_1x + q_2y\rVert < \lvert q\rvert^{-2}$, or an integer value of $q_1x + q_2y$ for some $q \neq 0$. The theorem agrees, for $\sum r \cdot r^{-2} = \infty$. There are $8\varphi(r)$ primitive vectors with $\lvert q\rvert = r \geq 2$, so $4\varphi(r)$ up to sign, and $4$ up to sign for $r = 1$. With $\psi$ cut at $\frac12$ the sum of the measures for $\lvert q\rvert \leq Q$ is
$$ 4 + 8\sum_{2\leq r\leq Q}\frac{\varphi(r)}{r^2} = 12.89\ldots, \quad 23.97\ldots, \quad 35.17\ldots \quad \text{for } Q = 10, \, 100, \, 1000 . $$ {#eq:dmet-one-form}
It grows like $\frac{48}{\pi^2}\log Q$. For $\psi(r) = \frac1{r^2\log r}$ the sum $\sum r\psi(r)$ still diverges, and almost all pairs have infinitely many solutions. Pairs for which $(x, y)$ is a badly approximable row have only finitely many (@def:dgeo-bad).
:::

::: check chk:dmet-groshev
1. For which $\tau$ do almost all $A$ have infinitely many $q$ with $\lVert Aq\rVert < \lvert q\rvert^{-\tau}$?
2. Let $m = 2$, $n = 1$. Compare $\operatorname{leb}(B_q \cap B_{2q})$ with the product of the measures, for $q = (1, 0)$ and $\psi(1) = \psi(2) = \frac18$.
3. Where does the proof use $m \geq 2$?
:::
