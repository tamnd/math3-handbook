---
title: Markov partitions
---

For the logistic map beyond $4$ the coding was a conjugacy. For maps that keep the whole interval, such as the doubling map and the tent map, the coding is only a semiconjugacy: a countable set of points, the dyadic rationals, has two names. This section codes a map by a partition of the interval whose pieces are mapped onto unions of pieces, and it shows the same idea for the cat map of the torus of Chapter 4.

## The doubling map

Let $D(x) = 2x \bmod 1$ be the doubling map on the circle $\mathbb{R}/\mathbb{Z}$, and let
$$ \pi(s) = \sum_{k = 0}^{\infty} \frac{s_k}{2^{k+1}} \bmod 1 $$
for $s \in \Sigma_2$, the number with the binary digits $s_0 s_1 s_2 \ldots$. Then $\pi(\sigma(s)) = 2 \pi(s) - s_0 \equiv D(\pi(s)) \pmod 1$, which is @eq:orb-doubling-binary. The map $\pi$ is continuous, since sequences in one cylinder of length $n$ go to numbers within $2^{-n}$ of each other. It is onto, since every number has a binary expansion. It is one to one except at the dyadic rationals $j/2^m$ of the circle, which have two expansions, such as $0111\ldots$ and $1000\ldots$ for $\frac12$, and $\overline{0}$ and $\overline{1}$ for $0$. So $\pi$ is a semiconjugacy from the shift on $\Sigma_2$ to $D$ in the sense of @def:orb-conjugacy, and not a conjugacy: the circle is connected and $\Sigma_2$ is not. The symbol $s_k$ records whether $D^k(x)$ lies in $[0, \frac12]$ or in $[\frac12, 1]$.

## Markov partitions of the interval

::: definition def:symb-markov-partition (Markov partition)
Let $f \colon [0, 1] \to [0, 1]$ be continuous, and let $0 = c_0 < c_1 < \cdots < c_m = 1$ with the intervals $J_i = [c_{i-1}, c_i]$. The intervals $J_1, \ldots, J_m$ form a **Markov partition** of $f$ if $f$ is strictly monotone on each $J_i$ and $f$ maps the set $\{ c_0, \ldots, c_m \}$ into itself. Its transition matrix $M$ has $M_{ij} = 1$ when $J_j \subseteq f(J_i)$ and $M_{ij} = 0$ otherwise.
:::

Since $f$ is monotone on $J_i$ and maps its ends to points $c_p$ and $c_q$, the image $f(J_i)$ is the interval between $c_p$ and $c_q$, a union of the intervals $J_j$ with $M_{ij} = 1$. The map is expanding on the partition if there is a $c > 1$ with $|f(x) - f(y)| \ge c\, |x - y|$ whenever $x$ and $y$ lie in one $J_i$.

::: proposition prop:symb-markov-semiconjugacy (The coding of a Markov partition)
Let $J_1, \ldots, J_m$ be a Markov partition of $f$ with the transition matrix $M$, on which $f$ is expanding, and let $\Sigma_M$ be the subshift of @eq:symb-sigma-a on the symbols $1, \ldots, m$. For each $s \in \Sigma_M$ there is exactly one point $\pi(s)$ with $f^n(\pi(s)) \in J_{s_n}$ for all $n \ge 0$. The map $\pi \colon \Sigma_M \to [0, 1]$ is continuous and onto, and $\pi \circ \sigma = f \circ \pi$. A point $x$ has exactly one preimage under $\pi$ unless its orbit meets one of the points $c_j$.
:::

::: proof
Let $s \in \Sigma_M$ and $n \ge 0$. Put $K_n = J_{s_n}$, and for $k = n - 1, \ldots, 0$ let $K_k$ be the set of the $x \in J_{s_k}$ with $f(x) \in K_{k+1}$. Since $K_{k+1} \subseteq J_{s_{k+1}} \subseteq f(J_{s_k})$ and $f$ is a homeomorphism from $J_{s_k}$ onto $f(J_{s_k})$, each $K_k$ is a nonempty closed interval that $f$ maps onto $K_{k+1}$, and $|K_k| \le |K_{k+1}|/c$. So the set $K^{(n)}(s) = K_0$ of the points with $f^k(x) \in J_{s_k}$ for $k \le n$ is a closed interval of length at most $c^{-n}$. These intervals are nested in $n$, so they meet in exactly one point $\pi(s)$. If $s$ and $t$ agree up to the place $n$, then $\pi(s)$ and $\pi(t)$ lie in $K^{(n)}(s)$, within $c^{-n}$ of each other, so $\pi$ is continuous. The point $f(\pi(s))$ has $f^n(f(\pi(s))) \in J_{s_{n+1}}$ for all $n$, so it is $\pi(\sigma(s))$ by the uniqueness.

Let $x \in [0, 1]$. Choose $s_0$ with $x \in J_{s_0}$. Once $s_n$ is chosen with $f^n(x) \in J_{s_n}$, the point $f^{n+1}(x)$ lies in $f(J_{s_n})$, a union of intervals $J_j$ with $M_{s_n j} = 1$, so we can choose $s_{n+1}$ among them with $f^{n+1}(x) \in J_{s_{n+1}}$. This gives $s \in \Sigma_M$ with $\pi(s) = x$. If the orbit of $x$ meets no $c_j$, each $f^n(x)$ lies inside exactly one $J_i$, so the choices are forced.
:::

