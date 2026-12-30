---
title: The lemma of Johnson and Lindenstrauss
---

The model of computation is the word RAM of D12 with a fair coin at unit cost (@def:mcut-random-ram). In this section and in @sec:dimr-minhash we also allow a standard normal number at unit cost; P1 Chapter 13 makes one from two uniform numbers by the transform of Box and Muller (@thm:box-muller). The lemma of Johnson and Lindenstrauss says this: for $0 < \varepsilon < 1$ and $n$ points of $\mathbb{R}^d$, some linear map into $\mathbb{R}^k$ with $k = O(\log n/\varepsilon^2)$ changes every squared distance among the points by a factor in $[1 - \varepsilon, 1 + \varepsilon]$. The volume C5 Data Analysis proves it in its chapter on random projections, and the volume P8 High-Dimensional Probability in its chapter on concentration on the sphere and in Gauss space. We prove it with moment generating functions, as Dasgupta and Gupta do [@dasgupta2003].

Let $G$ be a $k \times d$ matrix of independent $\mathcal{N}(0, 1)$ entries, and let $f(x) = \frac{1}{\sqrt k} G x$. Fix $x \ne 0$. The coordinate $i$ of $Gx$ is $\langle g_i, x \rangle$, where $g_i$ is the row $i$ of $G$. The $kd$ entries of $G$ form a vector $W$ with independent standard normal coordinates, and $Gx = AW$ for a $k \times kd$ matrix $A$. The row $i$ of $A$ holds the entries of $x$ at the places of the row $i$ of $G$, and zeros elsewhere. Two rows of $A$ have no nonzero place in common, so $AA^{\mathsf T} = \lVert x \rVert^2 I_k$, and by part 1 of @prop:lind-gaussian-linear, $Gx \sim \mathcal{N}(0, \lVert x \rVert^2 I_k)$. By @prop:lind-uncorrelated-independent the $k$ coordinates are independent, each with the law $\mathcal{N}(0, \lVert x \rVert^2)$. By @thm:normal-affine, $Z_i = \langle g_i, x \rangle/\lVert x \rVert$ is standard normal, and
$$ \lVert f(x) \rVert^2 = \frac{\lVert x \rVert^2}{k} \, Y , \qquad Y
    = Z_1^2 + \dots + Z_k^2 . $$ {#eq:dimr-length}
Since $\mathbb{E}[Y] = k$, we get $\mathbb{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$. This is where the factor $1/\sqrt k$ is used: without it the squared length would grow by the factor $k$ on average.

The law of $Y$ is $\chi^2(k)$ (@def:cl-chi-squared), but we need only its moment generating function. For $s < \frac12$, the function $e^{s z^2} e^{-z^2/2}/\sqrt{2\pi}$ is $(1 - 2s)^{-1/2}$ times the density of $\mathcal{N}(0, 1/(1 - 2s))$, so
$$ \mathbb{E}\bigl[e^{s Z^2}\bigr] = (1 - 2s)^{-1/2} ,
    \qquad \mathbb{E}\bigl[e^{s Y}\bigr]
    = (1 - 2s)^{-k/2} , $$ {#eq:dimr-mgf}
where the second formula follows from @thm:mgf-sum-independent.

::: lemma lem:dimr-chi-square (Tails of a chi-squared sum) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $Y = Z_1^2 + \dots + Z_k^2$ with independent standard normal $Z_i$, let $0 < \varepsilon < 1$, and let $D = \varepsilon^2/2 - \varepsilon^3/3$. Then
$$ \begin{aligned} \mathbb{P}\bigl(Y \ge (1 + \varepsilon)k\bigr)
    &\le \bigl((1 + \varepsilon) e^{-\varepsilon}\bigr)^{k/2}
    \le e^{-kD/2} , \\ \mathbb{P}\bigl(Y \le (1 - \varepsilon)k\bigr)
    &\le \bigl((1 - \varepsilon) e^{\varepsilon}\bigr)^{k/2}
    \le e^{-k\varepsilon^2/4} . \end{aligned} $$
:::

::: proof
Let $0 < s < \frac12$. By @thm:markov-inequality applied to $e^{sY}$ and by @eq:dimr-mgf,
$$ \mathbb{P}\bigl(Y \ge (1 + \varepsilon)k\bigr)
    \le \frac{\mathbb{E}[e^{sY}]}{e^{s(1 + \varepsilon)k}}
    = \Bigl( \frac{e^{-2s(1 + \varepsilon)}}{1 - 2s} \Bigr)^{k/2} . $$
Choose $s = \varepsilon/(2(1 + \varepsilon))$. Then $1 - 2s = 1/(1 + \varepsilon)$ and $2s(1 + \varepsilon) = \varepsilon$, which gives the first bound. For the second, let $h(\varepsilon) = \varepsilon - \varepsilon^2/2 + \varepsilon^3/3 - \ln(1 + \varepsilon)$. Then $h(0) = 0$ and $h'(\varepsilon) = 1 - \varepsilon + \varepsilon^2 - 1/(1 + \varepsilon) = \varepsilon^3/(1 + \varepsilon) \ge 0$. So $\ln(1 + \varepsilon) - \varepsilon \le -D$, and the bound is at most $e^{-kD/2}$.

For the lower tail, let $s > 0$. By Markov for $e^{-sY}$ and by @eq:dimr-mgf at $-s$,
$$ \mathbb{P}\bigl(Y \le (1 - \varepsilon)k\bigr)
    \le \mathbb{E}[e^{-sY}] \, e^{s(1 - \varepsilon)k}
    = \Bigl( \frac{e^{2s(1 - \varepsilon)}}{1 + 2s} \Bigr)^{k/2} . $$
Choose $s = \varepsilon/(2(1 - \varepsilon))$. Then $1 + 2s = 1/(1 - \varepsilon)$ and $2s(1 - \varepsilon) = \varepsilon$. For the last bound, $u(\varepsilon) = -\varepsilon - \varepsilon^2/2 - \ln(1 - \varepsilon)$ has $u(0) = 0$ and $u'(\varepsilon) = \varepsilon^2/(1 - \varepsilon) \ge 0$. So $\ln(1 - \varepsilon) + \varepsilon \le -\varepsilon^2/2$.
:::

Since $\varepsilon^2/2 \ge D$, both tails are at most $e^{-kD/2}$. @fig:dimr-chi-square compares the bounds with the exact tails for $k = 100$. For even $k$, integration by parts $k/2 - 1$ times in the density of @def:cl-chi-squared gives $\mathbb{P}(Y \ge y) = e^{-y/2} \sum_{j < k/2} (y/2)^j/j!$. For $\varepsilon = \frac12$ the exact upper tail $\mathbb{P}(Y \ge 150)$ is $9.039 \cdot 10^{-4}$, the bound $((3/2)e^{-1/2})^{50}$ is $8.855 \cdot 10^{-3}$, and $e^{-50D} = e^{-50/12} = 0.0155$. The lower tail $\mathbb{P}(Y \le 50)$ is $6.953 \cdot 10^{-6}$, against the bound $6.395 \cdot 10^{-5}$.

::: figure fig:dimr-chi-square {fig=d15-dimr-chi-square width=0.85}
The tails of $Y \sim \chi^2(100)$ on a logarithmic scale. Solid: the exact $\mathbb{P}(Y \ge (1 + \varepsilon)100)$ and $\mathbb{P}(Y \le (1 - \varepsilon)100)$. Dashed: the bounds $((1 \pm \varepsilon)e^{\mp\varepsilon})^{50}$ of @lem:dimr-chi-square. Dotted: $e^{-50D}$.
:::

::: theorem thm:dimr-jl (The lemma of Johnson and Lindenstrauss) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $0 < \varepsilon < 1$, $D = \varepsilon^2/2 - \varepsilon^3/3$, and let $x_1, \dots, x_n$ be $n \ge 2$ points of $\mathbb{R}^d$. Let $f(x) = Gx/\sqrt k$ with $G$ as above. Consider the event that for all $i$ and $j$
$$ (1 - \varepsilon) \lVert x_i - x_j \rVert^2
    \le \lVert f(x_i) - f(x_j) \rVert^2
    \le (1 + \varepsilon) \lVert x_i - x_j \rVert^2 . $$ {#eq:dimr-jl}

1. If $k \ge 4 \ln n/D$, then @eq:dimr-jl holds with probability at least $1/n$.
2. If $k \ge 6 \ln n/D$, then @eq:dimr-jl holds with probability at least $1 - 1/n$.

So for $k \ge 4 \ln n/D$ some linear map $f : \mathbb{R}^d \to \mathbb{R}^k$ satisfies @eq:dimr-jl.
:::

Part 1 promises the probability $1/n$, not $1 - 1/n$. This is the form of Dasgupta and Gupta, who repeat the draw $O(n)$ times to find a good map [@dasgupta2003]. To find a good map, draw $G$, check all $\binom{n}{2}$ pairs, and draw again until all pairs pass. This is a Las Vegas algorithm. By part 1 each draw passes with a probability $p \ge 1/n$, so the number of draws is geometric with the mean $1/p \le n$ (@prop:dl-geometric-mean-variance). Part 2 is the form of Achlioptas, with his parameter $\beta = 1$ [@achlioptas2003]. The proof has four steps.

1. For one vector $v$, $\lVert f(v) \rVert^2/\lVert v \rVert^2 = Y/k$ by @eq:dimr-length; the factor $1/\sqrt k$ makes its mean $1$.
2. @lem:dimr-chi-square bounds the chance that $Y/k$ leaves $[1 - \varepsilon, 1 + \varepsilon]$.
3. The map $f$ is linear, so $f(x_i) - f(x_j) = f(x_i - x_j)$, and each pair is one vector.
4. The union bound over the $\binom{n}{2}$ pairs finishes the proof.

::: proof
Fix $i < j$ with $x_i \ne x_j$; for $x_i = x_j$ there is nothing to prove. Let $v = x_i - x_j$. By linearity $f(x_i) - f(x_j) = f(v)$, and by @eq:dimr-length, $\lVert f(v) \rVert^2 = \lVert v \rVert^2 Y/k$. The pair fails exactly when $Y < (1 - \varepsilon)k$ or $Y > (1 + \varepsilon)k$. By @lem:dimr-chi-square and $\varepsilon^2/4 \ge D/2$, this has probability at most $2e^{-kD/2}$.

If $k \ge 4 \ln n/D$, then $2e^{-kD/2} \le 2e^{-2 \ln n} = 2/n^2$. By @thm:union-bound over the $\binom{n}{2}$ pairs, some pair fails with probability at most $\frac{n(n-1)}{2} \cdot \frac{2}{n^2} = 1 - \frac{1}{n}$. If $k \ge 6 \ln n/D$, then each pair fails with probability at most $2/n^3$, and some pair fails with probability at most $(n - 1)/n^2 < 1/n$. In both cases @eq:dimr-jl holds with positive probability, so some matrix $G$ gives a map with @eq:dimr-jl.
:::

Distances change less than squared distances: $\sqrt{1 + \varepsilon} \le 1 + \varepsilon$ and $\sqrt{1 - \varepsilon} \ge 1 - \varepsilon$. So @eq:dimr-jl keeps each distance within the factors $1 \pm \varepsilon$ as well. The number $k$ does not depend on $d$. Computing $f(x)$ costs $kd$ multiplications, or $k$ times the number of nonzero coordinates of $x$.

::: example ex:dimr-ten-points (Ten points in dimension 1000)
Draw $10$ sets of $50$ elements of $\{0, \dots, 999\}$ with the seed $(2026, 10)$, and a Gaussian matrix with $k = 50$ rows with the seed $(2026, 1050)$. The table gives the change of the distance of each point and the next one, the last point with the first.

| Pair | Change | Pair | Change |
| --- | --- | --- | --- |
| 1, 2 | $+6.99\%$ | 6, 7 | $-2.06\%$ |
| 2, 3 | $-3.33\%$ | 7, 8 | $-11.53\%$ |
| 3, 4 | $+9.61\%$ | 8, 9 | $+3.19\%$ |
| 4, 5 | $+1.54\%$ | 9, 10 | $-2.35\%$ |
| 5, 6 | $+6.58\%$ | 10, 1 | $+3.29\%$ |

Of all $45$ pairs, $40$ change by less than $10\%$ and all by less than $20\%$; the largest change is $19.56\%$. @thm:dimr-jl promises nothing here. Since $D < 1/6$ for every $\varepsilon < 1$, part 1 needs $k > 24 \ln 10 = 55.26$. The theorem must hold for every set of points, and so it asks for more rows than a given set may need.
:::

::: check chk:dimr-jl

1. For $n = 2$, what does part 1 of @thm:dimr-jl promise?
2. Where does the proof use that $f$ is linear?
:::
