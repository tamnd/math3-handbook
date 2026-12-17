---
title: Denjoy's theorem
---

Denjoy's example is a $C^1$ diffeomorphism, and the wandering intervals shrink along the orbit at a rate that the derivative can follow. If the derivative varies too little, the intervals cannot shrink fast enough. This section proves Denjoy's theorem: a $C^2$ diffeomorphism of the circle with an irrational rotation number is conjugate to the rotation.

## Closest returns

The proof compares the map at the times when an orbit comes back closest to its start. For a real number $t$ let $\| t \|$ be its distance to the nearest integer, so that $\| n\rho \|$ is the distance on the circle from $0$ to $R_\rho^n(0)$.

Let $\rho$ be irrational. A number $q \ge 1$ is a *closest return time* of $\rho$ if $\| q\rho \| < \| j\rho \|$ for $1 \le j < q$. The number $1$ is one, and there are infinitely many, since $\| j\rho \|$ is never $0$ but takes values as small as we like, by @thm:orb-irrational-rotation. @sec:rotn-link-t1 finds them all from the continued fraction of $\rho$; for the golden ratio they are the Fibonacci numbers $1, 2, 3, 5, 8, \ldots$

::: lemma lem:rotn-disjoint-arcs (Arcs up to a closest return)
Let $f$ be a circle homeomorphism with an irrational rotation number $\rho$, let $q$ be a closest return time of $\rho$, and let $x \in \mathbb{S}$. Let $J_0$ be the shorter of the two open arcs with the end points $-q\rho$ and $0$, of length $\| q\rho \|$. Let $J$ be the open arc with the end points $f^{-q}(x)$ and $x$ that runs in the same sense as $J_0$. So $J$ runs from $f^{-q}(x)$ to $x$ in the positive sense if $J_0$ runs from $-q\rho$ to $0$ in the positive sense, and from $x$ to $f^{-q}(x)$ otherwise. Then the arcs $J, f(J), \ldots, f^{q-1}(J)$ are pairwise disjoint.
:::

::: proof
First let $f = R_\rho$ and $x = 0$. Then $J = J_0$ is an arc of length $\| q\rho \|$ with the end points $0$ and $-q\rho$, and $R_\rho^i(J)$ is the same arc moved by $i\rho$. Two arcs of the same length $\| q\rho \|$ that overlap have the corresponding end points less than $\| q\rho \|$ apart. For $0 \le i < k < q$ the end points of $R_\rho^i(J)$ and $R_\rho^k(J)$ differ by $(k - i)\rho$ modulo $1$, and $\| (k - i)\rho \| > \| q\rho \|$ since $0 < k - i < q$. So the arcs are disjoint.

For a general $f$, the arcs $f^i(J)$ have their end points in the orbit of $x$, at the places $i - q$ and $i$. By @prop:rotn-order the points $f^n(x)$, $-q \le n < q$, lie on the circle in the same cyclic order as the points $n\rho$. Whether two arcs with end points in an orbit overlap depends only on the cyclic order of the four end points and on the senses of the arcs. So the arcs $f^i(J)$ are disjoint because the arcs $R_\rho^i(J_0)$ are.
:::

## The theorem

We measure how much the derivative varies by the total variation of $\log f'$ around the circle, as in @def:bv-variation of N3:
$$ V = \sup \sum_{i = 1}^{k} | \log f'(t_i) - \log f'(t_{i-1}) | , $$
over all points $t_0 < t_1 < \cdots < t_k = t_0 + 1$. If $f$ is $C^2$, then $\log f'$ is $C^1$ and $V = \int_0^1 |f''/f'| \, dt$ is finite, by @prop:bv-lipschitz.

