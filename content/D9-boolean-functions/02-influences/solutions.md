---
title: Solutions
---

## Check yourself

::: answer chk:infl-opening

1. Voter 1 decides when the other four split two against two. This happens in $\binom{4}{2} = 6$ of the $16$ profiles.
2. No. If the other two members vote alike, they decide the first committee, and the vote of voter 1 changes nothing.
3. The map $x \mapsto -x$ is a bijection of the cube, so $-x$ is uniform when $x$ is uniform. Since $f(-x) = -f(x)$, $f(x) = -1$ exactly when $f(-x) = 1$. So $\Pr[f = -1] = \Pr[f = 1] = \frac{1}{2}$.
:::

::: answer chk:infl-influence

1. $\mathrm{OR}_2$ is $1$ only at $(1, 1)$. The coordinate $i$ is a pivotal coordinate exactly when the other coordinate is $1$, so $\operatorname{Inf}_i[\mathrm{OR}_2] = \frac{1}{2}$ and $\mathbf{I}[\mathrm{OR}_2] = 1$.
2. A change of one sign changes the parity, so all $12$ edges have two values.
3. $-f(x) \ne -f(y)$ exactly when $f(x) \ne f(y)$. For $g$, use $-(x^{\oplus i}) = (-x)^{\oplus i}$: $g(x) \ne g(x^{\oplus i})$ exactly when $f(y) \ne f(y^{\oplus i})$ for $y = -x$, and $y$ is uniform.
:::

::: answer chk:infl-derivative

1. $D_1 f = 3 + x_2$ and $D_2 f = x_1$. So $\operatorname{Inf}_1[f] = \mathbb{E}[(3 + x_2)^2] = 9 + 1 = 10$ and $\operatorname{Inf}_2[f] = 1$. By coefficients, $3^2 + 1^2 = 10$ and $1^2 = 1$.
2. The coefficients are $\frac{1}{2}$ at $\emptyset$, $\{1\}$, $\{2\}$ and $-\frac{1}{2}$ at $\{1, 2\}$. So $\mathbf{I} = 1 \cdot \frac{1}{4} + 1 \cdot \frac{1}{4} + 2 \cdot \frac{1}{4} = 1$.
3. Yes. If $x \le y$ and $\mathrm{AND}_3(y) = -1$, then $y = (-1, -1, -1)$, so $x = y$. The coefficient is $\mathbb{E}[f x_1] = -2 \cdot \frac{1}{8} \cdot (-1) = \frac{1}{4}$, since $f = 1 - 2 \cdot 1_{\{(-1, -1, -1)\}}$. The coordinate $1$ is a pivotal coordinate when $x_2 = x_3 = -1$, with probability $\frac{1}{4}$. The two numbers agree.
:::

::: answer chk:infl-poincare

1. $\Pr[f = -1] = \frac{1}{8}$, so $\mathbb{E}[f] = \frac{3}{4}$ and $\operatorname{Var}(f) = 1 - \frac{9}{16} = \frac{7}{16}$. Each influence is $\frac{1}{4}$, so $\mathbf{I}[f] = \frac{3}{4}$. The difference is $\frac{5}{16}$.
2. $\operatorname{Var}(f) = 1 + c^2$ and $\mathbf{I}[f] = 1 + 2 c^2$. They are equal only for $c = 0$.
3. $\operatorname{Var}(f) = 4 \cdot \frac{1}{10} \cdot \frac{9}{10} = 0.36$. So $\mathbf{I}[f] \ge 0.36$, and some coordinate has an influence of at least $0.036$.
:::

::: answer chk:infl-majority

1. $7 \cdot \binom{6}{3} / 2^6 = 7 \cdot 20 / 64 = \frac{35}{16}$, as in the table.
2. For $n = 1$, $\hat{f}(\{1\}) = 1 = \mathbb{E}|x_1|$, an equality, and $x_1 = \mathrm{Maj}_1$. For $n = 3$ the left side is $1$ and $\mathbb{E}|x_1 + x_2 + x_3| = \frac{3}{2}$, so there is no equality.
3. $\mathbf{I}[\mathrm{Maj}_9] = 9 \cdot \binom{8}{4} / 2^8 = \frac{630}{256} \approx 2.461$, and $\frac{9}{4} = 2.25$.
:::

::: answer chk:infl-edges

