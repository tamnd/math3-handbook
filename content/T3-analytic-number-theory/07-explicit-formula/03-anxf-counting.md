---
title: Counting the zeros
---

For $T > 0$ let $N(T)$ be the number of nontrivial zeros $\rho$ of $\zeta(s)$ with $0 < \gamma_\rho \le T$, counted with their orders. We compare it with a smooth function.

| $T$ | $N(T)$ | $\frac{T}{2\pi} \log \frac{T}{2\pi e} + \frac78$ | difference |
| --- | --- | --- | --- |
| $50$ | $10$ | $9.4228$ | $0.5772$ |
| $100$ | $29$ | $29.0023$ | $-0.0023$ |
| $200$ | $79$ | $79.1932$ | $-0.1932$ |
| $500$ | $269$ | $269.5867$ | $-0.5867$ |
| $1000$ | $649$ | $648.6162$ | $0.3838$ |

The difference stays small. In @fig:anxf-count the staircase $N(T)$ goes around the smooth curve. The difference has a meaning: it is the change of the argument of $\zeta(s)$ along a path.

::: figure fig:anxf-count {fig=t3-anxf-count width=0.85}
The number $N(T)$ of zeros up to the height $T$ (staircase) and its smooth part (dashed) for $T \le 100$. Each jump is at the height of a zero.
:::

