---
title: The logistic map beyond 4
---

This section returns to the opening example. For $\mu > 4$ the logistic map $f(x) = \mu x (1 - x)$ sends some points of $[0, 1]$ out of the interval, and the points that never leave form a Cantor set $\Lambda$. The names of @fig:symb-opening turn $f$ on $\Lambda$ into the shift on $\Sigma_2$.

## The set that stays

Let $\mu > 4$. The maximum of $f$ is $f(\frac12) = \mu/4 > 1$. The equation $f(x) = 1$ has the two roots $a$ and $1 - a$, with
$$ a = \frac{1 - \sqrt{1 - 4/\mu}}{2} \in \Big( 0, \frac12 \Big) . $$
Let $I_0 = [0, a]$ and $I_1 = [1 - a, 1]$. A point of $[0, 1]$ has $f(x) \in [0, 1]$ exactly when $x \in I_0 \cup I_1$. A point that leaves $[0, 1]$ never comes back: if $x < 0$, then $f(x) < x$, and if $x > 1$, then $f(x) < 0$; so the orbit decreases to $-\infty$. The map $f$ increases on $I_0$ and decreases on $I_1$, and it maps each of them onto $[0, 1]$.

Let $\Lambda_n$ be the set of the $x \in [0, 1]$ with $f^k(x) \in [0, 1]$ for $1 \le k \le n$, and let $\Lambda = \bigcap_n \Lambda_n$, the set of the points whose orbits stay in $[0, 1]$.

::: definition def:symb-itinerary (Itinerary)
Let $\mu > 4$ and $x \in \Lambda$. The **itinerary** of $x$ is the sequence $S(x) = s_0 s_1 s_2 \ldots \in \Sigma_2$ with $s_k = 0$ when $f^k(x) \in I_0$ and $s_k = 1$ when $f^k(x) \in I_1$.
:::

For a word $w = w_0 \ldots w_{n-1}$ let $I_w$ be the set of the $x \in [0, 1]$ with $f^k(x) \in I_{w_k}$ for $0 \le k < n$. Then $\Lambda_n$ is the union of the $2^n$ sets $I_w$ with $w$ of length $n$. For example, $S(0) = \overline{0}$, $S(1) = 1\overline{0}$, and the fixed point $1 - 1/\mu$ has $S = \overline{1}$. By the definition, $S(f(x)) = \sigma(S(x))$.

::: lemma lem:symb-intervals (The intervals of a word)
Let $\mu > 4$, and let $g_0 \colon [0, 1] \to I_0$ and $g_1 \colon [0, 1] \to I_1$ be the inverses of $f$ on $I_0$ and on $I_1$. For every word $w$ of length $n$,
$$ I_w = g_{w_0} \circ g_{w_1} \circ \cdots \circ g_{w_{n-1}} ([0, 1]) , $$
a nonempty closed interval, and $f^n$ maps it onto $[0, 1]$. The $2^n$ intervals $I_w$ are disjoint, and $I_{wj} \subseteq I_w$ for $j = 0, 1$.
:::

