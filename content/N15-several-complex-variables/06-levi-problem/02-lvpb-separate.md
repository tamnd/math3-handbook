---
title: One function that separates
---

We want to show that a pseudoconvex domain is holomorphically convex. So for a point $a$ outside the hull of $K$ we need a function in $\mathcal{O}(\Omega)$ that is large at $a$ and small on $K$. What we have is a real function: by @cor:plsh-hull there is a smooth plurisubharmonic $p$ with $p(a) > 0$ and $p < 0$ on $K$. We put $p$ into the weight.

@fig:lvpb-separate shows the idea on a line through $a$. The function $\chi$ is 1 near $a$, and its error lies where $p$ is large. If the weight is a large multiple of $p$, then the error is small in the weighted norm. So is the correction $u$. On $K$ the weight is not large, and there $u$ is small in the usual sense. The pole at $a$ forces $u(a) = 0$.

::: figure fig:lvpb-separate {fig=n15-lvpb-separate width=0.95 panels=2}
The real axis for $\Omega = \mathbb{C}$, $K = \overline\Delta$, $a = 2$ and $p = \lvert z \rvert^2 - 1.2$. Left: $p$ with the levels $c = p(a)/2$ and $c/2$, and below it the cut-off function $\chi$. Its derivative is not 0 only in the shaded parts, where $p > c$. Right: the weight $t \max(p - c/2, 0) + 2 \log \lvert z - a \rvert$ for $t = 1$ and $t = 3$. On $K$ the two weights are the same.
:::