::: definition def:anxf-argument (The argument function)
Let $T > 0$, and let no zero of $\zeta(s)$ have the height $T$. Follow $\log \zeta(s)$ continuously along the segment from $2$ to $2 + iT$ and then along the segment to $\frac12 + iT$, starting with the real number $\log \zeta(2)$. Let $\arg \zeta(\frac12 + iT)$ be its imaginary part at the end. The **argument function** is
$$ S(T) = \frac1\pi \arg \zeta\big( \tfrac12 + iT \big) . $$ {#eq:anxf-argument}
If $T$ is the height of a zero, then $S(T)$ is the limit of $S(T')$ for $T' \to T$ from the right.
:::

The path is part of the definition. It has no zero: on $\sigma = 2$ we have $|\zeta(s) - 1| \le \zeta(2) - 1 < 0.65$, so also $\operatorname{Re} \zeta(s) > 0$ there. The pole at $1$ is not on it, since $T > 0$. For the **Riemann-von Mangoldt formula** we also need Riemann's function $\vartheta(T)$ of @eq:gz-hardy-z. In terms of the branch of $\log\Gamma$ in @thm:anzf-stirling it is $\vartheta(T) = \operatorname{Im} \log \Gamma(\frac14 + \frac{iT}{2}) - \frac T2 \log \pi$.

::: theorem thm:anxf-riemann-von-mangoldt (Riemann-von Mangoldt formula)
1. For every $T > 0$ we have $N(T) = 1 + \frac{\vartheta(T)}{\pi} + S(T)$.
2. For $T \ge 1$, with an absolute constant,
$$ N(T) = \frac{T}{2\pi} \log \frac{T}{2\pi e} + \frac78 + S(T) + O\Big( \frac1T \Big) . $$ {#eq:anxf-riemann-von-mangoldt}
:::

::: proof
We count the zeros of $\xi(s)$ in a rectangle with the argument principle, and the symmetry of $\xi$ cuts the work in half. Let first $T$ not be the height of a zero.

*Step 1: the rectangle.* The zeros of the entire function $\xi$ of @eq:anzf-xi are the nontrivial zeros. Let $\mathcal{R}$ be the rectangle with $-1 \le \sigma \le 2$ and $0 \le t \le T$. On the real axis $\xi$ is real. It has no zero there, because $\zeta(\sigma) < 0$ on $(0, 1)$ by @eq:anzf-negative. So by @thm:argp-argument-principle the change of $\arg \xi$ around $\mathcal{R}$ is $2\pi N(T)$, and the bottom side gives $0$.

*Step 2: half of it.* Let $L$ be the path from $2$ to $2 + iT$ to $\frac12 + iT$. The functional equation and $\xi(\bar s) = \overline{\xi(s)}$ give $\xi(1 - \bar s) = \overline{\xi(s)}$. The map $s \mapsto 1 - \bar s$ sends $L$ to the other half of the path in the reverse direction. Conjugation changes the sign of the argument, and so does the reversed direction. So both halves give the same change, and $\pi N(T)$ is the change of $\arg \xi$ along $L$.

*Step 3: the factors.* We have $\xi(s) = \frac12 s (s - 1) \cdot \pi^{-s/2} \cdot \Gamma(\frac s2) \cdot \zeta(s)$. At $s = 2$ all factors are positive. At $s = \frac12 + iT$ the numbers $s$ and $s - 1$ are symmetric with respect to the imaginary axis, so $\arg s + \arg (s - 1) = \pi$. The change of $\arg \pi^{-s/2}$ is $-\frac T2 \log \pi$. The change for $\Gamma(\frac s2)$ is $\operatorname{Im} \log\Gamma(\frac14 + \frac{iT}{2})$, and for $\zeta(s)$ it is $\pi S(T)$. The sum is $\pi + \vartheta(T) + \pi S(T)$. This is part 1.

*Step 4: Stirling's formula.* Let $T \ge 1$ and $z = \frac14 + \frac{iT}{2}$. Then $\log z = \log\frac T2 + \frac{\pi i}{2} - \frac{i}{2T} + O(T^{-2})$, and
$$ \operatorname{Im} \Big( \big( z - \tfrac12 \big) \log z - z \Big) = \frac T2 \log \frac T2 - \frac\pi8 - \frac T2 + O\Big( \frac1T \Big) . $$
The rest $R(z)$ in @eq:anzf-stirling is $O(\frac1T)$ by @eq:anzf-stirling-bound. Hence
$$ \vartheta(T) = \frac T2 \log \frac{T}{2\pi e} - \frac\pi8 + O\Big( \frac1T \Big) , $$ {#eq:anxf-theta}
and $1 - \frac18 = \frac78$.

*Step 5: the height of a zero.* The function $N(T)$ is continuous from the right, because we count $\gamma_\rho \le T$. So is $S(T)$ by definition. Both formulas follow for such a $T$ from the limit.
:::

At the height of a zero of order $m$ both $N(T)$ and $S(T)$ jump up by $m$. Between two heights $S(T)$ falls, because the smooth part grows. @fig:anxf-argument shows this saw.

::: figure fig:anxf-argument {fig=t3-anxf-argument width=0.95}
The function $S(T)$ for $0 < T \le 200$. It jumps up by $1$ at each of the 79 heights and falls between them.
:::

Up to $T = 1000$ the values of $S(T)$ lie between $-1.146$ and $1.172$. The proof of a bound uses a trick of Backlund: a change of the argument by $\pi$ needs a zero of the real part.

::: proposition prop:anxf-s-bound (Size of S(T))
For $T \ge 2$ we have $S(T) = O(\log T)$.
:::

::: proof
By the limit from the right we may assume that $T$ is not the height of a zero. On the segment from $2$ to $2 + iT$ the real part of $\zeta(s)$ is positive, so $|\arg \zeta(2 + iT)| < \frac\pi2$. Let $m$ be the number of zeros of $\operatorname{Re} \zeta(\sigma + iT)$ for $\frac12 \le \sigma \le 2$. They cut the segment into at most $m + 1$ parts. On each part the values of $\zeta$ stay in a closed half-plane, so the argument changes by at most $\pi$. This gives $|S(T)| \le m + \frac32$.

To bound $m$ consider the function
$$ g(z) = \tfrac12 \big( \zeta(z + iT) + \zeta(z - iT) \big) . $$ {#eq:anxf-backlund}
For real $z = \sigma$ the two values are conjugate, so $g(\sigma) = \operatorname{Re} \zeta(\sigma + iT)$. For $T \ge 2$ the poles of $g$ have the distance $\sqrt{1 + T^2} > 2$ from the point $2$. So $g$ is holomorphic for $|z - 2| \le \frac74$. There $|g(z)| \le C T^C$ with an absolute $C$ (@cor:anzf-polynomial-growth, and for small heights the function is bounded at a distance from the pole). At the center $g(2) \ge 1 - (\zeta(2) - 1) > 0.35$.

Choose a radius $R$ with $\frac{13}{8} \le R \le \frac74$ such that $g$ has no zero on the circle $|z - 2| = R$. By Jensen's formula (@thm:ent-jensen) the zeros $z_k$ of $g$ in the disc satisfy
$$ \sum_k \log \frac{R}{|z_k - 2|} \le \log (C T^C) - \log 0.35 . $$
The zeros that we count lie in $[\frac12, 2]$, at a distance of at most $\frac32$ from $2$. Each of them gives at least $\log \frac{13}{12}$. So $m = O(\log T)$.
:::

Together with the theorem we get $N(T) = \frac{T}{2\pi} \log \frac{T}{2\pi e} + O(\log T)$ for $T \ge 2$. Near the height $T$ the zeros have the density $\frac{1}{2\pi} \log \frac{T}{2\pi}$ for each unit of length.

## The zeros of an L-function

Let $\chi$ be a primitive character modulo $q > 1$. If $\chi$ is complex, then the zeros of $L(s, \chi)$ are not symmetric to the real axis. So we count on both sides: $N(T, \chi)$ is the number of nontrivial zeros with $|\gamma_\rho| \le T$, with their orders.

::: theorem thm:anxf-count-l (The number of zeros of an L-function)
Let $\chi$ be a primitive character modulo $q > 1$, and let $T \ge 2$. The number of nontrivial zeros of $L(s, \chi)$ with $-T \le \gamma_\rho \le T$ is
$$ N(T, \chi) = \frac T\pi \log \frac{qT}{2\pi e} + O(\log qT) . $$ {#eq:anxf-count-l}
The constant does not depend on $q$ and $\chi$.
:::

::: proof
Both sides are continuous from the right, so we may assume that no zero has a height $\pm T$. Take the entire function $\xi(s, \chi)$ of @eq:anch-xi and the rectangle $-1 \le \sigma \le 2$, $|t| \le T$. By @prop:anch-zeros its zeros are the nontrivial zeros, and they have $0 \le \sigma \le 1$. So the change of the argument around the rectangle is $2\pi N(T, \chi)$. By @eq:anch-xi-reflection $\xi(s, \chi)$ is a constant times $\overline{\xi(1 - \bar s, \chi)}$. As before, the half of the path to the left of $\sigma = \frac12$ gives the same change as the right half. So $\pi N(T, \chi)$ is the change along the path from $\frac12 - iT$ to $2 - iT$ to $2 + iT$ to $\frac12 + iT$.

The factor $(\frac q\pi)^{(s + a)/2}$ gives $T \log \frac q\pi$. The gamma factor gives $2 \operatorname{Im} \log\Gamma(\frac14 + \frac a2 + \frac{iT}{2}) = T \log \frac T2 - T + O(1)$ by Stirling's formula. The sum of these two is $T \log \frac{qT}{2\pi e} + O(1)$.

It remains to show that $\arg L(s, \chi)$ changes by $O(\log qT)$. On $\sigma = 2$ we have $\operatorname{Re} L(s, \chi) > 0$, so this side gives at most $\pi$. For the side at the height $T$ we use $g(z) = \frac12 \big( L(z + iT, \chi) + L(z - iT, \bar\chi) \big)$, which is $\operatorname{Re} L(\sigma + iT, \chi)$ for real $z = \sigma$. For $|z - 2| \le \frac74$ we have $\sigma \ge \frac14$, and @eq:anch-l-tail gives $|g(z)| \le 4q (T + 4)$. Also $g(2) > 0.35$. The rest of the proof of @prop:anxf-s-bound works without change. The side at the height $-T$ is the same with $\bar\chi$.
:::

For a real character the zeros are symmetric to the real axis. If $L(s, \chi)$ has no real zero in the strip, then there are $\frac12 N(T, \chi)$ zeros with $0 < \gamma_\rho \le T$. A real zero has the height $0$, so $N(T, \chi)$ counts it and this number does not. The theorem for $L(s, \chi)$ counts the zeros on both sides of the real axis, and this is the reason for the factor $2$ between the two theorems.

| $\chi$ | $T$ | $N(T, \chi)$ | $\frac T\pi \log \frac{qT}{2\pi e}$ |
| --- | --- | --- | --- |
| $\chi_{-4}$ | $30$ | $20$ | $18.62$ |
| $\chi_{-4}$ | $100$ | $100$ | $100.38$ |
| $\chi_{-3}$ | $30$ | $16$ | $15.87$ |
| $\chi_{-3}$ | $100$ | $92$ | $91.22$ |

::: check chk:anxf-counting
1. The smooth part at $T = 30$ is $3.5647$, and $N(30) = 3$. Find $S(30)$ from part 2 of the theorem, without the error term.
2. How does $S(T)$ change between two neighboring heights $\gamma_1 < \gamma_2$?
3. About how many zeros has $L(s, \chi)$ with $|\gamma_\rho| \le 10$ for a primitive $\chi$ modulo $1009$?
:::
