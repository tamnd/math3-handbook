---
title: Coding the horseshoe
---

Each point of $\Lambda$ visits the strips $V_0$ and $V_1$ in some order, forward and backward in time. This section shows that the order of the visits, a two-sided sequence of zeros and ones, names the point, and that $f$ acts on the names as the shift.

## Itineraries

::: definition def:hors-itinerary (The code of a point)
The *code* of a point $p \in \Lambda$ is the sequence $h(p) = (s_k)_{k \in \mathbb{Z}}$ in $\Sigma_2^{\mathbb{Z}}$ with $f^k(p) \in V_{s_k}$ for all $k \in \mathbb{Z}$.
:::

The code is well defined, since $f$ is one to one on $\Lambda$, every point of $\Lambda$ lies in $V_0 \cup V_1$, and $V_0$ and $V_1$ are disjoint. The two halves of the code come from the two coordinates. For $t \in C$, call $\tau(t) = 0$ when $t \le \frac13$ and $\tau(t) = 1$ when $t \ge \frac23$, and call $\tau(t)\,\tau(T(t))\,\tau(T^2(t)) \ldots$ the $T$-itinerary of $t$.

::: lemma lem:hors-tent-itinerary (Itineraries of the tent map)
For each word $w_0 \ldots w_{n-1}$ of zeros and ones, the points $t \in C$ whose $T$-itinerary begins with $w_0 \ldots w_{n-1}$ form $C \cap I$, where $I$ is one of the $2^n$ intervals of $C_n$. Different words give different intervals. The map that sends $t \in C$ to its $T$-itinerary is a homeomorphism from $C$ onto $\Sigma_2$.
:::

::: proof
Induction on $n$, with $n = 0$ trivial. The points of $C$ with the itinerary $w_0 w_1 \ldots w_n$ are the points $t$ in the third $J_{w_0}$ of $[0, 1]$, where $J_0 = [0, \frac13]$ and $J_1 = [\frac23, 1]$, for which $T(t)$ has the itinerary $w_1 \ldots w_n$. By induction $T(t) \in C \cap I'$ for an interval $I'$ of $C_n$. The branch of $T$ on $J_{w_0}$ is an affine bijection onto $[0, 1]$ that maps $C \cap J_{w_0}$ onto $C$ and $C_{n+1} \cap J_{w_0}$ onto $C_n$, by the formula for $K_{n+1}$ in the last section. Its inverse maps $I'$ onto an interval $I$ of $C_{n+1}$ of length $3^{-n-1}$. Different words differ either in $w_0$, which gives different thirds, or later, which gives different intervals $I'$ and so different $I$.

So the itinerary map is one to one: two points with the same itinerary lie in a common interval of each $C_n$, of length $3^{-n}$. It is onto, since for each sequence the closed sets $C \cap I$ for its first $n$ symbols are nonempty and nested, and their intersection is nonempty by compactness. It is continuous, since the points of $C$ with a given first $n$ symbols form $C \cap I$, which is open in $C$ because the intervals of $C_n$ are separated by gaps. A continuous bijection from a compact space onto a metric space is a homeomorphism.
:::

The itinerary is not the string of ternary digits. The branch on $[\frac23, 1]$ reverses the order, so the intervals of $C_2$ carry, from left to right, the words $00$, $01$, $11$ and $10$.

For $p = (x, y) \in \Lambda$ the first coordinate of $f^k(p)$ is $T^k(x)$ for $k \ge 0$, so $s_0 s_1 s_2 \ldots$ is the $T$-itinerary of $x$. The past works the same way. The point $p$ lies in $f(V_{s_{-1}}) \cap S = H_{s_{-1}}$, and the second coordinate of $f^{-1}(p)$ is $T(y)$ by @eq:hors-inverse. So $s_{-1} s_{-2} s_{-3} \ldots$ is the $T$-itinerary of $y$, read from $s_{-1}$ backwards. @fig:hors-nested shows the result: fixing the symbols $s_{-n}, \ldots, s_{n-1}$ picks out the points of $\Lambda$ in one square of side $3^{-n}$.

::: figure fig:hors-nested {fig=n10-hors-nested panels=2 width=1.0}
The squares of $\Lambda$ by their codes. (a) The four squares $V_i \cap H_j$, labelled $s_{-1} s_0$, where $s_{-1} = j$ and $s_0 = i$. (b) The sixteen squares of the next stage. The columns carry $s_0 s_1$, from left to right $00$, $01$, $11$ and $10$, and the rows carry $s_{-2} s_{-1}$, from bottom to top $00$, $10$, $11$ and $01$.
:::