::: proof
By induction on $n$. For $n = 1$ the interval $I_{w_0} = g_{w_0}([0, 1])$ is mapped onto $[0, 1]$ by $f$. For a longer word $w = w_0 w'$, a point $x$ lies in $I_w$ exactly when $x \in I_{w_0}$ and $f(x) \in I_{w'}$, that is, $x = g_{w_0}(y)$ with $y \in I_{w'}$. So $I_w = g_{w_0}(I_{w'})$, a closed interval since $g_{w_0}$ is a homeomorphism onto its image, and $f^n = f^{n-1} \circ f$ maps it onto $f^{n-1}(I_{w'}) = [0, 1]$. Two different words of length $n$ first differ at some place $k$, and then their points have $f^k(x)$ in the disjoint sets $I_0$ and $I_1$. The inclusion $I_{wj} \subseteq I_w$ is the definition.
:::

@fig:symb-logistic-cantor shows the first four stages for $\mu = 5$. The order of the intervals $I_w$ along the line is not the order of the binary numbers $w$, because $g_1$ reverses the orientation. Of the two subintervals of $I_1$, the one in $I_{10}$ lies to the right.

::: figure fig:symb-logistic-cantor {fig=n10-symb-logistic-cantor panels=2 width=1.0}
The set $\Lambda$ for $\mu = 5$, with $a = 0.2764$. (a) The graph of $f^2$ over $\Lambda_1$, cut at the height $1$: four steep branches, each of which maps an interval $I_w$ with $w$ of length $2$ onto $[0, 1]$. (b) The stages $\Lambda_n$ for $n = 1, \ldots, 4$, with $2^n$ intervals each. Here $|f'| \ge \sqrt5$ on $\Lambda_1$, and the intervals of $\Lambda_n$ have lengths at most $a \cdot 5^{-(n-1)/2}$.
:::

## The coding theorem

The derivative $f'(x) = \mu (1 - 2x)$ has its least size on $I_0 \cup I_1$ at the inner ends $a$ and $1 - a$:
$$ |f'(x)| \ge \mu (1 - 2a) = \mu \sqrt{1 - 4/\mu} = \sqrt{\mu^2 - 4\mu} \qquad (x \in I_0 \cup I_1) . $$ {#eq:symb-expansion}
The bound $c = \sqrt{\mu^2 - 4\mu}$ exceeds $1$ exactly when $\mu^2 - 4\mu - 1 > 0$, that is, when $\mu > 2 + \sqrt5 = 4.236$. For $\mu = 4.5$ it is $1.5$, and for $\mu = 5$ it is $\sqrt5$.

::: theorem thm:symb-logistic (The logistic map beyond 4)
Let $\mu > 4$. The set $\Lambda$ is compact, it has no isolated points, and it contains no interval, so it is homeomorphic to the Cantor set. The itinerary $S \colon \Lambda \to \Sigma_2$ is a homeomorphism with $S \circ f = \sigma \circ S$, a conjugacy from $f$ on $\Lambda$ to the shift on $\Sigma_2$.
:::

We prove the theorem for $\mu > 2 + \sqrt5$. For $4 < \mu \le 2 + \sqrt5$ the derivative is less than $1$ near $a$ and $1 - a$, and the proof needs an iterate of $f$ that expands on $\Lambda$; @exr:symb-logistic-proof carries this out for $\mu = 4.1$ with $f^2$.

::: proof
Let $\mu > 2 + \sqrt5$ and $c = \sqrt{\mu^2 - 4\mu} > 1$. Let $w$ be a word of length $n$. By @lem:symb-intervals, $f^{n-1}$ maps $I_w$ onto $I_{w_{n-1}}$, of length $a$, and along the way the points stay in $I_0 \cup I_1$. By the chain rule and @eq:symb-expansion, $|(f^{n-1})'| \ge c^{n-1}$ on $I_w$, so by the mean value theorem
$$ |I_w| \le a\, c^{-(n-1)} . $$ {#eq:symb-length}

For $s \in \Sigma_2$ the intervals $I_{s_0 \ldots s_{n-1}}$ are nonempty, closed and nested, so their intersection is nonempty, and by @eq:symb-length it is a single point $x(s)$. A point $x \in \Lambda$ has $S(x) = s$ exactly when $x$ lies in all these intervals. So $S$ is a bijection from $\Lambda$ onto $\Sigma_2$, with the inverse $s \mapsto x(s)$.

The inverse is continuous: if $s$ and $t$ agree in their first $n$ symbols, then $x(s)$ and $x(t)$ lie in one interval $I_w$, so $|x(s) - x(t)| \le a\, c^{-(n-1)}$. The set $\Lambda$ is the image of the compact space $\Sigma_2$ under a continuous map, so it is compact, and a continuous bijection from a compact space onto a metric space is a homeomorphism. So $S$ is a homeomorphism, and $S \circ f = \sigma \circ S$ was noted above. By @prop:symb-cantor, $\Lambda$ has no isolated points. It contains no interval, since by @eq:symb-length it lies in a union of intervals of lengths at most $a\, c^{-(n-1)}$ that are disjoint. So $\Lambda$ is a Cantor set, homeomorphic to $C$ through $h \circ S$.
:::

Everything proved about the shift now holds for $f$ on $\Lambda$. By @thm:symb-shift, $f$ has exactly $2^n$ points with $f^n(x) = x$, all in $\Lambda$, and they are dense in $\Lambda$. By @prop:symb-dense-orbit some orbit is dense in $\Lambda$, and two orbits in $\Lambda$ separate. The points of $[0, 1]$ outside $\Lambda$ escape to $-\infty$. For $\mu = 4$ nothing escapes, $\Lambda = [0, 1]$, and $f$ is conjugate to the tent map by @prop:orb-tent-logistic; @sec:symb-markov codes the tent map in its turn. Chapter 7 follows the logistic family from $\mu = 0$ up to $4$.

## Computing itineraries

An itinerary is computed by iterating $f$ and comparing with $\frac12$, since $I_0$ lies to the left of $\frac12$ and $I_1$ to its right. The way back, from a word to its interval, uses @lem:symb-intervals, with the inverse branches
$$ g_0(y) = \frac{1 - \sqrt{1 - 4y/\mu}}{2} , \qquad g_1(y) = \frac{1 + \sqrt{1 - 4y/\mu}}{2} . $$

::: algorithm alg:symb-itinerary (Itinerary and point of the logistic map beyond 4)
1. input: $\mu > 4$, and either a point $x \in [0, 1]$ and a length $n$, or a word $w = w_0 \ldots w_{n-1}$
2. itinerary: for $k = 0, \ldots, n - 1$, stop if $x \notin [0, 1]$ (the orbit escapes); else record $s_k = 0$ if $x < \frac12$ and $s_k = 1$ otherwise, and set $x \leftarrow f(x)$
3. point: $[\ell, r] \leftarrow [0, 1]$
4. for $k = n - 1$ down to $0$: $[\ell, r] \leftarrow g_{w_k}([\ell, r])$, with the ends exchanged when $w_k = 1$
5. return the itinerary $s_0 \ldots s_{n-1}$, or the interval $I_w = [\ell, r]$, of length at most $a\, c^{-(n-1)}$ by @eq:symb-length
:::

The functions `Itinerary` and `Point` of the package `shift` follow steps 2 and 3 to 5.

```go file=examples/N10/shift/shift.go region=point
branch := func(sym int, y float64) float64 {
    r := math.Sqrt(1 - 4*y/mu)
    if sym == 0 {
        return (1 - r) / 2
    }
    return (1 + r) / 2
}
lo, hi = 0, 1
for k := len(s) - 1; k >= 0; k-- {
    lo, hi = branch(s[k], lo), branch(s[k], hi)
    if lo > hi {
        lo, hi = hi, lo
    }
}
return lo, hi
```

The itinerary in floating point is reliable only for a limited number of steps. By @eq:symb-expansion the error of $f^k(x)$ grows like $c^k$, so in double precision at most about $52 \log 2/\log c$ symbols are correct, $89$ for $\mu = 4.5$. Since $c$ is only a lower bound for $|f'|$, the true count is smaller, about $33$ for $\mu = 4.5$. The way back has no such limit, since for $c > 1$ the branches $g_j$ contract.

::: check chk:symb-logistic
1. For $\mu = 4.5$, find $a$, and check that $I_0 = [0, \frac13]$ and $I_1 = [\frac23, 1]$.
2. Which point of $\Lambda$ has the itinerary $\overline{0}$, and which one has $\overline{1}$?
3. For $\mu = 5$, how many points of $\Lambda$ have $f^4(x) = x$, and how many of them have the prime period $4$?
:::