1. $a = 2$ and $e(A) = 1$, so $|\partial A| = 4 \cdot 2 - 2 = 6$. The bound is $2 (4 - \log_2 2) = 6$. The set is a subcube of dimension $1$, and the bound is sharp.
2. $|\partial A|$ is an integer. The number $3(n - \log_2 3)$ is not, since $\log_2 3$ is irrational: $2^p = 3^q$ has no solution in positive integers.
3. Poincaré gives $4 \cdot \frac{3}{4} \cdot \frac{1}{4} = 0.75$, and $2 \cdot \frac{3}{4} \log_2 \frac{4}{3} \approx 0.623$. Poincaré is larger. The complement, with $\alpha' = \frac{1}{4}$, gives $1$, better than both.
:::

::: answer chk:infl-tribes

1. $\Pr[\mathrm{Tribes}_{2, 2} = 1] = (\frac{3}{4})^2 = \frac{9}{16}$, so $\Pr[\mathrm{Tribes}_{2, 2} = -1] = \frac{7}{16}$. Each influence is $2^{-1} \cdot \frac{3}{4} = \frac{3}{8}$.
2. None. A change of one coordinate changes at most one tribe, and the other true tribe keeps the result true.
3. $(1 - 2^{-w})^s$ is about $e^{-s 2^{-w}}$, and this is $\frac{1}{2}$ when $s 2^{-w} = \ln 2$. Part 1 of @prop:infl-tribes makes this exact.
:::

::: answer chk:infl-product

1. $\mathbb{E}_1 f = x_2 \mathbb{E}_1 x_1 = 0$ and $\mathbb{E}_2 f = 0$, so $\operatorname{Var}_1 f = \operatorname{Var}_2 f = \mathbb{E}_1[(x_1 x_2)^2] = 1$. For $i \ge 3$, $\mathbb{E}_i f = f$ and $\operatorname{Var}_i f = 0$. This agrees with $(D_1 f)^2 = x_2^2 = 1$.
2. By part 3 of @prop:infl-product, $\operatorname{Inf}_1[f] = \operatorname{Var}(X_1) = \frac{1}{12}$, and $\operatorname{Var}(f) = \frac{1}{6} = \mathbf{I}[f]$.
3. The steps $\Delta_k$ reveal the coordinates one at a time, so the proof needs some order. Each order gives a proof, with other steps but with the same bound $\sum_k \operatorname{Inf}_k[f]$.
:::

## Exercises

::: solution exr:infl-or
The coordinate $i$ is a pivotal coordinate at $x$ exactly when all other coordinates are $1$: then $x_i$ by itself decides if $x$ is the point $(1, \dots, 1)$. So $\operatorname{Inf}_i[\mathrm{OR}_n] = 2^{1-n}$ and $\mathbf{I}[\mathrm{OR}_n] = n 2^{1-n}$.

The functions $f$ and $-f$ have the same pivotal coordinates at each point, so $\mathbf{I}[-f] = \mathbf{I}[f]$. Take $g = -\mathrm{OR}_n$, which is $-1$ only on the set $B = \{(1, \dots, 1)\}$ with $\mu(B) = 2^{-n}$. Then @eq:infl-isoperimetry gives $\mathbf{I}[g] \ge 2 \cdot 2^{-n} \cdot n = n 2^{1-n}$, an equality. This is the case of a subcube of dimension $0$.

$\Pr[\mathrm{OR}_n = 1] = 2^{-n}$, so $\mathbb{E}[\mathrm{OR}_n] = 2^{1-n} - 1$ and $\operatorname{Var}(\mathrm{OR}_n) = 1 - (1 - 2^{1-n})^2 = 2^{2-n}(1 - 2^{-n})$. The quotient $\mathbf{I} / \operatorname{Var}$ is $\frac{n}{2(1 - 2^{-n})}$: $1$ for $n = 1$, $\frac{4}{3}$ for $n = 2$, and it grows like $\frac{n}{2}$.
:::

::: solution exr:infl-parity
For $i \in S$, a change of $x_i$ changes the sign of $\chi_S(x)$ at every point. So $i$ is a pivotal coordinate everywhere and $\operatorname{Inf}_i[\chi_S] = 1$. For $i \notin S$ the value does not change, so $\operatorname{Inf}_i[\chi_S] = 0$. Thus $\mathbf{I}[\chi_S] = k$. By @prop:infl-fourier the only coefficient is $\hat{\chi_S}(S) = 1$. So $\operatorname{Inf}_i = 1$ exactly when $i \in S$, and $\mathbf{I} = |S| \cdot 1 = k$.
:::