::: theorem thm:rotn-denjoy (Denjoy's theorem)
Let $f$ be a $C^1$ circle diffeomorphism with an irrational rotation number $\rho$, and suppose that $\log f'$ has bounded variation $V < \infty$. In particular, $f$ may be any $C^2$ circle diffeomorphism. Then $f$ has no wandering interval, and $f$ is conjugate to the rotation $R_\rho$.
:::

::: proof
The proof rests on a bound for the distortion of $f^q$. Let $x$ and $y$ be points such that the arcs between $f^i(x)$ and $f^i(y)$, for $0 \le i < q$, are pairwise disjoint. By the chain rule,
$$ | \log (f^q)'(x) - \log (f^q)'(y) | \le \sum_{i=0}^{q-1} | \log f'(f^i(x)) - \log f'(f^i(y)) | \le V , $$ {#eq:rotn-distortion}
since the $q$ terms are differences of $\log f'$ over disjoint arcs, and their sum is at most the total variation.

Let $q$ be a closest return time and $x \in \mathbb{S}$, and put $y = f^{-q}(x)$. By @lem:rotn-disjoint-arcs the arcs $f^i(J)$ between $f^i(y)$ and $f^i(x)$ are disjoint for $0 \le i < q$. So @eq:rotn-distortion holds, and since $(f^{-q})'(x) = 1/(f^q)'(y)$,
$$ (f^q)'(x) \, (f^{-q})'(x) = \frac{(f^q)'(x)}{(f^q)'(y)} \ge e^{-V} . $$ {#eq:rotn-denjoy-product}

Now suppose that $I$ is a wandering interval, and write $|I|$ for the length of an arc. The arcs $f^n(I)$, $n \in \mathbb{Z}$, are disjoint, so $\sum_n |f^n(I)| \le 1$, and $|f^n(I)| \to 0$ as $|n| \to \infty$. For each $q$, the arcs $I, f(I), \ldots, f^{q-1}(I)$ are disjoint, so @eq:rotn-distortion holds for any two points of $I$, and in the same way for $f^{-q}$ and the arcs $f^{-1}(I), \ldots, f^{-q}(I)$. By the mean value theorem there are $\xi$ and $\eta$ in $I$ with $|f^q(I)| = (f^q)'(\xi) |I|$ and $|f^{-q}(I)| = (f^{-q})'(\eta) |I|$. Fix $x \in I$. Then, with the distortion bound twice and @eq:rotn-denjoy-product,
$$ |f^q(I)| \, |f^{-q}(I)| \ge e^{-2V} (f^q)'(x) (f^{-q})'(x) |I|^2 \ge e^{-3V} |I|^2 $$
for every closest return time $q$. There are infinitely many of them, and the left side tends to $0$ along them. This is a contradiction, so $f$ has no wandering interval.

By the discussion after @def:rotn-wandering-interval, the set $\Omega$ of @thm:rotn-poincare is then the whole circle, every orbit is dense, and $f$ is conjugate to $R_\rho$ by part 2 of that theorem.
:::

The conjugacy $h$ of Denjoy's theorem is a homeomorphism, but it need not be smooth. Arnold showed that $h$ is analytic when $f$ is an analytic map close to a rotation and $\rho$ satisfies a Diophantine condition, which keeps it away from the fractions with small denominators. Herman proved a global version: for almost every $\rho$, a smooth $f$ is smoothly conjugate to $R_\rho$ [@arnold1961; @herman1979]. For other irrational $\rho$, the conjugacy can fail to be smooth, and even fail to be absolutely continuous.

The conclusion of Denjoy's theorem extends to maps such as the Arnold maps $f_{\omega, 1}$, which are not diffeomorphisms at one point. Yoccoz proved that these have no wandering intervals either, by a finer study of the distortion near the critical point [@demelo1993]. So for $0 \le K \le 1$, every member of the Arnold family with an irrational rotation number is conjugate to a rotation, and every orbit is dense.

::: check chk:rotn-denjoy
1. Compute the variation $V$ of $\log F'$ for the Arnold map $F_{\omega, K}$ with $K = \frac12$.
2. Why does Denjoy's theorem not apply to Denjoy's example of @prop:rotn-denjoy-example?
3. Is the Arnold map $f_{\omega, 1}$ a $C^2$ diffeomorphism?
:::
