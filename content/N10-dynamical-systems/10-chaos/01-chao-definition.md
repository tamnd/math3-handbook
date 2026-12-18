---
title: What chaos means
---

The logistic map $L(x) = 4x(1 - x)$ shows the same effect as the Lorenz system in a single variable. @fig:chao-sensitive follows two orbits that start $10^{-10}$ apart. Their distance doubles at each step on average, so after about $32$ steps it is as large as the interval. A computer that stores $16$ digits loses one binary digit of the starting point at each step, and after $53$ steps it has none left.

::: figure fig:chao-sensitive {fig=n10-chao-sensitive panels=1 width=0.8}
The distance $|x_n - y_n|$ of the orbits of $x_0 = 0.3$ and $y_0 = 0.3 + 10^{-10}$ under $L(x) = 4x(1 - x)$, on a logarithmic scale, for $0 \le n \le 45$, computed with $60$ decimal digits. The dashed line is $10^{-10} \cdot 2^n$. The distance follows it, a little below at times, until it reaches $0.4$ near $n = 32$, and then it wanders below $1$.
:::

Sensitive dependence by itself is not chaos. The map $x \mapsto 2x$ of the real line separates every two orbits, and yet every orbit except $0$ goes to infinity in the most orderly way. Chaos needs the orbits to come back and to mix. Devaney's definition asks for two kinds of return. Let $f \colon X \to X$ be a continuous map of a metric space. The map has sensitive dependence on initial conditions if there is a $\delta > 0$ such that for every $x \in X$ and every $\varepsilon > 0$ there are a point $y$ with $d(x, y) < \varepsilon$ and an $n \ge 0$ with $d(f^n(x), f^n(y)) \ge \delta$. This is @def:dep-sensitive of N4 with the time $t$ replaced by the step $n$.

::: definition def:chao-devaney (Chaos in the sense of Devaney)
A continuous map $f \colon X \to X$ of a metric space is **chaotic in the sense of Devaney** if

1. $f$ is topologically transitive (@def:symb-transitive),
2. the periodic points of $f$ are dense in $X$, and
3. $f$ has sensitive dependence on initial conditions.
:::

The first condition says that orbits pass from every region to every other, so the space cannot be split into two open invariant pieces. The second gives a dense skeleton of orderly orbits. The third makes the orbits impossible to predict at a fixed accuracy. It turned out that the third is a consequence of the first two.

::: theorem thm:chao-banks (Banks, Brooks, Cairns, Davis and Stacey)
Let $X$ be an infinite metric space, and let $f \colon X \to X$ be continuous, topologically transitive and with dense periodic points. Then $f$ has sensitive dependence on initial conditions.
:::

::: proof
A finite dense subset of $X$ would be closed, so it would be all of $X$. So $f$ has infinitely many periodic points, and two of them, $q_1$ and $q_2$, have disjoint orbits $O_1$ and $O_2$. Let $\delta_0 = d(O_1, O_2) > 0$, the least distance of a point of $O_1$ from a point of $O_2$. For every $x \in X$ one of the two orbits has the distance at least $\delta_0/2$ from $x$, by the triangle inequality. Let $\delta = \delta_0/8$.

Let $x \in X$ and $0 < \varepsilon < \delta$, and let $U$ be the ball of radius $\varepsilon$ about $x$. Take a periodic point $p \in U$, of period $n$, and a periodic point $q$ whose orbit has the distance at least $4\delta$ from $x$. The set
$$ V = \bigcap_{i = 0}^{n} f^{-i}\bigl(B(f^i(q), \delta)\bigr) $$
is open, and it contains $q$. By transitivity there are a $y \in U$ and a $k \ge 1$ with $f^k(y) \in V$. Choose $j$ with $0 \le nj - k \le n$, and let $m = nj$. Then $f^m(p) = p$, and $f^m(y) = f^{m - k}(f^k(y))$ lies within $\delta$ of $f^{m - k}(q)$. Now $d(p, f^{m - k}(q)) \ge 4\delta - \varepsilon > 3\delta$, so
$$ d(f^m(p), f^m(y)) \ge d(p, f^{m - k}(q)) - d(f^{m - k}(q), f^m(y)) > 2\delta . $$
So $f^m(x)$ has the distance at least $\delta$ from $f^m(p)$ or from $f^m(y)$, and both $p$ and $y$ lie within $\varepsilon$ of $x$.
:::

The theorem makes the definition easy to check: only the first two conditions need work.

::: proposition prop:chao-examples (Chaotic maps)
The following maps are chaotic in the sense of Devaney: the shift $\sigma$ on $\Sigma_N$ for $N \ge 2$, the tent map $T$ and the logistic map $L = f_4$ on $[0, 1]$, and the cat map $f_A$ on $T^2$.
:::

::: proof
By @thm:chao-banks we need transitivity and dense periodic points. For the shift, the periodic points are dense by @thm:symb-shift, and there is a dense orbit by @prop:symb-dense-orbit, so $\sigma$ is transitive.

For the tent map, $T^n$ is linear with the slope $\pm 2^n$ on each interval $I_{n,j} = [j 2^{-n}, (j + 1) 2^{-n}]$, and it maps $I_{n,j}$ onto $[0, 1]$. So $T^n(x) - x$ changes sign on $I_{n,j}$, which then holds a point of period $n$, by @thm:intermediate-value. Every open set contains some $I_{n,j}$, so the periodic points are dense, and $T^n$ maps the open set onto $[0, 1]$, so $T$ is transitive.

The conjugacy $h$ of @prop:orb-tent-logistic is a homeomorphism with $h \circ T = L \circ h$. It maps periodic points to periodic points and open sets to open sets, so both properties pass from $T$ to $L$.

For the cat map, the periodic points are dense by @prop:sst-cat-periodic. Let $e_u$ be the unit eigenvector of $A$ for $\lambda = \frac{3 + \sqrt5}{2}$. By @prop:sst-cat-dense-lines and the compactness of $T^2$, for every $r > 0$ there is a length $\ell_r$ such that every segment $\{ z + t e_u : 0 \le t \le \ell_r \}$ meets every ball of radius $r$. An open set $U$ contains a segment $\{ z + t e_u : 0 \le t \le \ell \}$, and $f_A^n$ maps it onto a segment of the length $\lambda^n \ell$ in the same direction. Once $\lambda^n \ell \ge \ell_r$, this meets every ball of radius $r$, so $f_A$ is transitive.
:::

The doubling map is chaotic too (@exr:chao-doubling-devaney). A conjugacy of compact spaces keeps sensitive dependence, but on other spaces it need not (@exr:chao-banks-finite). The proof above avoids that issue by moving only the first two conditions across.

::: pitfall pit:chao-li-yorke
The word chaos has more than one meaning. Li and Yorke used it for a map with a scrambled set (@def:logi-scrambled), and @thm:logi-li-yorke gives one from a point of period three. A map can be chaotic in that sense and have an attracting cycle that almost every orbit approaches, as the logistic map does at $\mu = 3.835$. Devaney's definition concerns all of $X$, and so it rules this out. Other authors ask for positive topological entropy, the subject of the next section.
:::

::: check chk:chao-definition
1. Is the rotation $R_\alpha$ with $\alpha$ irrational chaotic in the sense of Devaney? Which conditions hold?
2. Show that $T \circ T$ has exactly $4$ fixed points, and find them.
3. In the proof of @thm:chao-banks, why must the two periodic orbits be disjoint, and not only different points?
:::
