---
title: Compact extensions
---

In the compact case the orbit of $f$ stays near finitely many functions. Relative to a factor we ask for this on each fiber, with the same finite list for all fibers. As before, $\mu_x$ are the conditional measures of the invariant σ-algebra $\mathcal{Y}$. We write $\lVert f \rVert_x$ for the norm of $f$ in $L^2(\mu_x)$. By @eq:edc-fiber-norm, for almost every $x$
$$ \lVert U^n f \rVert_x = \lVert f \rVert_{T^n x} \qquad \text{for all } n \in \mathbb{Z} . $$ {#eq:fmr-move-fiber}

::: definition def:fmr-compact-extension (Compact extension)
1. A bounded measurable function $f$ is a **conditionally almost periodic function** over $\mathcal{Y}$ if for each $\varepsilon > 0$ there are bounded functions $g_1, \dots, g_r$ such that for almost every $x$
$$ \min_{1 \le i \le r} \lVert U^n f - g_i \rVert_x < \varepsilon \qquad \text{for all } n \in \mathbb{Z} . $$ {#eq:fmr-cap}
2. An invariant σ-algebra $\mathcal{Z}$ with $\mathcal{Y} \subseteq \mathcal{Z}$ is a **compact extension** of $\mathcal{Y}$ if the conditionally almost periodic functions in $L^2(X, \mathcal{Z}, \mu)$ are dense in this space.
:::

The list $g_1, \dots, g_r$ is a net for $f$ with the error $\varepsilon$. It does not depend on $x$ or $n$, but the index of the nearest $g_i$ does. For the trivial $\mathcal{Y}$ the condition says that the orbit of $f$ is totally bounded. A change of $f$ on a null set changes nothing, by part 1 of @lem:edc-constant.

::: example ex:fmr-skew-net (A net for the skew product)
Let $F(x, y) = (x + \alpha, y + x)$, let $\mathcal{Y}$ be the σ-algebra of the first coordinate, and $f(x, y) = e^{2\pi i y}$. The measure $\mu_x$ is the uniform measure on the circle over $x$. By @eq:fmr-skew-powers $U^n f = z \, e^{2\pi i y}$ with $z = e^{2\pi i (nx + n(n-1)\alpha/2)}$, and $z$ is constant on this circle. Take the $r$ functions $g_i = e^{2\pi i \cdot i/r} \, e^{2\pi i y}$. Then $\lVert U^n f - g_i \rVert_x = \lvert z - e^{2\pi i \cdot i/r} \rvert$. Some $i$ makes this at most $2 \sin \frac{\pi}{2r}$. For $r = 7$ this is $0.445\ldots$, so seven functions are a net with the error $\frac12$. In $L^2(\mu)$ the orbit of $f$ has no finite net, since the functions $U^n f$ are orthogonal to each other.
:::

::: lemma lem:fmr-ap-algebra (An algebra)
The conditionally almost periodic functions over $\mathcal{Y}$ form a vector space that contains all bounded $\mathcal{Y}$-measurable functions. With $f$ and $f'$ it contains $f f'$, $\overline{f}$, $U f$ and $U^{-1} f$.
:::

::: proof
*Functions of the factor.* Let $h$ be $\mathcal{Y}$-measurable with $\lvert h \rvert \le c$. For almost every $x$ and all $n \in \mathbb{Z}$ the function $U^n h$ is constant almost everywhere for $\mu_x$ (@lem:edc-constant), and the constant is in the disk of radius $c$. Finitely many numbers of this disk, as constant functions, are a net for $h$.

*Sums, conjugates and shifts.* The sums of the functions of two nets are a net for $f + f'$, and the errors add up. A multiple of a net is a net for the multiple of $f$. The conjugates of a net are a net for $\overline{f}$. A net for $f$ is also a net for $Uf$ and $U^{-1}f$, since @eq:fmr-cap holds for all $n \in \mathbb{Z}$.

*Products.* Let $\lvert f \rvert \le c$ and $\lvert f' \rvert \le c'$. Let $g_1, \dots, g_r$ be a net for $f$. Replace each value of $g_i$ by the nearest point of the disk of radius $c$. This makes no distance to a point of the disk larger, so the new functions are still a net with the same error. Hence we may suppose $\lvert g_i \rvert \le c$. Let $g'_1, \dots, g'_s$ be a net for $f'$. Then
$$ \lVert U^n f \, U^n f' - g_i g'_j \rVert_x \le c' \, \lVert U^n f - g_i \rVert_x + c \, \lVert U^n f' - g'_j \rVert_x . $$
So the products $g_i g'_j$ are a net for $f f'$, with an error that is as small as we like.
:::

An indicator function in $L^2(X, \mathcal{Z}, \mu)$ is only near to conditionally almost periodic functions. If we take away some fibers, it is one of them.

::: lemma lem:fmr-smaller-set (A smaller set)
Let $\mathcal{Z}$ be a compact extension of $\mathcal{Y}$, and let $A \in \mathcal{Z}$ with $\mu(A) > 0$. There is a set $D \in \mathcal{Y}$ such that $A' = A \setminus D$ has the measure $\mu(A') \ge \frac12 \mu(A)$, and $1_{A'}$ is conditionally almost periodic over $\mathcal{Y}$.
:::

::: proof
*The set.* For each $l \ge 1$ choose a conditionally almost periodic $f_l$ with $\lVert 1_A - f_l \rVert^2 \le \frac{\mu(A)}{l^2 2^{l+1}}$. Let $q_l = \mathbb{E}[\lvert 1_A - f_l \rvert^2 \mid \mathcal{Y}]$ and $D_l = \{ q_l \ge \frac{1}{l^2} \}$. By Markov's inequality $\mu(D_l) \le l^2 \int q_l \, d\mu \le 2^{-l-1} \mu(A)$. The union $D$ of the sets $D_l$ is in $\mathcal{Y}$, and $\mu(D) \le \frac12 \mu(A)$.

*The net.* Let $\varepsilon > 0$, and take $l$ with $\frac2l \le \varepsilon$. Let $g_1, \dots, g_r$ be a net for $f_l$ with the error $\frac1l$. We show that $0, g_1, \dots, g_r$ is a net for $1_{A'}$ with the error $\varepsilon$. The following holds for almost every $x$ and all $n \in \mathbb{Z}$. By @eq:fmr-move-fiber we may compute the norm of $U^n(\,\cdot\,)$ for $\mu_x$ on the fiber of $T^n x$. The function $1_D$ is constant there.

- If $T^n x \in D$, then $1_{A'} = 0$ almost everywhere for $\mu_{T^n x}$. So $\lVert U^n 1_{A'} - 0 \rVert_x = 0$.
- If $T^n x \notin D$, then $1_{A'} = 1_A$ almost everywhere for $\mu_{T^n x}$. So $\lVert U^n 1_{A'} - U^n f_l \rVert_x^2 = \lVert 1_A - f_l \rVert_{T^n x}^2 = q_l(T^n x) < \frac{1}{l^2}$. For some $i$ we have $\lVert U^n f_l - g_i \rVert_x < \frac1l$, and then $\lVert U^n 1_{A'} - g_i \rVert_x < \frac2l \le \varepsilon$.
:::

Now fix a point $x$. The sets $T^{-jn}A$ with $j = 0, 1, 2, \dots$ are near to finitely many functions on the fiber of $x$. So we color the number $j$ by the nearest function. Two numbers of one color give sets that are almost equal on the fiber, and van der Waerden's theorem finds a progression of one color (@fig:fmr-compact-extension).

::: figure fig:fmr-compact-extension {fig=n16-fmr-compact-extension width=0.95}
The net of @ex:fmr-skew-net on one fiber, for $\alpha = \sqrt2 - 1$, $x = 0$ and $n = 1$. The angle of $U^j f$ is $j(j-1)\alpha/2$ modulo $1$. The color of $j$ is the nearest of $7$ equally spaced angles. The ringed points are the first progression of three terms with one color.
:::

::: theorem thm:fmr-compact-extension (Compact extensions)
Let $(X, \mathcal{B}, \mu, T)$ be standard, invertible and ergodic. Let $\mathcal{Z}$ be a compact extension of $\mathcal{Y}$. If $\mathcal{Y}$ is SZ, then $\mathcal{Z}$ is SZ.
:::

::: proof
Let $A \in \mathcal{Z}$ with $\mu(A) > 0$, and let $k \ge 2$. For $k = 1$ there is nothing to prove. The means in @eq:fmr-positive do not grow if we take a smaller set. So by @lem:fmr-smaller-set we may suppose that $1_A$ is conditionally almost periodic.

*The choices.* Let $\delta = \mu(A)$, and choose $\varepsilon > 0$ with $16(k-1)\varepsilon^2 \le \delta$. Let $g_1, \dots, g_r$ be a net for $1_A$ with the error $\varepsilon$. Let $K = W(r, k)$ be the number of van der Waerden (@cor:prc-vdw-finite): for each coloring of $\{0, 1, \dots, K - 1\}$ with $r$ colors there are $a \ge 0$ and $d \ge 1$ such that $a, a + d, \dots, a + (k-1)d$ are less than $K$ and have one color. Let $B = \{ \mathbb{E}[1_A \mid \mathcal{Y}] > \frac\delta2 \}$. This is a set of $\mathcal{Y}$. Since $\delta = \int \mathbb{E}[1_A \mid \mathcal{Y}] \, d\mu \le \mu(B) + \frac\delta2$, we have $\mu(B) > 0$.

*One fiber.* Let $n \ge 1$ and $V_n = B \cap T^{-n}B \cap \dots \cap T^{-(K-1)n}B$. For almost every $x \in V_n$ and all $j < K$ we have $\mu_x(T^{-jn}A) = \mu_{T^{jn}x}(A) > \frac\delta2$. Give $j$ the color $i$ if $i$ is the least index with $\lVert U^{jn} 1_A - g_i \rVert_x < \varepsilon$. Let $a, a + d, \dots, a + (k-1)d$ be a progression of one color. Then for $s < k$
$$ \mu_x\big( T^{-an}A \mathbin{\triangle} T^{-(a+sd)n}A \big) = \lVert U^{an} 1_A - U^{(a+sd)n} 1_A \rVert_x^2 < 4\varepsilon^2 . $$
We take away from $T^{-an}A$ the points that are missing from at least one of the other $k - 1$ sets. This gives
$$ \mu_x\Big( \bigcap_{s<k} T^{-(a+sd)n}A \Big) \ge \frac\delta2 - 4(k-1)\varepsilon^2 \ge \frac\delta4 . $$ {#eq:fmr-one-fiber}

*All fibers.* The pair $(a, d)$ depends on $x$. So we take the sum over all pairs with $a \ge 0$, $d \ge 1$ and $a + (k-1)d < K$. For almost every $x \in V_n$ the sum of the left sides of @eq:fmr-one-fiber is at least $\frac\delta4$. We integrate over $V_n$. Let $p(m) = \mu(A \cap T^{-m}A \cap \dots \cap T^{-(k-1)m}A)$. Since $T^{an}$ keeps $\mu$, the integral of the term of $(a, d)$ is at most $p(dn)$. There are at most $K$ numbers $a$ for each $d$, so
$$ K \sum_{d=1}^{K-1} p(dn) \ge \frac\delta4 \, \mu(V_n) . $$ {#eq:fmr-all-fibers}

*The means.* Add this for $n = 1, \dots, N$. Each integer $m \le KN$ has the form $dn$ for at most $K$ pairs $(d, n)$ with $d < K$. So
$$ \frac{1}{KN} \sum_{m=1}^{KN} p(m) \ge \frac{\delta}{4K^3} \cdot \frac1N \sum_{n=1}^{N} \mu(V_n) . $$ {#eq:fmr-compact-bound}
Since $\mathcal{Y}$ is SZ and $\mu(B) > 0$, the lower limit of the right side is positive: use @eq:fmr-positive for $B$ and the length $K$. The means of $p$ up to other numbers than $KN$ differ from these by a factor that tends to $1$. So the lower limit of the means of $p(n)$ is positive.
:::

For progressions of $k$ terms in $\mathcal{Z}$ we used progressions of $W(r, k)$ terms in $\mathcal{Y}$. This is why the definition of an SZ σ-algebra speaks of all lengths at once.

::: check chk:fmr-compact-extensions
1. Let $\mathcal{Y} = \mathcal{B}$. Which functions are conditionally almost periodic?
2. Let $\delta = 0.1$ and $k = 3$. How large may $\varepsilon$ be in the proof? In @ex:fmr-skew-net, how many functions $g_i$ give this error?
3. Why does the proof take the sum over all pairs $(a, d)$ and not the pair that belongs to $x$?
:::