::: lemma lem:lvpb-separate (Separation) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, let $K \subset \Omega$ be compact, let $a \in \Omega \setminus \hat K_\Omega^{\mathrm{psh}}$ and $\varepsilon > 0$. Then there is $F \in \mathcal{O}(\Omega)$ with
$$ F(a) = 1 \qquad \text{and} \qquad \lvert F(z) \rvert \le \varepsilon \quad \text{for } z \in K . $$ {#eq:lvpb-separate}
:::

::: proof
For $K = \emptyset$ take $F = 1$. Now let $K \ne \emptyset$. We choose $p$, $c$ and $\chi$ from $K$ and $a$, then a weight with a parameter $t$, and at the end we let $t$ be large.

**Step 1: the cut-off function.** Let $p$ be the function of @cor:plsh-hull: it is smooth and plurisubharmonic on $\Omega$, with $p < 0$ on $K$ and $p(a) > 0$. Let $c = p(a)/2$. The set $\{ p > c \}$ is open and contains $a$. So there is $\chi \in C^\infty_c(\Omega)$ with support in $\{ p > c \}$ and $\chi = 1$ on a neighborhood of $a$. Let $f = \bar\partial \chi$. This form is smooth and $\bar\partial f = 0$. Its support $S$ is compact, lies in $\{ p > c \}$ and does not contain $a$.

**Step 2: the weight.** For $t > 0$ let
$$ \varphi_t(z) = t \max\bigl( p(z) - \tfrac c2, 0 \bigr) + 2n \log \lvert z - a \rvert . $$ {#eq:lvpb-weight}
The function $\log \lvert z - a \rvert$ is plurisubharmonic by @ex:plsh-standard. The maximum of two plurisubharmonic functions and sums with positive factors are plurisubharmonic by part 1 of @prop:plsh-calculus. So $\varphi_t \in \operatorname{PSH}(\Omega)$. On $S$ we have $\varphi_t \ge tc/2 + 2n \log \lvert z - a \rvert$, and hence
$$ \int_\Omega \lvert f \rvert^2 e^{-\varphi_t} \, d\lambda \le A \, e^{-tc/2} , \qquad A = \int_S \lvert \bar\partial\chi \rvert^2 \lvert z - a \rvert^{-2n} \, d\lambda < \infty . $$ {#eq:lvpb-right}
The number $A$ is finite, because $\lvert z - a \rvert$ has a positive minimum on $S$. It does not depend on $t$.

**Step 3: the correction.** By part 3 of @thm:dbar-smooth there is $u \in C^\infty(\Omega)$ with $\bar\partial u = \bar\partial \chi$ and
$$ \int_\Omega \frac{\lvert u \rvert^2 e^{-\varphi_t}}{(1 + \lvert z \rvert^2)^2} \, d\lambda \le \frac A2 \, e^{-tc/2} . $$ {#eq:lvpb-left}
Let $F = \chi - u$. Then $\bar\partial F = 0$, so $F$ is holomorphic by part 4 of @prop:hsev-dbar. On a bounded neighborhood of $a$ the functions $p$ and $(1 + \lvert z \rvert^2)^2$ are bounded above. So by @eq:lvpb-left the integral of $\lvert u \rvert^2 \lvert z - a \rvert^{-2n}$ over this neighborhood is finite. By @lem:dbar-vanish $u(a) = 0$, and $F(a) = \chi(a) = 1$.

**Step 4: the bound on $K$.** The set $V = \{ p < c/2 \}$ is an open neighborhood of $K$. Let $\delta > 0$ be so small that for each $z \in K$ the closed polydisc with center $z$ and radii $\delta$ lies in $V$. The union $K'$ of these polydiscs is compact. On $V$ the first term of $\varphi_t$ is 0 and $\chi = 0$. So there $F = -u$, and the factor of $\lvert u \rvert^2$ in @eq:lvpb-left is
$$ \lvert z - a \rvert^{-2n} (1 + \lvert z \rvert^2)^{-2} . $$
It has a minimum $m > 0$ on $K'$, and $m$ does not depend on $t$. The bound @eq:hsev-l2-bound for $F$ on the polydisc around $z \in K$ gives
$$ \lvert F(z) \rvert^2 \le \frac{1}{(\pi \delta^2)^n} \int_{K'} \lvert u \rvert^2 \, d\lambda \le \frac{A}{2 m (\pi \delta^2)^n} \, e^{-tc/2} . $$ {#eq:lvpb-small}
Only $t$ is still free. For large $t$ the right side is at most $\varepsilon^2$.
:::

Look at the order of the choices. The numbers $A$, $m$ and $\delta$ come from $K$, $a$, $p$ and $\chi$. Only then do we choose $t$. The function $u$ is different for each $t$, but the constants are the same. The function $F$ is equal to $-u$ on $K$ and not on all of $\Omega$: on the support of $\chi$ it is $\chi - u$.

::: corollary cor:lvpb-hulls (The two hulls are equal) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex. Then $\hat K_\Omega = \hat K_\Omega^{\mathrm{psh}}$ for each compact $K \subset \Omega$.
:::

::: proof
By @eq:plsh-two-hulls the hull with plurisubharmonic functions is the smaller one. Let $a \in \Omega$ be outside of it. The function $F$ of the lemma for $\varepsilon = \frac12$ satisfies $\lvert F(a) \rvert = 1 > \frac12 \ge \lvert F \rvert$ on $K$. So $a \notin \hat K_\Omega$.
:::

There are many more plurisubharmonic functions than functions $\log \lvert f \rvert$. The corollary says that on a pseudoconvex domain the additional functions do not make the hull smaller.

## The lemma by hand

::: example ex:lvpb-plane (The plane, the unit disc and the point 2)
Let $\Omega = \mathbb{C}$, $K = \overline\Delta$ and $a = 2$. The functions $F_m(z) = (z/2)^m$ with $m \in \mathbb{N}$ satisfy $F_m(2) = 1$ and $\lvert F_m \rvert \le 2^{-m}$ on $K$. For $\varepsilon = 0.01$ we need $m = 7$, since $2^{-7} \approx 0.0078$ and $2^{-6} \approx 0.0156$.

Let us find these functions in the proof. We may use $\log \lvert z \rvert$ in the place of $p$, because its maximum with 0 is plurisubharmonic. So let the weight be
$$ \varphi_s(z) = 2s \max(\log \lvert z \rvert, 0) + 2 \log \lvert z - 2 \rvert , \qquad s > 0 . $$
Let $\chi$ be 1 for $\lvert z - 2 \rvert \le \frac14$ and 0 for $\lvert z - 2 \rvert \ge \frac12$. On the support of $\bar\partial\chi$ we have $\lvert z \rvert \ge \frac32$, so the right side of the estimate is at most $A \, (\frac23)^{2s}$. On the disc $\lvert z \rvert \le 1 + \delta$ the first term of the weight is at most $2s \log(1 + \delta)$. So step 4 gives $\lvert F \rvert \le C_\delta \bigl( \frac23 (1 + \delta) \bigr)^s$ on $K$ for each small $\delta > 0$, with a constant $C_\delta$ that we do not control.

The correction that belongs to $F_m$ is $u = \chi - (z/2)^m$, and $u(2) = 0$. For large $\lvert z \rvert$ the function under the integral on the left side of @eq:lvpb-left is about $4^{-m} \lvert z \rvert^{2m - 2s - 6}$. Its integral over $\{ \lvert z \rvert > 3 \}$ is finite exactly for $2m - 2s - 6 < -2$, so for $m < s + 2$. The weight allows polynomials up to this degree and no other entire functions. For natural $s$ we can take $m = s + 1$, and then $\lvert F \rvert \le 2^{-s-1}$ on $K$. This is better than $(\frac23)^s$, because the hand solution uses the position of $a$ and not only the position of the support.
:::

So a large weight is a permission to grow. With $t$ the function $F$ may grow faster where $p$ is large, and this freedom makes it small on $K$.

::: check chk:lvpb-separate
1. Where in the proof would we fail without the pole of the weight at $a$? Which statement about $F$ would be lost?
2. In step 2, why does the pole do no harm on the right side of the estimate?
3. Let $K = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$, $\Omega = \mathbb{C}$ and $a = 0$. Why does the lemma not apply? Find a pseudoconvex $\Omega' \subset \mathbb{C}$ that contains $K$ and a point near 0 to which it applies.
:::
