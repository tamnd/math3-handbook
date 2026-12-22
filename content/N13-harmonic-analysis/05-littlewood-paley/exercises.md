---
title: Exercises
---

::: exercise exr:hlp-three-frequencies {level=1}
Let $f(x) = \cos 2\pi x + \cos 6\pi x + \cos 16\pi x$ on $\mathbb{T}$, with the frequencies $1$, $3$ and $8$. Find all pieces $\Delta_j f$, $j \ge 0$, and the function $\sum_j |\Delta_j f|^2$.
:::

::: exercise exr:hlp-low-symbol {level=1}
Find the symbol of $\sum_{j < 3} \Delta_j$ on $\xi \ne 0$. Where is it $1$, and where is it $0$?
:::

::: exercise exr:hlp-khinchin-two {level=1}
Prove @eq:hlp-khinchin for $p = 2$ with $A_2 = B_2 = 1$, from the integrals of $r_i r_j$.
:::

::: exercise exr:hlp-dilation {level=1}
Let $f \in L^p(\mathbb{R}^n)$ and $f_2(x) = f(2x)$. Find the pieces of $f_2$ from the pieces of $f$, and find $S f_2$ from $Sf$.
:::

::: exercise exr:hlp-fourth-moment {level=2}
Let $a_1, \dots, a_N$ be real, $F = \sum_j a_j r_j$ and $\sigma^2 = \sum_j a_j^2$. Prove @eq:hlp-fourth-moment. Deduce that $\lVert F \rVert_1 \ge \frac{\sigma}{\sqrt3}$ from the norms with $p = 2$ and $p = 4$.
:::

::: exercise exr:hlp-marcinkiewicz-zygmund {level=2}
Prove @prop:hlp-marcinkiewicz-zygmund. Apply Khinchin's inequality at each point of the space, and integrate over the point and over $t$.
:::

::: exercise exr:hlp-dual-square {level=2}
Let $1 < p < \infty$, and suppose that we know only $\lVert Sf \rVert_p \le K \lVert f \rVert_p$ for all $f \in L^p(\mathbb{R}^n)$. Prove that $\lVert f \rVert_{p'} \le 3K \lVert Sf \rVert_{p'}$ for all $f \in L^2 \cap L^{p'}$.
:::

::: exercise exr:hlp-gradient {level=2}
Let $1 \le p \le \infty$, and let $f \in L^p(\mathbb{R}^n)$ have its frequencies in $|\xi| \le R$. Prove that $\lVert \nabla f \rVert_p \le C R \lVert f \rVert_p$. Prove for $\Delta_j f$ the inequality $\lVert \Delta_j f \rVert_p \le C 2^{-j} \lVert \nabla \Delta_j f \rVert_p$ in the other direction.
:::

::: exercise exr:hlp-sobolev-sup {level=2}
Let $s > \frac n2$ and $f \in H^s(\mathbb{R}^n)$. Prove with the pieces that $\lVert f \rVert_\infty \le C \lVert f \rVert_{H^s}$.
:::

::: exercise exr:hlp-fs-small-p {level=3}
Prove @eq:hlp-fs-weak, and then the case $1 < p < r$ of @thm:hlp-fefferman-stein. Follow the plan in the proof of the theorem.
:::

::: exercise exr:hlp-fs-one {level=3}
For the functions $f_j$ of @ex:hlp-many-intervals prove that $\sum_{j=1}^N Mf_j(x) \ge \frac12 \log N$ for all $x \in [0, 1)$. Deduce that @eq:hlp-fefferman-stein fails for $r = 1$ and every $p$.
:::

::: exercise exr:hlp-sharp-endpoint {level=3}
Let $f$ be a Schwartz function on $\mathbb{R}$ with $\hat f(1) \ne 0$. Show that $D_0 f \notin L^1(\mathbb{R})$. So the upper bound of @thm:hlp-sharp fails for $p = 1$. Show that there is a weak bound for the single operator $D_0$.
:::

::: exercise exr:hlp-weierstrass {level=3}
Let $0 < \gamma < 1$ and $W(x) = \sum_{j \ge 1} 2^{-j\gamma} \cos(2\pi 2^j x)$. Prove that $W \in C^{0,\gamma}$, and that $W \notin C^{0,\beta}$ for each $\beta > \gamma$. What does @thm:fwrk-nowhere add?
:::

::: exercise exr:hlp-riesz-products {level=3}
Let $(k_j)$ be a lacunary sequence, let $\sum_j |a_j|^2 < \infty$, and let the sum $f$ of $\sum_j a_j e_{k_j}$ be bounded. Prove that $\sum_j |a_j| < \infty$. Integrate $f$ against the products $\prod_j \big( 1 + \operatorname{Re}(\varepsilon_j e_{k_j}) \big)$ with $|\varepsilon_j| = 1$, first for a sequence with a large ratio.
:::

::: exercise exr:hlp-best-constant {level=4 source=haagerup1981}
Prove that $A_1 = \frac{1}{\sqrt2}$ is the best constant for $p = 1$ in @eq:hlp-khinchin, for real and for complex coefficients. Let $\varepsilon \in \{1, -1\}^N$ and $\varphi(\varepsilon) = |\sum_j a_j \varepsilon_j|$, and let $\varepsilon^i$ be $\varepsilon$ with the sign number $i$ changed. Show first that $\sum_i \varphi(\varepsilon^i) \ge (N - 2) \varphi(\varepsilon)$.
:::

::: exercise exr:hlp-arbitrary-intervals {level=4 source=rubiodefrancia1985}
Let $I_j = [j, j + 1)$ for $j \in \mathbb{Z}$.

1. Prove @eq:hlp-rubio for these intervals and $2 \le p < \infty$.
2. Show that @eq:hlp-rubio fails for these intervals and $1 < p < 2$.
:::

::: exercise exr:hlp-compute {level=2 compute=true}
Compute with @alg:hlp-pieces and @alg:hlp-exponent the exponents of the functions $|\sin \pi x|^{3/4}$, $|\sin \pi x|^{3/2}$ and $\sum_{j=1}^{15} 2^{-j/4} \cos(2\pi 2^j x)$, with the standard error of the fit. For which of the three does the exponent say more than the Hölder class?
:::

::: exercise exr:hlp-lean {level=2 lean=true}
Let $S(u)$ be the sum of $(u \pm a_1 \pm \dots \pm a_N)^4$ over all $2^N$ signs, for a list of rational numbers $a_j$. Prove in Lean by induction over the list that
$$ S(u) = 2^N \Big( u^4 + 6 u^2 \sigma^2 + 3 \sigma^4 - 2 \sum_{j=1}^N a_j^4 \Big) , \qquad \sigma^2 = \sum_{j=1}^N a_j^2 . $$
For $u = 0$ this is @eq:hlp-fourth-moment. Why does the induction need all $u$?
:::

## Talk about it

- Explain to a friend why $\lVert Sf \rVert_p$ does not change if we change the signs of some pieces, and why this says something about $f$.
- Discuss: which proofs of this chapter use the Hilbert space $\ell^2$ in an essential way, and which would work with $\ell^r$?
- Project: record a short sound, compute its pieces, and listen to each of them. Which pieces can you remove without a change that you hear?
