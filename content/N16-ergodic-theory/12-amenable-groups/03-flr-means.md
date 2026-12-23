---
title: Three definitions
---

@eq:flr-average tells us which finite sets we need.

::: definition def:flr-folner (Følner sequence, amenable group)
A **Følner sequence** of $\Gamma$ is a sequence of finite nonempty sets $F_n \subseteq \Gamma$ with
$$ \frac{\lvert gF_n \triangle F_n \rvert}{\lvert F_n \rvert} \to 0 \qquad \text{for each } g \in \Gamma . $$ {#eq:flr-folner}
An **amenable group** is a countable group that has a Følner sequence.
:::

The sets need not increase, and they need not cover $\Gamma$. It is enough to test generators.

::: lemma lem:flr-generators (Test on generators)
Let $S$ generate $\Gamma$. If @eq:flr-folner holds for each $g \in S$, then $(F_n)$ is a Følner sequence.
:::

::: proof
Multiplication by $s$ is a bijection of $\Gamma$. So $\lvert s^{-1}F \triangle F \rvert = \lvert F \triangle sF \rvert$, and $\lvert stF \triangle F \rvert \le \lvert stF \triangle sF \rvert + \lvert sF \triangle F \rvert = \lvert tF \triangle F \rvert + \lvert sF \triangle F \rvert$. Hence the $g$ with @eq:flr-folner form a subgroup.
:::

::: example ex:flr-cubes (Cubes)
Let $Q_n = [0, n)^d$ be the cube with $n^d$ points of $\mathbb{Z}^d$. The step by a unit vector takes one layer of $n^{d-1}$ points out of $Q_n$ and brings one layer in. The share of the change is $\frac{2n^{d-1}}{n^d} = \frac2n$. So the cubes are a Følner sequence, and $\mathbb{Z}^d$ is amenable. For $d = 2$ these are the squares of @sec:flr-opening.
:::

The second definition speaks of all bounded functions $\varphi : \Gamma \to \mathbb{R}$. For $s \in \Gamma$ let $(L_s\varphi)(g) = \varphi(sg)$.

::: definition def:flr-mean (Invariant mean)
An **invariant mean on a group** $\Gamma$ is a linear functional $m$ on the space of the bounded functions $\varphi : \Gamma \to \mathbb{R}$ with $m(1) = 1$, with $m(\varphi) \ge 0$ for $\varphi \ge 0$, and with $m(L_s\varphi) = m(\varphi)$ for all $s \in \Gamma$.
:::

For $A \subseteq \Gamma$ we write $m(A) = m(1_A)$. So each subset of $\Gamma$ gets a size. This is finitely additive, $m(sA) = m(A)$ and $m(\Gamma) = 1$, but in general $m$ is not a measure. On $\mathbb{Z}$ each point has the size $0$. A [[banach-limit|Banach limit]] is such an object for $\{0, 1, 2, \dots\}$ (@def:hahn-banach-limit).

The third definition uses probabilities $p : \Gamma \to [0, \infty)$ with $\sum_g p(g) = 1$. We move $p$ by $s$ and get $(s \cdot p)(g) = p(s^{-1}g)$. The distance is $\lVert p - q \rVert_1 = \sum_g \lvert p(g) - q(g) \rvert$.

::: definition def:flr-reiter (Reiter's condition)
$\Gamma$ satisfies **Reiter's condition** if for each finite $K \subseteq \Gamma$ and each $\varepsilon > 0$ there is a probability $p$ on $\Gamma$ with $\lVert s \cdot p - p \rVert_1 \le \varepsilon$ for all $s \in K$.
:::

For the uniform probability $p$ on a finite set $F$ we have $\lVert s \cdot p - p \rVert_1 = \lvert sF \triangle F \rvert / \lvert F \rvert$. So a group with a Følner sequence satisfies the condition. The theorem says that nothing is lost.

::: theorem thm:flr-folner (Three definitions of one property)
For a countable group $\Gamma$ these statements are equivalent.

1. $\Gamma$ is amenable, that is, it has a Følner sequence.
2. For each finite $K \subseteq \Gamma$ and each $\varepsilon > 0$ there is a finite nonempty $F \subseteq \Gamma$ with $\lvert sF \triangle F \rvert \le \varepsilon \lvert F \rvert$ for all $s \in K$.
3. There is an invariant mean on $\Gamma$.
4. $\Gamma$ satisfies Reiter's condition.
:::

@fig:flr-definitions shows the proof. We need the next lemma again in @sec:flr-invariant.

::: figure fig:flr-definitions {fig=n16-flr-definitions width=0.95}
The four statements of @thm:flr-folner, with the tool for each step.
:::

::: lemma lem:flr-separation (If no probability is almost invariant)
Suppose that Reiter's condition fails for the finite set $K$ and some $\varepsilon > 0$. Then there are bounded functions $\varphi_s : \Gamma \to \mathbb{R}$, one for each $s \in K$, and a $\delta > 0$ with
$$ \sum_{s \in K} \big( \varphi_s(sg) - \varphi_s(g) \big) \ge \delta \qquad \text{for all } g \in \Gamma . $$ {#eq:flr-separation}
:::

::: proof
Let $E$ be the normed space of the families $u = (u_s)_{s \in K}$ in $\ell^1(\Gamma)$ with the norm $\sum_s \lVert u_s \rVert_1$. Let $C \subseteq E$ be the set of the families $(s \cdot p - p)_{s \in K}$ for all probabilities $p$ on $\Gamma$. It is convex. By hypothesis each element of $C$ has a norm larger than $\varepsilon$, so $0$ is not in $\overline{C}$.

By strict separation (@thm:hahn-separation-strict) of $\overline{C}$ and $\{0\}$ there are a continuous linear functional on $E$ and a $\delta > 0$ such that the functional is at least $\delta$ on $C$. It is a sum of functionals of the parts $u_s$. By @thm:bop-dual-ell1 these are given by bounded functions $\varphi_s$, so its value at $u$ is $\sum_s \sum_h \varphi_s(h) u_s(h)$. Now let $p$ be the point mass at $g$. Then $s \cdot p$ is the point mass at $sg$, and the value is the left side of @eq:flr-separation.
:::

::: proof
*Proof of @thm:flr-folner. From 1 to 3.* Let $L$ be a Banach limit (@thm:hahn-banach-limit-exists). Let $m(\varphi)$ be the value of $L$ at the sequence of the averages of $\varphi$ over $F_1, F_2, \dots$ Then $m$ is linear, $m(1) = 1$, and $m(\varphi) \ge 0$ for $\varphi \ge 0$. The sum of $\varphi(sg)$ over $g \in F_n$ is the sum of $\varphi$ over $sF_n$. So the averages of $L_s\varphi$ and $\varphi$ over $F_n$ differ by at most $\sup \lvert \varphi \rvert \cdot \lvert sF_n \triangle F_n \rvert / \lvert F_n \rvert \to 0$. A Banach limit is $0$ on a sequence with the limit $0$, so $m(L_s\varphi) = m(\varphi)$.

*From 3 to 4.* Let $m$ be an invariant mean, and suppose that Reiter's condition fails. Apply $m$ to @eq:flr-separation. The left side gives $\sum_s \big( m(L_s\varphi_s) - m(\varphi_s) \big) = 0$, and the right side gives $\delta > 0$. This is a contradiction.

*From 4 to 2.* Let $K$ be nonempty, and let $p$ be a probability with $\sum_{s \in K} \lVert s \cdot p - p \rVert_1 < \varepsilon$. For $t > 0$ let $F_t = \{ g : p(g) > t \}$. This set is finite. The number $p(g)$ is the length of the set of the $t > 0$ with $g \in F_t$. All terms are nonnegative, so we can exchange sum and integral, and $\int_0^\infty \lvert F_t \rvert \, dt = \sum_g p(g) = 1$. In the same way $\lvert p(s^{-1}g) - p(g) \rvert$ is the length of the set of the $t$ for which $g$ is in exactly one of $sF_t$ and $F_t$. So
$$ \int_0^\infty \sum_{s \in K} \lvert sF_t \triangle F_t \rvert \, dt = \sum_{s \in K} \lVert s \cdot p - p \rVert_1 < \varepsilon = \int_0^\infty \varepsilon \lvert F_t \rvert \, dt . $$ {#eq:flr-layers}
Hence $\sum_s \lvert sF_t \triangle F_t \rvert < \varepsilon \lvert F_t \rvert$ for some $t$, and then $F_t$ is not empty.

*From 2 to 1.* Write $\Gamma$ as a union of finite sets $K_1 \subseteq K_2 \subseteq \cdots$. Let $F_n$ be the set of 2 for $K_n$ and $\varepsilon = \frac1n$. Each $g$ is in $K_n$ for all large $n$, so @eq:flr-folner holds.
:::

If $(F_n)$ is a Følner sequence, then the sets $F_n^{-1}$ have small borders for steps on the right.

::: check chk:flr-means
1. Let $m$ be an invariant mean on $\mathbb{Z}$. What are $m(\{0, 5\})$ and $m(A)$ for the set $A$ of the multiples of $3$?
2. Find two invariant means on $\mathbb{Z}$ with different values at the set $\{0, 1, 2, \dots\}$. (Hint: use two Følner sequences.)
:::
