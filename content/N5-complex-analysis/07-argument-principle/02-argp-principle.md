---
title: The argument principle
---

The residues of $f'/f$ are the orders of the zeros and minus the orders of the poles. The residue theorem adds them up. The result counts the zeros minus the poles inside a closed curve, and @eq:argp-substitution turns the count into the winding of the image curve about $0$.

## The theorem

::: theorem thm:argp-argument-principle (Argument principle) {lean="none: rests on thm:res-residue-theorem"}
Let $U$ be open, and let $f$ be meromorphic on $U$ and not identically $0$ on any component of $U$. Let $\Gamma$ be a cycle in $U$ that passes through no zero and no pole of $f$, with $n(\Gamma, w) = 0$ for each $w \notin U$. Then only finitely many zeros and poles $c$ of $f$ have $n(\Gamma, c) \ne 0$, and
$$ \frac{1}{2\pi i} \oint_\Gamma \frac{f'(z)}{f(z)} \, dz = \sum_{a} n(\Gamma, a) \, m_a - \sum_{b} n(\Gamma, b) \, m_b , $$ {#eq:argp-principle}
where $a$ runs over the zeros of $f$, $b$ over its poles, and $m_a$ and $m_b$ are their orders.
:::

::: proof
Let $K$ be the union of the trace $\Gamma^*$ and the set of points $w \notin \Gamma^*$ with $n(\Gamma, w) \ne 0$. The index is locally constant off $\Gamma^*$ (@thm:cint-index-integer), so the complement of $K$ is open and $K$ is closed. It is bounded, since the index is $0$ on the unbounded component. So $K$ is compact, and $K \subseteq U$ by the hypothesis on $\Gamma$.

Let $Z$ be the set of zeros and poles of $f$. It has no limit point in $U$, so its part in $K$ is finite: an infinite part would have a limit point in $K$ by @thm:cpt-heine-borel. The set $Z \setminus K$ is closed in $U$, so $U' = U \setminus (Z \setminus K)$ is open. The cycle $\Gamma$ lies in $U'$, and $n(\Gamma, w) = 0$ for each $w \notin U'$, since such a $w$ lies outside $U$ or outside $K$.

On $U'$ the function $f'/f$ is holomorphic except at the finite set $S = Z \cap K$. By the residue theorem (@thm:res-residue-theorem),
$$ \frac{1}{2\pi i} \oint_\Gamma \frac{f'}{f} \, dz = \sum_{c \in S} n(\Gamma, c) \operatorname{Res}(f'/f, c) . $$
By @prop:argp-log-derivative-residues the residue is $m_c$ at a zero and $-m_c$ at a pole. The points of $Z$ outside $K$ have index $0$, so adding them changes nothing, and the sum is @eq:argp-principle.
:::

We call @thm:argp-argument-principle the **argument principle**. In most uses $\Gamma$ is a closed curve $\gamma$ that runs once counterclockwise around a bounded region $D$ with $\bar D \subseteq U$. The index is $1$ on $D$ and $0$ off $\bar D$, so
$$ \frac{1}{2\pi i} \oint_\gamma \frac{f'(z)}{f(z)} \, dz = Z_f - P_f , $$ {#eq:argp-inside}
where $Z_f$ and $P_f$ are the numbers of zeros and of poles of $f$ in $D$, each counted with its order. For a holomorphic $f$ the integral counts only the zeros.

## The change of the argument

By @eq:argp-substitution, the integral of $f'/f$ along $\gamma$ equals the integral of $dw/w$ along the image curve $f \circ \gamma$. That is $2\pi i$ times the index of $f \circ \gamma$ about $0$ (@def:cint-index). So
$$ Z_f - P_f = n(f \circ \gamma, 0) = \frac{1}{2\pi} \Delta_\gamma \arg f . $$ {#eq:argp-winding}
The number of zeros minus the number of poles inside $\gamma$ is the number of times $f(\gamma(t))$ turns around $0$ as $t$ runs over the parameter interval. This explains the name. @fig:argp-count shows a cubic with two zeros inside the unit circle and one outside, and the image of the circle.

::: figure fig:argp-count {fig=n5-argp-count width=1}
(a) The zeros $1/2$, $-2i/5$ and $9/5$ of $f(z) = (z - 1/2)(z + 2i/5)(z - 9/5)$; two of them lie inside the unit circle. (b) The image of the unit circle under $f$, run counterclockwise. It crosses the positive real ray twice, each time from below to above, so it winds twice about $0$.
:::

The index can be read from the picture as in Chapter 3. Take a ray from $0$ that the image curve crosses at finitely many points, never along a tangent. Count the crossings in the counterclockwise sense as $+1$ and the others as $-1$. The sum is the index. In @fig:argp-count both crossings of the positive real ray are counterclockwise, and the count is $2$.

The same argument applies to $f - w$ for a value $w$ that $f$ does not take on $\gamma^*$. If $f$ is holomorphic on $U$, then
$$ \frac{1}{2\pi i} \oint_\gamma \frac{f'(z)}{f(z) - w} \, dz = n(f \circ \gamma, w) $$ {#eq:argp-w-points}
is the number of solutions of $f(z) = w$ in $D$, counted with their orders. The count is constant as $w$ moves in one component of the complement of the image curve, by @thm:cint-index-integer.

::: example ex:argp-opening-cubic (A cubic on a large circle)
Let $p(z) = z^3 - z + 1/2$ and $\gamma = C(0, 3/2)$, as in the chapter opening. On the circle, $|z^3| = 27/8$ and $|-z + 1/2| \le 2$. So $p(z) = z^3 (1 + u(z))$ with $|u(z)| \le 16/27 < 1$. The argument of $z^3$ grows by $6\pi$, and the argument of $1 + u(z)$ returns to its first value, since $1 + u(z)$ stays in the disc $D(1, 1)$, where a continuous argument lies in $(-\pi/2, \pi/2)$. So $\Delta_\gamma \arg p = 6\pi$, and $p$ has three zeros in $D(0, 3/2)$.
:::

The argument of this example is the proof of Rouché's theorem in the next section.

::: pitfall
The argument principle counts zeros with their orders. The function $z^2$ has one zero at $0$, but $\frac{1}{2\pi i} \oint_{C(0, 1)} \frac{2z}{z^2} \, dz = 2$. It also needs $f$ to have no zero and no pole on the curve: for $f(z) = z - 1$ on $C(0, 1)$ the integral does not exist.
:::

::: check chk:argp-principle
1. Compute $\frac{1}{2\pi i} \oint_{C(0, 4)} \frac{f'}{f} \, dz$ for $f(z) = \tan z$.
2. Let $p$ be a polynomial of degree $n$. Show that $\frac{1}{2\pi i} \oint_{C(0, R)} \frac{p'}{p} \, dz = n$ for all large $R$.
3. How many times does the image of $C(0, 1)$ under $f(z) = z^5 + 1/10$ wind about $0$?
:::
