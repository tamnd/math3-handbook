---
title: Exercises
---

::: exercise exr:hkk-triangle {level=1}
Show that an equilateral triangle of height $1$ has the area $\frac{1}{\sqrt3}$, and that a unit needle can turn in it until its ends have changed places.
:::

::: exercise exr:hkk-three-steps {level=1}
Construct the tree for $k = 3$ and $\alpha = \frac34$. Compute the bound @eq:hkk-perron and the sum of the areas of the last heart and of all ears. Which part of the length of the base does the last thin triangle move? The exact area is $0.407 \, |T|$. Why is it less than the sum?
:::

::: exercise exr:hkk-crossing {level=1}
Two strips of width $\delta$ in the plane cross at an angle $\theta \in (0, \frac\pi2]$. Compute the area of their common part.
:::

::: exercise exr:hkk-product {level=1}
Let $B$ be a Besicovitch set in $\mathbb{R}^2$ and $n \ge 3$. Show that $B \times [0, 1]^{n-2}$ is a Besicovitch set in $\mathbb{R}^n$.
:::

::: exercise exr:hkk-deltoid {level=2}
1. Compute the area of the region inside the deltoid of @ex:hkk-deltoid with the integral $\frac12 \int_0^{2\pi} \operatorname{Im}(\bar z z') \, d\theta$.
2. Show that the deltoid is a simple closed curve, and that all the unit segments of the example are in the closed region inside it. Hint: consider all points $\frac14(u_1 + u_2 + u_3)$ with $|u_i| = 1$ and $u_1 u_2 u_3 = 1$.
:::

::: exercise exr:hkk-best-ratio {level=2 source=schoenberg1962}
1. Show that $\alpha^{2k} + 2(1 - \alpha)$ is least for $\alpha_k = k^{-1/(2k-1)}$, and that the least value divided by $\frac{\log k}{k}$ tends to $1$.
2. Now let step $i$ have its own ratio $\alpha_i$. Show that the last heart and all ears together have the area $\big( P_k^2 + 2 \sum_{i=1}^k (P_{i-1} - P_i)^2 \big) |T|$ with $P_i = \alpha_1 \cdots \alpha_i$.
3. Show that the least value of this factor is $\frac{2}{k+2}$. Which ratios give it?
:::

::: exercise exr:hkk-pal {level=2}
1. How far does the needle slide along the crossing line in a join of Pál with the area $0.01$ between lines of distance $1$?
2. Let a unit needle move continuously in a set $K$ of measure $0$. Show that its direction does not change.
:::

::: exercise exr:hkk-kakeya-l1 {level=2}
1. Show that $\lVert K_\delta f \rVert_\infty \le \lVert f \rVert_\infty$ and $\lVert K_\delta f \rVert_{L^1(S^{n-1})} \le C \delta^{-(n-1)} \lVert f \rVert_1$.
2. Show that the power of $\delta$ in the second bound cannot be better.
:::

::: exercise exr:hkk-lower {level=2}
For $0 < \delta \le \frac14$ let $f(x) = \min(\frac1\delta, \frac{1}{|x|})$ for $|x| \le 1$ in the plane, and $f = 0$ elsewhere. Compute $\lVert f \rVert_2$ and find a lower bound for $K_\delta f$. Deduce that the power $\frac12$ of the logarithm in @thm:hkk-cordoba cannot be smaller.
:::

::: exercise exr:hkk-dimension {level=3}
Prove @lem:hkk-dimension.
:::

::: exercise exr:hkk-slices {level=3}
Prove @lem:hkk-slices. Test $m$ with the functions $\varepsilon^{1/p} f(x') e^{-(\varepsilon x_n)^2/p}$ and $\varepsilon^{1/p'} g(x') e^{-(\varepsilon x_n)^2/p'}$.
:::

::: exercise exr:hkk-tubes {level=3}
1. In the plane let $T_1, \dots, T_N$ be tubes of width $\delta \le \frac12$ whose directions have distances of at least $\delta$. Show that $\big| \bigcup T_j \big| \ge \frac{c N \delta}{\log(1/\delta)}$.
2. Cut a triangle $T$ into $2^k$ thin triangles as in @thm:hkk-perron. Show that any translates of them have a union of area at least $\frac ck |T|$.
:::

::: exercise exr:hkk-partial-sums {level=3}
For $f \in L^p(\mathbb{T}^2)$ let $S_N f$ be the partial sum of the Fourier series over $|k| \le N$. Let $1 \le p < \infty$ and $p \ne 2$. Show that there is a function $f \in L^p(\mathbb{T}^2)$ for which $S_N f$ does not converge in $L^p$.
:::

::: exercise exr:hkk-box {level=3}
Prove @prop:hkk-restriction-kakeya.
:::

::: exercise exr:hkk-wolff {level=4 source=wolff1995}
Let $T_1, \dots, T_N$ be tubes of width $\delta \le \frac12$ in $\mathbb{R}^3$ whose directions have distances of at least $\delta$, and let $N \ge c_0 \delta^{-2}$. Let $\theta_{jk} \in [0, \frac\pi2]$ be the angle between the lines of $T_j$ and $T_k$. Suppose that for some $\theta_0 > 0$ at least half of the overlap comes from large angles:
$$ \sum_{\theta_{jk} \ge \theta_0} |T_j \cap T_k| \ge \frac12 \sum_{j, k} |T_j \cap T_k| . $$
Show that the union has a volume of at least $c \, \delta^{1/2} \, (\log \frac1\delta)^{-1/2}$, where $c$ depends on $c_0$ and $\theta_0$.
:::

::: exercise exr:hkk-finite-fields {level=4 source=dvir2009}
Let $F$ be a field with $q$ elements, and let $K \subseteq F^n$ contain a line in every direction: for each $b \in F^n$, $b \ne 0$, there is $a \in F^n$ with $a + tb \in K$ for all $t \in F$. Prove that
$$ |K| \ge \binom{q + n - 1}{n} \ge \frac{q^n}{n!} . $$
:::

::: exercise exr:hkk-search {level=2 compute=true}
Let $k = 6$. Start with six equal ratios $\alpha_6$ and change one ratio at a time, as long as the exact area of the tree falls. Compare the result with $\frac{2}{k+2}$ and the ratios with those of @exr:hkk-best-ratio. Then compute the area for $k = 3$ and the ratios $\frac23$, $\frac78$, $\frac23$. Is $\frac{2}{k+2}$ the least area?
:::

::: exercise exr:hkk-lean {level=2 lean=true}
Let $\alpha_k = 1 - \frac{\log k}{k}$. Prove in Lean that $\alpha_k^{2k} + 2(1 - \alpha_k) \to 0$ for $k \to \infty$.
:::

::: lean exr:hkk-lean
:::

## Talk about it

- Cut a triangle of paper into eight thin triangles and slide them as in @fig:hkk-step. Measure how small you can make the shadow of the pile.
- Explain to a friend why the disc of diameter $1$ is not the best region for the needle.
- Discuss: a square is a multiplier and a disc is not. Which property of the boundary decides this?