::: solution exr:infl-zero
$\operatorname{Inf}_i[f] = 2^{-n} \sum_x (D_i f(x))^2$ is a sum of squares, each with the weight $2^{-n} > 0$. If it is $0$, then $D_i f(x) = 0$ at each $x$, that is, $f(x^{i \to 1}) = f(x^{i \to -1})$. The converse is clear. On a product space with a general measure, only "almost everywhere" remains, as part 1 of @prop:infl-product says.
:::

::: solution exr:infl-majority-seven
Voter $1$ decides exactly when the other six split three against three. This happens in $\binom{6}{3} = 20$ of the $64$ profiles, so $\operatorname{Inf}_1[\mathrm{Maj}_7] = \frac{20}{64} = \frac{5}{16}$. By symmetry all seven influences are equal, and $\mathbf{I}[\mathrm{Maj}_7] = \frac{35}{16} = 2.1875$. The bounds of part 3 of @thm:infl-majority are $\sqrt{3.5} \approx 1.871$ and $\sqrt{7} \approx 2.646$, and $\sqrt{14 / \pi} \approx 2.111$. The quotient $2.1875 / 2.111 \approx 1.036$ is in the table of @sec:infl-majority.
:::

::: solution exr:infl-subcube
$A$ has $2^{n-k}$ points. Each point has $n - k$ neighbours in $A$, by a change of a free coordinate, and $k$ neighbours outside, by a change of a fixed coordinate. So $e(A) = \frac{1}{2}(n - k) 2^{n-k}$ and $|\partial A| = k 2^{n-k}$. Then $2 e(A) + |\partial A| = n 2^{n-k} = n |A|$, as in @eq:infl-degree-count.

Let $i$ be a free coordinate. Then $x$ and $x^{\oplus i}$ are both in $A$ or both outside, so $\operatorname{Inf}_i[f] = 0$. Let $i$ be fixed. Then $f(x) \ne f(x^{\oplus i})$ exactly when one of $x$, $x^{\oplus i}$ is in $A$, that is, when $x$ agrees with the fixed values on the other $k - 1$ fixed coordinates. So $\operatorname{Inf}_i[f] = 2^{1-k}$, and $\mathbf{I}[f] = k 2^{1-k}$. This is $2 |\partial A| / 2^n$, and it is $2 \alpha \log_2 (1/\alpha)$ for $\alpha = 2^{-k}$.
:::

::: solution exr:infl-random
Fix $x$ and $i$. The values $f(x)$ and $f(x^{\oplus i})$ are independent and uniform, so they differ with probability $\frac{1}{2}$. The mean of $\operatorname{Inf}_i[f] = 2^{-n} \sum_x 1[f(x) \ne f(x^{\oplus i})]$ is $\frac{1}{2}$, and the mean of $\mathbf{I}[f]$ is $\frac{n}{2}$.

By coefficients, $\hat{f}(S) = 2^{-n} \sum_x f(x) \chi_S(x)$. In the mean of the square, the terms with $x \ne y$ vanish, since $\mathbb{E}[f(x) f(y)] = 0$. So the mean of $\hat{f}(S)^2$ is $2^{-2n} \cdot 2^n = 2^{-n}$ for each $S$. By @prop:infl-fourier the mean of $\mathbf{I}[f]$ is $2^{-n} \sum_S |S| = 2^{-n} \cdot n 2^{n-1} = \frac{n}{2}$. For $n = 2$ the mean over all $16$ functions is $1$.
:::

::: solution exr:infl-level-one
By @thm:wcub-parseval, $\sum_S \hat{f}(S)^2 = \mathbb{E}[f^2] = 1$ for Boolean $f$. The sum over the sets $\{i\}$ is a part of it, so it is at most $1$.

For an increasing Boolean $f$, @prop:infl-monotone gives $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$, so $\sum_i \operatorname{Inf}_i[f]^2 \le 1$. If $m$ coordinates have an influence of at least $t$, then $m t^2 \le 1$, so $m \le 1 / t^2$. By the inequality of Cauchy and Schwarz for $n$ numbers, $\mathbf{I}[f] = \sum_i \operatorname{Inf}_i[f] \le \sqrt{n} \big( \sum_i \operatorname{Inf}_i[f]^2 \big)^{1/2} \le \sqrt{n}$. This bound agrees with the upper bound in part 3 of @thm:infl-majority. By the limit there, the majority reaches about $\sqrt{2 / \pi} \approx 0.80$ of it for large $n$.
:::

