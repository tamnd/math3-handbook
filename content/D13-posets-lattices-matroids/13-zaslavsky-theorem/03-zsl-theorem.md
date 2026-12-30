---
title: The theorem
---

This section adds one hyperplane to an arrangement (@fig:zsl-add) and follows the regions and the relatively bounded regions. Then the recursion @eq:har-recursion turns the result into **Zaslavsky's theorem**.

Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$ with $n \ge 1$, let $H \in \mathcal{A}$, and let $(\mathcal{A}, \mathcal{A}', \mathcal{A}'')$ be the triple at $H$ (@def:har-deletion-restriction). It comes with the point $p \in H$, the basis $w_1, \dots, w_{n-1}$ of the null space $D$ of $a_H$, and the map $\psi$. For $K \in \mathcal{A}'$ with $K \cap H \neq \emptyset$ and $y \in \mathbb{R}^{n-1}$,
$$ f_K(\psi(y)) = c_K \cdot y + a_K \cdot p - b_K . $$
So $f_K \circ \psi$ is an equation of the element $\psi^{-1}(K \cap H)$ of $\mathcal{A}''$. Each element of $\mathcal{A}''$ has this form, maybe for several $K$, and then the equations differ by nonzero factors (@lem:har-same-hyperplane). If $K \cap H = \emptyset$, then by @cor:consistency the matrix with the rows $a_K$ and $a_H$ has the rank $1$. So $a_K$ is a multiple of $a_H$, and $f_K$ is constant on $H$.

The deletion has $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A}$ if $a_H$ lies in the span of the vectors $a_K$ with $K \in \mathcal{A}'$, and $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A} - 1$ otherwise.