For the tent map $T(x) = 1 - |2x - 1|$ with the points $0, \frac12, 1$, both intervals are mapped onto $[0, 1]$, the transition matrix has only $1$s, and $T$ is expanding with $c = 2$. So the coding map $\pi$ is a semiconjugacy from the full shift on $\Sigma_2$ onto $T$, and through @prop:orb-tent-logistic onto the logistic map with $\mu = 4$. The points $0, \frac12, \frac23, 1$ give a finer Markov partition, since $T(\frac12) = 1$, $T(1) = 0$ and $T(\frac23) = \frac23$. It is drawn in @fig:symb-markov.

::: figure fig:symb-markov {fig=n10-symb-markov panels=2 width=1.0}
A Markov partition of the tent map. (a) The graph of $T$ with the points $0, \frac12, \frac23, 1$ on both axes, which cut $[0, 1]$ into $J_1 = [0, \frac12]$, $J_2 = [\frac12, \frac23]$ and $J_3 = [\frac23, 1]$. Then $T(J_1) = J_1 \cup J_2 \cup J_3$, $T(J_2) = J_3$ and $T(J_3) = J_1 \cup J_2$. (b) The graph of the transition matrix $M$ of @eq:symb-tent-matrix.
:::

The transition matrix is
$$ M = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix} . $$ {#eq:symb-tent-matrix}
The lengths $(\frac12, \frac16, \frac13)$ of the three intervals form an eigenvector of $M$ for the eigenvalue $2$, since $T$ doubles the length of each $J_i$ and $(M\ell)_i$ is the length of $T(J_i)$. The eigenvalues of $M$ are $2$, $-1$ and $0$, so $\operatorname{tr} M^n = 2^n + (-1)^n$. The tent map has $2^n$ points with $T^n(x) = x$, which is a different number. The difference comes from the points whose orbits meet the partition points. The fixed point $\frac23$ lies in $J_2$ and in $J_3$, and since $M_{22} = M_{33} = 0$ its codes are $\overline{23}$ and $\overline{32}$, two points of period $2$ and no fixed point. The semiconjugacy changes the counts of periodic points on a small set, and @exr:symb-tent-markov counts the change.

## The cat map

The cat map of Chapter 4 is the map of the torus $\mathbb{R}^2/\mathbb{Z}^2$ given by the matrix $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$. Its eigenvalues are $\lambda = \varphi^2 = 2.618$ and $\lambda^{-1}$, with the unit eigenvectors $u = (\varphi, 1)/\nu$ and $v = (-1, \varphi)/\nu$, where $\nu = \sqrt{\varphi^2 + 1}$. The map stretches by $\lambda$ along $u$ and shrinks by $\lambda^{-1}$ along $v$. Adler and Weiss found a Markov partition of it into two rectangles with sides along $u$ and $v$ [@adler1970]. Let $R_1$ be the square with the corner $0$ and the sides $(\varphi/\nu) u$ and $(\varphi/\nu) v$, and let $R_2$ be the square with the corner $(\varphi/\nu) v$ and the sides $(1/\nu) u$ and $(1/\nu) v$. Their areas add up to $(\varphi^2 + 1)/\nu^2 = 1$, and they are drawn in @fig:symb-cat-markov.

::: figure fig:symb-cat-markov {fig=n10-symb-cat-markov panels=2 width=1.0}
The Markov partition of the cat map. (a) The squares $R_1$ and $R_2$, with sides along the unstable direction $u$ and the stable direction $v$, beside the unit square; together they form a fundamental domain of $\mathbb{Z}^2$. (b) The images $A(R_1)$ and $A(R_2)$, long thin rectangles along $u$, over the tiling of the plane by the translates of $R_1$ and $R_2$. The image $A(R_1)$ crosses two translates of $R_1$ and one of $R_2$ from side to side, and $A(R_2)$ crosses one of each.
:::

The translates of $R_1$ and $R_2$ by $\mathbb{Z}^2$ tile the plane, so the two squares project to a partition of the torus. As @fig:symb-cat-markov shows, each image $A(R_i)$ crosses the projected rectangles $R_j$ in full strips from one side to the other along $u$, in $M_{ij}$ strips with
$$ M = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} . $$
This is the Markov property in two dimensions: the images cross the pieces completely along the expanding direction. Code a point by the sequence of strips that its orbit visits, forward and backward in time. This gives the two-sided edge shift of $M$ (@exr:symb-edge-shift), whose five edges label the five strips. It also gives a semiconjugacy onto the torus, one to one off the orbits of the boundaries [@adler1970]. The proof is the one of @prop:symb-markov-semiconjugacy in two directions, with nested rectangles in the place of nested intervals; Chapter 9 gives it for the horseshoe. The traces of $M^n$ are $\lambda^n + \lambda^{-n}$, while the cat map has $\lambda^n + \lambda^{-n} - 2$ points with $A^n x = x$; as for the tent map, the boundaries make the difference.

::: check chk:symb-markov
1. Find the point $\pi(s)$ of the doubling map for $s = \overline{01}$, and check that $D$ maps it to $\pi(\overline{10})$.
2. Is the partition of $[0, 1]$ by the points $0, \frac13, 1$ a Markov partition of the tent map?
3. Compute $\operatorname{tr} M^2$ for the matrix @eq:symb-tent-matrix, and list the codes of the points with $T^2(x) = x$ that it counts.
:::