::: solution exr:infl-balanced-search

1. A balanced function is the set of the $2^{n-1}$ points where it is $-1$. The program `BalancedMinMax` of examples/D9/influence runs through all $\binom{16}{8} = 12870$ such sets for $n = 4$, and all $\binom{32}{16} = 601080390$ for $n = 5$. For each set it counts, for each coordinate, the points where it is a pivotal coordinate with bit operations. The test `TestBalancedMinMax` checks the results, which are in the table below.
2. A symmetric $f$ is $-1$ on the points with $j$ coordinates $-1$ for $j$ in a set $K \subseteq \{0, \dots, n\}$. It is balanced when $\sum_{j \in K} \binom{n}{j} = 2^{n-1}$. For $n = 4$ only $K = \{1, 3\}$ and $K = \{0, 2, 4\}$ work, the parity and its negation, with $\operatorname{MaxInf} = 1$. For $n = 5$ there are eight sets $K$. The best are $\{3, 4, 5\}$ and $\{0, 1, 2\}$, which give $\mathrm{Maj}_5$ and $-\mathrm{Maj}_5$ with $\frac{3}{8}$, the smallest value of part 1. The others give $\frac{1}{2}$, $\frac{7}{8}$ or $1$. So on $4$ bits the symmetric functions are far from the best, and on $5$ bits the majority is among the best.

| $n$ | balanced functions | smallest $\operatorname{MaxInf}$ | functions that reach it | $\frac{1}{n}$ |
| --- | --- | --- | --- | --- |
| $1$ | $2$ | $1$ | $2$ | $1$ |
| $2$ | $6$ | $1$ | $6$ | $0.5$ |
| $3$ | $70$ | $\frac{1}{2}$ | $32$ | $0.333$ |
| $4$ | $12870$ | $\frac{1}{2}$ | $2840$ | $0.25$ |
| $5$ | $601080390$ | $\frac{3}{8}$ | $103296$ | $0.2$ |

On $4$ bits, $\mathrm{Maj}_3(x_1, x_2, x_3)$ reaches $\frac{1}{2}$. On $5$ bits, $\mathrm{Maj}_5$ reaches $\frac{3}{8}$. The bound $\frac{1}{n}$ of Poincaré is not reached for $n \ge 2$.
:::

::: solution exr:infl-poincare-equality
For $f = x_1$: $\operatorname{Var}(f) = 1$, and $\operatorname{Inf}_1[f] = 1$ is the only nonzero influence. For $f = (x_1 + x_2)/\sqrt{2}$: $\operatorname{Var}(f) = \frac{1}{2} + \frac{1}{2} = 1$, and $D_1 f = D_2 f = \frac{1}{\sqrt{2}}$, so $\mathbf{I}[f] = \frac{1}{2} + \frac{1}{2} = 1$. Both have degree $1$, as the case of equality in @thm:infl-poincare says.

A Boolean $f$ with equality has degree at most $1$. By part 1 of @exr:infl-mean-zero it is a constant, $x_i$ or $-x_i$, and all of these give equality: $0 = 0$ or $1 = 1$.
:::

::: solution exr:infl-symmetric-threshold