::: lemma lem:zsl-recursion (Adding one hyperplane) {lean="none: Mathlib has `Convex` and `Module.finrank` but no arrangements; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$ with $n \ge 1$, and let $(\mathcal{A}, \mathcal{A}', \mathcal{A}'')$ be its triple at $H \in \mathcal{A}$.

1. $R(\mathcal{A}) = R(\mathcal{A}') + R(\mathcal{A}'')$.
2. $\operatorname{rank} \mathcal{A}'' = \operatorname{rank} \mathcal{A} - 1$.
3. If $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A}$, then $B(\mathcal{A}) = B(\mathcal{A}') + B(\mathcal{A}'')$.
4. If $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A} - 1$, then $B(\mathcal{A}) = 0$ and $B(\mathcal{A}') = B(\mathcal{A}'')$.
:::

::: figure fig:zsl-add {fig=d13-zsl-add width=0.5}
The three lines of case 1 make $7$ regions. A new line $H$ meets $4$ of them (shaded), and it cuts each of these in two. The restriction $\mathcal{A}''$ is the $3$ points on $H$, which cut $H$ into $4$ intervals. So $R(\mathcal{A}) = 7 + 4 = 11$.
:::

::: proof
Plan: part 1 matches the regions of $\mathcal{A}''$ with the regions of $\mathcal{A}'$ that $H$ cuts in two (@fig:zsl-add). For parts 3 and 4 we sort these regions by what is bounded.

*Step 1: the regions inside one region of $\mathcal{A}'$.* The sign vector of a point for $\mathcal{A}$ is its sign vector for $\mathcal{A}'$ together with the sign of $f_H$. So each region of $\mathcal{A}$ lies in one region of $\mathcal{A}'$. For a region $C'$ of $\mathcal{A}'$ let $C'_{+}$ and $C'_{-}$ be the sets of the points of $C'$ with $f_H > 0$ and with $f_H < 0$. The regions of $\mathcal{A}$ inside $C'$ are the nonempty sets among $C'_{+}$ and $C'_{-}$. Both are nonempty exactly when $C'$ meets $H$. Indeed, for $x \in C'_{+}$ and $y \in C'_{-}$, the segment $[x, y]$ lies in $C'$ by @prop:zsl-convex and meets $H$. Conversely, for $z \in C' \cap H$ and small $\varepsilon > 0$, the points $z \pm \varepsilon a_H$ lie in $C'$ by @prop:zsl-convex, with $f_H(z \pm \varepsilon a_H) = \pm \varepsilon \, a_H \cdot a_H$. So $R(\mathcal{A})$ is $R(\mathcal{A}')$ plus the number of the regions of $\mathcal{A}'$ that meet $H$.

*Step 2: the regions of $\mathcal{A}''$.* Let $y \in \mathbb{R}^{n-1}$. The point $\psi(y)$ lies on no $K \in \mathcal{A}'$ with $K \cap H = \emptyset$, and it lies on another $K \in \mathcal{A}'$ exactly when $y \in \psi^{-1}(K \cap H)$. So $y$ lies off $\bigcup \mathcal{A}''$ exactly when $\psi(y)$ lies off $\bigcup \mathcal{A}'$. Since $\psi$ is affine, it maps $[y, y']$ onto $[\psi(y), \psi(y')]$, and in the same way $[y, y']$ meets $\bigcup \mathcal{A}''$ exactly when $[\psi(y), \psi(y')]$ meets $\bigcup \mathcal{A}'$. So $y$ and $y'$ lie in the same region of $\mathcal{A}''$ exactly when $\psi(y)$ and $\psi(y')$ lie in the same region of $\mathcal{A}'$. Hence $C' \mapsto C'' = \psi^{-1}(C' \cap H)$ is a bijection from the regions of $\mathcal{A}'$ that meet $H$ onto the regions of $\mathcal{A}''$. With Step 1, this proves part 1.

*Step 3: the rank.* Let $T(a) = (a \cdot w_1, \dots, a \cdot w_{n-1})$ for $a \in \mathbb{R}^n$, so that $c_K = T(a_K)$. The matrix with the rows $w_i$ has the rank $n - 1$, so by @thm:rank-nullity its null space has the dimension $1$. This null space contains $a_H$, so $T(a) = 0$ exactly when $a$ is a multiple of $a_H$. Let $S$ be the span of all $a_K$ with $K \in \mathcal{A}$. It contains $a_H$, so @thm:rank-nullity-maps for $T$ on $S$ gives $\dim T(S) = \operatorname{rank} \mathcal{A} - 1$. The space $T(S)$ is spanned by the $c_K$ with $K \in \mathcal{A}'$ and $K \cap H \neq \emptyset$, since $T(a_K) = 0$ for the other $K$. The normal vectors of the elements of $\mathcal{A}''$ are nonzero multiples of these $c_K$. So $\operatorname{rank} \mathcal{A}'' = \dim T(S)$, which is part 2.

*Step 4: the rank goes down.* Let $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A} - 1$. Let $A'$ be the matrix with the rows $a_K$ for $K \in \mathcal{A}'$. Adding the row $a_H$ raises its rank by $1$, so by @thm:rank-nullity some $u$ has $A' u = 0$ and $a_H \cdot u \neq 0$. Put $v = u / (a_H \cdot u)$. Then
$$ f_K(x + t v) = f_K(x) \quad (K \in \mathcal{A}') , \qquad f_H(x + t v) = f_H(x) + t . $$
Let $C$ be a region of $\mathcal{A}$ and $x \in C$. The points $x + t v$ with $t f_H(x) > 0$ keep all signs, so they lie in $C$, and on them $\lvert f_H \rvert$ takes arbitrarily large values. So no region of $\mathcal{A}$ is relatively bounded, and $B(\mathcal{A}) = 0$. No $a_K$ with $K \in \mathcal{A}'$ is a multiple of $a_H$, so each $K \in \mathcal{A}'$ meets $H$. Let $C'$ be a region of $\mathcal{A}'$ and $x \in C'$. The point $z = x - f_H(x) v$ has the sign vector of $x$ for $\mathcal{A}'$, so $z \in C' \cap H$, and $f_K(x) = f_K(z)$ for $K \in \mathcal{A}'$. So each $f_K$ takes the same values on $C'$ as on $C' \cap H$, that is, as $f_K \circ \psi$ on $C''$. These functions are equations of all elements of $\mathcal{A}''$. Hence $C'$ is relatively bounded exactly when $C''$ is, and Step 2 gives $B(\mathcal{A}') = B(\mathcal{A}'')$.

*Step 5: the rank stays.* Let $\operatorname{rank} \mathcal{A}' = \operatorname{rank} \mathcal{A}$, so $a_H = \sum_{K \in \mathcal{A}'} \gamma_K a_K$ with numbers $\gamma_K$. Then $f_H = \sum_K \gamma_K f_K + d$ for a number $d$, so $f_H$ is bounded where all $f_K$ with $K \in \mathcal{A}'$ are bounded. A region $C'$ of $\mathcal{A}'$ that misses $H$ is a region of $\mathcal{A}$. It is relatively bounded for $\mathcal{A}$ exactly when it is relatively bounded for $\mathcal{A}'$, and it gives no region of $\mathcal{A}''$. Now let $C'$ meet $H$. By the first paragraph of this section, $C''$ is relatively bounded exactly when each $f_K$ with $K \in \mathcal{A}'$ is bounded on $C' \cap H$. We show that the number of relatively bounded sets among $C'_{+}$ and $C'_{-}$ is the number among $C'$ and $C''$. Three cases cover all possibilities (@fig:zsl-bounded).

(a) $C'$ is relatively bounded. Then $C'_{+}$, $C'_{-}$ and $C''$ are relatively bounded, and $2 = 1 + 1$.

(b) $C''$ is not relatively bounded. Then $C'$ is not relatively bounded, and some $f_K$ is unbounded on $C' \cap H$. For $z \in C' \cap H$ and small $\varepsilon > 0$, the points $z \pm \varepsilon a_H$ lie in $C'_{\pm}$, with values of $f_K$ near $f_K(z)$. So $f_K$ is unbounded on $C'_{+}$ and on $C'_{-}$, and $0 = 0 + 0$.

(c) $C''$ is relatively bounded and $C'$ is not. Let $N \ge 1$ be a bound of all $\lvert f_K \rvert$ with $K \in \mathcal{A}'$ on $C' \cap H$. The sets $C'_{+}$ and $C'_{-}$ are not both relatively bounded, since $C' = C'_{+} \cup C'_{-} \cup (C' \cap H)$. We show that one of them is relatively bounded, so that $1 = 0 + 1$.

First, if $f_H$ is bounded on $C'_{+}$, then $C'_{+}$ is relatively bounded. Let $0 < f_H \le Q$ on $C'_{+}$, fix $y_0 \in C'_{-}$, and put $q = -f_H(y_0) > 0$. For $x \in C'_{+}$, let $\lambda = f_H(x) / (f_H(x) + q)$. By @eq:zsl-affine the point $z = (1 - \lambda) x + \lambda y_0$ of $C'$ has $f_H(z) = 0$, so $\lvert f_K(z) \rvert \le N$. Since $1 - \lambda \ge q / (Q + q)$,
$$ \lvert f_K(x) \rvert = \frac{\lvert f_K(z) - \lambda f_K(y_0) \rvert}{1 - \lambda} \le \frac{(N + \lvert f_K(y_0) \rvert)(Q + q)}{q} . $$
In the same way, if $f_H$ is bounded on $C'_{-}$, then $C'_{-}$ is relatively bounded.

Second, $f_H$ is bounded on $C'_{+}$ or on $C'_{-}$. Suppose not, and let $s = 1 + N \sum_K \lvert \gamma_K \rvert$. The set $C'_{+}$ has a point with $f_H > s$ and, as in (b), a point with $f_H < s$. By @eq:zsl-affine, the segment between them gives a point $x \in C'_{+}$ with $f_H(x) = s$. In the same way some $y \in C'_{-}$ has $f_H(y) = -s$. Put $m = (x + y)/2$ and $u = (x - y)/2$. Then $m \in C' \cap H$, so $\lvert f_K(m) \rvert \le N$. The points $x$, $y$ and $m$ lie in $C'$, so the numbers $f_K(x) = f_K(m) + a_K \cdot u$ and $f_K(y) = f_K(m) - a_K \cdot u$ have the sign of $f_K(m)$, so $\lvert a_K \cdot u \rvert < \lvert f_K(m) \rvert \le N$. Hence
$$ s = f_H(x) - f_H(m) = a_H \cdot u = \sum_K \gamma_K \, a_K \cdot u < s , $$
a contradiction. Adding over all regions $C'$ of $\mathcal{A}'$ gives part 3.
:::

::: figure fig:zsl-bounded {fig=d13-zsl-bounded width=0.95}
The three cases of Step 5 for a region $C'$ of $\mathcal{A}'$ and the new line $H$ (vertical); the relatively bounded pieces are shaded. (a) $C'$ is a triangle: both pieces count, and so does $C' \cap H$. (b) $C'$ is a wedge and $C' \cap H$ is a half-line: nothing counts. (c) $C' \cap H$ is a bounded interval: exactly one piece counts, and so does $C' \cap H$.
:::

::: theorem thm:zsl-zaslavsky (Zaslavsky's theorem) {lean="none: Mathlib has `Polynomial.eval` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$ with $n \ge 0$. Then
$$ R(\mathcal{A}) = (-1)^n \chi(\mathcal{A}, -1) , \qquad B(\mathcal{A}) = (-1)^{\operatorname{rank} \mathcal{A}} \chi(\mathcal{A}, 1) . $$ {#eq:zsl-zaslavsky}
:::

::: proof
We use induction on $\lvert \mathcal{A} \rvert$, for all $n$ at the same time. If $\mathcal{A} = \emptyset$, then $\chi(\mathcal{A}, t) = t^n$, both right sides are $1$, and $R(\emptyset) = B(\emptyset) = 1$. Let $\mathcal{A} \neq \emptyset$. Then $n \ge 1$, and we take $H \in \mathcal{A}$ and the triple at $H$. Both $\mathcal{A}'$ and $\mathcal{A}''$ have fewer elements than $\mathcal{A}$, so the theorem holds for them. Let $r = \operatorname{rank} \mathcal{A}$. By @eq:har-recursion and part 1 of @lem:zsl-recursion,
$$ (-1)^n \chi(\mathcal{A}, -1) = (-1)^n \chi(\mathcal{A}', -1) + (-1)^{n-1} \chi(\mathcal{A}'', -1) = R(\mathcal{A}') + R(\mathcal{A}'') = R(\mathcal{A}) . $$
By part 2, $\operatorname{rank} \mathcal{A}'' = r - 1$. If $\operatorname{rank} \mathcal{A}' = r$, then in the same way part 3 gives
$$ (-1)^r \chi(\mathcal{A}, 1) = (-1)^r \chi(\mathcal{A}', 1) + (-1)^{r-1} \chi(\mathcal{A}'', 1) = B(\mathcal{A}') + B(\mathcal{A}'') = B(\mathcal{A}) . $$
If $\operatorname{rank} \mathcal{A}' = r - 1$, then part 4 gives $(-1)^{r-1} \chi(\mathcal{A}', 1) = B(\mathcal{A}') = B(\mathcal{A}'') = (-1)^{r-1} \chi(\mathcal{A}'', 1)$. So $\chi(\mathcal{A}, 1) = 0 = B(\mathcal{A})$.
:::

So both numbers depend only on the poset $L(\mathcal{A})$ with its dimensions. Each interval $[\hat{0}, x]$ of $L(\mathcal{A})$ is a geometric lattice with the rank $n - \dim x$ (@prop:har-geometric), so $(-1)^{n - \dim x} \mu(x) > 0$ by part 3 of @thm:mfl-sign. Hence each term of $(-1)^n \chi(\mathcal{A}, -1) = \sum_x (-1)^{n - \dim x} \mu(x)$ is positive, and
$$ R(\mathcal{A}) = \sum_{x \in L(\mathcal{A})} \lvert \mu(x) \rvert . $$ {#eq:zsl-mu-sum}
For the four cases of @sec:har-opening, @eq:zsl-zaslavsky gives the numbers of @sec:zsl-opening. The program `examples/D13/regions` lists the regions by their sign vectors, with exact rational numbers. Its tests check @eq:zsl-zaslavsky on $300$ random arrangements in dimensions $1$ to $3$, with parallel hyperplanes and arrangements that are not essential, and each part of @lem:zsl-recursion on $150$ more.

::: check chk:zsl-theorem

1. Let $\mathcal{A}$ be the lines $x = 0$, $y = 0$ and $x = 1$ in $\mathbb{R}^2$, and $H$ the line $x = 1$. Which part of @lem:zsl-recursion applies? Check it.
2. Use @eq:zsl-zaslavsky to find $R$ and $B$ for one line in $\mathbb{R}^n$, for each $n \ge 1$.
:::