## The conjugacy

::: theorem thm:hors-horseshoe-conjugacy (The horseshoe is the two-sided shift)
The code $h \colon \Lambda \to \Sigma_2^{\mathbb{Z}}$ is a homeomorphism, and $h \circ f = \sigma \circ h$ on $\Lambda$. So $f$ on $\Lambda$ is conjugate to the two-sided shift on two symbols.
:::

::: proof
The point $f^k(f(p)) = f^{k+1}(p)$ lies in $V_{s_{k+1}}$, so the code of $f(p)$ is $\sigma(h(p))$.

Let $\iota \colon C \to \Sigma_2$ be the itinerary map of @lem:hors-tent-itinerary, and for $s \in \Sigma_2^{\mathbb{Z}}$ let $s^+ = (s_0, s_1, \ldots)$ and $s^- = (s_{-1}, s_{-2}, \ldots)$. The discussion above shows that $h(x, y)^+ = \iota(x)$ and $h(x, y)^- = \iota(y)$. The map $s \mapsto (s^+, s^-)$ is a homeomorphism from $\Sigma_2^{\mathbb{Z}}$ onto $\Sigma_2 \times \Sigma_2$, since a sequence is near $s$ exactly when it agrees with $s$ on a long block of places about $0$. So $h$ is the composite of the homeomorphism $\iota \times \iota$ from $\Lambda = C \times C$ onto $\Sigma_2 \times \Sigma_2$ and the inverse of this one, and $h$ is a homeomorphism.
:::

So everything that @prop:symb-two-sided says about the shift holds for the horseshoe.

::: proposition prop:hors-periodic (Periodic points of the horseshoe)
For each $n \ge 1$ the horseshoe has exactly $2^n$ points with $f^n(p) = p$, and they all lie in $\Lambda$. The periodic points are dense in $\Lambda$, and $\Lambda$ contains a dense orbit.
:::

::: proof
The map $f$ is defined on $S$, so a point with $f^n(p) = p$ has its whole orbit in $S$ and lies in $\Lambda$. The rest is @prop:symb-two-sided, carried over by the conjugacy $h$.
:::

A periodic point is found from its code. If the code repeats the block $s_0 \ldots s_{n-1}$, then $x$ is the fixed point of the affine map $T_{s_{n-1}} \circ \cdots \circ T_{s_0}$, where $T_0(t) = 3t$ and $T_1(t) = 3 - 3t$ are the two branches. The past repeats the reversed block, so $y$ is the fixed point of $T_{s_0} \circ \cdots \circ T_{s_{n-1}}$.

::: example ex:hors-period-three (A point of period three)
Take the block $001$. Then $x$ solves $T_1(T_0(T_0(x))) = 3 - 27x = x$, so $x = \frac{3}{28}$. The reversed block is $100$, and $y$ solves $T_0(T_0(T_1(y))) = 27 - 27y = y$, so $y = \frac{27}{28}$. The orbit is
$$ \big( \tfrac{3}{28}, \tfrac{27}{28} \big) \mapsto \big( \tfrac{9}{28}, \tfrac{9}{28} \big) \mapsto \big( \tfrac{27}{28}, \tfrac{3}{28} \big) \mapsto \big( \tfrac{3}{28}, \tfrac{27}{28} \big) , $$
and the three points lie in $V_0$, $V_0$ and $V_1$, as the code says. The block $011$ gives $(\frac{3}{13}, \frac{9}{13})$ in the same way. These two orbits and the two fixed points make up the $2^3 = 8$ points with $f^3(p) = p$.
:::

The function `Point` of the Go package finds the point with a given periodic code by iterating the inverse branches, which contract by the factor $3$. It returns $(0.10714, 0.96429)$ for $001$ and $(0.23077, 0.69231)$ for $011$.

::: check chk:hors-coding
1. Find the code of the fixed point $(\frac34, \frac34)$ and of the point $(\frac{3}{10}, \frac{9}{10})$.
2. Which square of @fig:hors-nested (b) contains $(\frac{3}{28}, \frac{27}{28})$? Give its labels $s_0 s_1$ and $s_{-2} s_{-1}$.
3. Why does $\Lambda$ contain uncountably many points that are not periodic?
:::