1. Let $\sigma$ be the transposition of $i$ and $j$, and $y = x^{\sigma}$ with $y_k = x_{\sigma(k)}$. The map $x \mapsto y$ is a bijection, and $(x^{\oplus j})^{\sigma} = y^{\oplus i}$. So $f(x) \ne f(x^{\oplus j})$ exactly when $f(y) \ne f(y^{\oplus i})$. With $y$ uniform, $\operatorname{Inf}_j[f] = \operatorname{Inf}_i[f]$.
2. A symmetric $f$ is $f(x) = g(k(x))$, where $k(x)$ is the number of coordinates $-1$, since two points with the same $k$ differ by a permutation. Let $j < j'$. Take $x$ with $-1$ in the first $j$ places and $y$ with $-1$ in the first $j'$ places. Then $y \le x$, so $g(j') = f(y) \le f(x) = g(j)$. So $g$ decreases. A function with values $\pm 1$ that decreases on $\{0, \dots, n\}$ is $-1$ exactly from some $t$ on, with $t = n + 1$ when it is never $-1$.
3. The coordinate $i$ is a pivotal coordinate for $T_t$ exactly when exactly $t - 1$ of the other $n - 1$ coordinates are $-1$. Then $x_i = -1$ gives $t$ and the value $-1$, and $x_i = 1$ gives $t - 1$ and the value $1$. So $\operatorname{Inf}_i[T_t] = \binom{n-1}{t-1} / 2^{n-1}$, with $\binom{n-1}{-1} = \binom{n-1}{n} = 0$. The binomial coefficient is largest for $t - 1 = \lfloor (n-1)/2 \rfloor$ or $\lceil (n-1)/2 \rceil$. For odd $n$ this is $t = \frac{n+1}{2}$, the majority. For $n = 5$ the influences of $T_1, \dots, T_5$ are $\frac{1}{16}, \frac{1}{4}, \frac{3}{8}, \frac{1}{4}, \frac{1}{16}$.
:::

::: solution exr:infl-recursive-majority
Each $R_h$ is odd, $R_h(-x) = -R_h(x)$, by induction, since $\mathrm{Maj}_3$ is odd. Since $x \mapsto -x$ maps the uniform point to a uniform point, each copy of $R_{h-1}$ is $1$ or $-1$ with probability $\frac{1}{2}$.

Let $x_1$ be in the first block. A change of $x_1$ changes $R_h$ exactly when it changes the first copy of $R_{h-1}$ and the other two copies disagree. The two events depend on disjoint blocks of bits, so they are independent. The second has probability $\frac{1}{2}$. By induction, $\operatorname{Inf}_1[R_h] = \frac{1}{2} \operatorname{Inf}_1[R_{h-1}] = 2^{-h}$, with $\operatorname{Inf}_1[R_0] = 1$. The same holds for each coordinate, by the same argument in its block. So $\mathbf{I}[R_h] = 3^h 2^{-h} = (3/2)^h = n^{\log_3 (3/2)} \approx n^{0.369}$. For $h = 2$ this is $\frac{9}{4}$, the number of @sec:infl-opening. It grows much more slowly than $\mathbf{I}[\mathrm{Maj}_n] \approx 0.8 \sqrt{n}$.
:::

::: solution exr:infl-entropy

1. By the chain rule, $H(X) = \sum_i H(X_i \mid X_1, \dots, X_{i-1})$. The list $X_{-i}$ contains $X_1, \dots, X_{i-1}$, so $H(X_i \mid X_{-i}) \le H(X_i \mid X_1, \dots, X_{i-1})$. Add over $i$.
2. Fix a value $z$ of $X_{-i}$ with positive probability. The points of $A$ with $X_{-i} = z$ are one point or the two ends of an edge of direction $i$. Given $X_{-i} = z$, the law of $X_i$ is uniform on one or two values, so its entropy is $0$ or $1$. It is $1$ exactly when the point $X$ and the point $X^{\oplus i}$ are both in $A$. So $H(X_i \mid X_{-i}) = \Pr[X^{\oplus i} \in A]$.
3. The number of $x \in A$ with $x^{\oplus i} \in A$ is twice the number of edges of direction $i$ inside $A$. So $\sum_i \Pr[X^{\oplus i} \in A] = 2 e(A) / |A|$. Part 1 gives $2 e(A) / |A| \le \log_2 |A|$.
:::

::: solution exr:infl-transitive

1. Put $y = x^{\sigma}$, a uniform point. Then $(x^{\oplus \sigma(i)})^{\sigma} = y^{\oplus i}$, since the coordinate $\sigma(i)$ of $x$ is the coordinate $i$ of $y$. So $f(x) \ne f(x^{\oplus \sigma(i)})$ exactly when $f(y) \ne f(y^{\oplus i})$, and $\operatorname{Inf}_{\sigma(i)}[f] = \operatorname{Inf}_i[f]$.
2. By part 1 all influences are equal, so $\operatorname{Inf}_i[f] = \mathbf{I}[f] / n \ge \operatorname{Var}(f) / n$ for every $i$, by @thm:infl-poincare.
3. A permutation of the members inside one tribe is a symmetry, and so is a permutation that moves the tribes as blocks. To map $i \in T_c$ to $j \in T_d$, first exchange the tribes $T_c$ and $T_d$ as blocks, and then move the image of $i$ to $j$ inside $T_d$.
:::

::: solution exr:infl-mean-zero

1. Let $f = a_0 + \sum_i a_i x_i$ be Boolean. Then $f(x) - f(x^{\oplus i}) = 2 a_i x_i$, which is $0$ or $\pm 2$, so $a_i \in \{-1, 0, 1\}$. By @thm:wcub-parseval, $a_0^2 + \sum_i a_i^2 = 1$. If some $a_i = \pm 1$, all other coefficients are $0$ and $f = \pm x_i$. Otherwise $f = a_0 = \pm 1$.
2. $\operatorname{Var}(f) = 1 - \mathbb{E}[f]^2 = 1$, so $\mathbf{I}[f] \ge 1$ by @thm:infl-poincare. If $\mathbf{I}[f] = 1$, the case of equality gives degree at most $1$. By part 1, $f$ is $\pm x_i$, since a constant has mean $\pm 1$. Conversely $\mathbf{I}[\pm x_i] = 1$. A search over the $70$ balanced functions on $3$ bits finds exactly $6$ with $\mathbf{I} = 1$: $\pm x_1$, $\pm x_2$, $\pm x_3$.
:::

::: solution exr:infl-subcube-equality
The proof follows the induction of @thm:infl-edge-isoperimetry. By @eq:infl-degree-count, $|\partial A| = 2^k(n - k)$ is the same as $2 e(A) = a \log_2 a$. We prove by induction on $n$: if $a = 2^k$ and $2 e(A) = a \log_2 a$, then $A$ is a subcube. For $n = 1$ every nonempty set is a subcube. For $k = 0$, a single point is a subcube.

1. The proof gives the chain $2 e(A) \le 2 e(A_1) + 2 e(A_{-1}) + 2 a_{-1} \le a_1 \log_2 a_1 + a_{-1} \log_2 a_{-1} + 2 a_{-1} \le a \log_2 a$. If the ends are equal, each step is an equality. In the first step, the edges of the third kind number $a_{-1}$ exactly, so each point of $A_{-1}$ has its copy in $A_1$, that is, $A_{-1} \subseteq A_1$. The second step is a sum of two inequalities of the theorem, so both are equalities. The last step is $a_1 g(t) \ge 0$ with $t = a_{-1} / a_1$, so $g(t) = 0$ if $a_{-1} > 0$.
2. $g$ is continuous on $[0, 1]$ with $g(0) = g(1) = 0$ and $g'' < 0$ on $(0, 1)$. For $0 < t < 1$ write $t = (1 - t) \cdot 0 + t \cdot 1$. Strict concavity gives $g(t) > (1 - t) g(0) + t g(1) = 0$. So $t = 0$ or $t = 1$.
3. If $a_{-1} = 0$, then $A = A_1 \times \{1\}$ and $a_1 = 2^k$ with equality for $A_1$ in dimension $n - 1$. By induction $A_1$ is a subcube, and so is $A$: fix also $x_n = 1$. If $a_{-1} = a_1 = 2^{k-1}$, then $A_{-1} \subseteq A_1$ with the same size gives $A_{-1} = A_1$. By induction $A_1$ is a subcube $C$ of dimension $k - 1$, and $A = C \times \{-1, 1\}$ is a subcube of dimension $k$: $x_n$ is free.

The step "we may assume $a_1 \ge a_{-1}$" changes $A$ by the symmetry $x_n \mapsto -x_n$, which maps subcubes to subcubes. A full search in dimension $4$ agrees: the smallest boundary of a set with $2$, $4$ or $8$ points is reached by $32$, $24$ and $8$ sets, the numbers of subcubes of these sizes.
:::

::: solution exr:infl-lean-majority
The set `Bool × Bool × Bool` has $8$ elements, and the condition is decidable. So `decide` evaluates the filter and its size. The four inputs are those with `p.2.1 ≠ p.2.2`.

```lean
import Mathlib.Tactic

def maj3 (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)

example : (Finset.univ.filter
    (fun p : Bool × Bool × Bool => maj3 p.1 p.2.1 p.2.2 ≠ maj3 (!p.1) p.2.1 p.2.2)).card = 4 := by
  decide
```
:::
