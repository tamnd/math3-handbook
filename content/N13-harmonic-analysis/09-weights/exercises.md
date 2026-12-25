---
title: Exercises
---

::: exercise exr:hwt-two-values {level=1}
Let $w = a$ on $[0, \frac12)$ and $w = b$ on $[\frac12, 1]$ with $a, b > 0$. Compute the product of the means in @eq:hwt-ap for the interval $[0, 1]$, first for $p = 2$ and then for all $p > 1$.
:::

::: exercise exr:hwt-dual {level=1}
Show from the definition that $w \in A_p$ implies $w^{1 - p'} \in A_{p'}$. What is the characteristic of $w^{1-p'}$? Check your answer for $w = |x|$, $p = 3$ and the interval $[0, 1]$.
:::

::: exercise exr:hwt-constant {level=1}
Prove that $[w]_{A_2} \ge 1$ for each weight. Show that $[w]_{A_2} = 1$ only if $w$ is constant almost everywhere.
:::

::: exercise exr:hwt-dilation {level=1}
Let $w \in A_p$, $r > 0$ and $W(x) = w(rx)$. Find $[W]_{A_p}$.
:::

::: exercise exr:hwt-power {level=2}
Prove @prop:hwt-power. Show first that $|x|^{-b} \in A_1$ for $0 \le b < n$.
:::

::: exercise exr:hwt-nested {level=2}
Let $1 < p < q < \infty$. Prove that $[w]_{A_q} \le [w]_{A_p}$ for each weight $w$. So $A_p \subseteq A_q$. For which $q$ is $|x|^{1/2}$ on the line in $A_q$?
:::

::: exercise exr:hwt-doubling {level=2}
Let $w \in A_p$ with $1 \le p < \infty$. Prove that $w(rQ) \le r^{np} \, [w]_{A_p} \, w(Q)$ for each cube $Q$ and $r \ge 1$. Prove also that $w(\mathbb{R}^n) = \infty$.
:::

::: exercise exr:hwt-jump-general {level=2}
Let $w$ be the weight of @ex:hwt-jump with $t > 1$. Find $[w]_{A_1}$. Prove that $2^{-p} \, t \le [w]_{A_p} \le t$ for $1 < p < \infty$.
:::

::: exercise exr:hwt-small-power {level=2}
Let $w \in A_p$ with $1 < p < \infty$ and let $0 < s < 1$. Prove that $w^s \in A_p$ with $[w^s]_{A_p} \le [w]_{A_p}^s$.
:::

::: exercise exr:hwt-log {level=3}
Prove @prop:hwt-log.
:::

::: exercise exr:hwt-necessary {level=3}
Prove @prop:hwt-necessary. Use neighboring intervals $I$ and $J$ of the same length.
:::

::: exercise exr:hwt-riesz {level=3}
Let $w = |x|^a$ on $\mathbb{R}^n$ with $a = n(p - 1)$ and $1 < p < \infty$. Show that no Riesz transform satisfies $\lVert R_j f \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)}$ for all bounded $f$ with compact support.
:::

::: exercise exr:hwt-fefferman-stein {level=3}
Deduce @thm:hlp-fefferman-stein from @cor:hwt-vector.
:::

::: exercise exr:hwt-sharp-exponent {level=3}
Suppose that $\lVert Mf \rVert_{L^p(w)} \le C \, [w]_{A_p}^s \, \lVert f \rVert_{L^p(w)}$ on the line for all $w \in A_p$ and all $f$. Prove that $s \ge \frac{1}{p-1}$. For small $\delta > 0$ take $w = |x|^{(1 - \delta)(p-1)}$ and $f = |x|^{-1 + \delta} \, 1_{[0, 1]}$.
:::

::: exercise exr:hwt-rubio-de-francia {level=4 source=rubiodefrancia1984}
Let $2 < p < \infty$ and $s = (\frac p2)'$. Let $\mathcal{T}$ be a set of operators on $L^p(\mathbb{R}^n)$ with $|T(cf)| = |c| \, |Tf|$, and let $B > 0$.

1. Prove that the following are equivalent.
   - For all finite choices of $T_1, \dots, T_N \in \mathcal{T}$ and $f_1, \dots, f_N \in L^p$: $\ \big\lVert (\sum_j |T_j f_j|^2)^{1/2} \big\rVert_p \le B \, \big\lVert (\sum_j |f_j|^2)^{1/2} \big\rVert_p$.
   - For each $u \ge 0$ in $L^s$ there is $U \ge 0$ with $\lVert U \rVert_s \le \lVert u \rVert_s$ and $\int |Tf|^2 \, u \, dx \le B^2 \int |f|^2 \, U \, dx$ for all $T \in \mathcal{T}$ and $f \in L^p$.
2. Let these statements hold. Show that each $u \ge 0$ in $L^s$ has a majorant $W \ge u$ with $\lVert W \rVert_s \le 2 \lVert u \rVert_s$ and $\int |Tf|^2 \, W \, dx \le 2B^2 \int |f|^2 \, W \, dx$ for all $T \in \mathcal{T}$ and $f \in L^p$. What does this say for $\mathcal{T} = \{H\}$ on the line?
:::

::: exercise exr:hwt-a2-theorem {level=4 source=lerner2013}
1. Let $f \ge 0$ be bounded with compact support. Find a sparse family $\mathcal{S}$ of dyadic cubes with the constant $\frac12$ and $M_d f \le 2^{n+1} \mathcal{A}_{\mathcal{S}} f$.
2. Deduce @eq:hwt-a2-theorem from @eq:hwt-domination.
3. Show that the bound $\lVert Hf \rVert_{L^2(w)} \le C \, [w]_{A_2}^s \, \lVert f \rVert_{L^2(w)}$ for all $w \in A_2$ needs $s \ge 1$.
:::

::: exercise exr:hwt-compute-hilbert {level=2 compute=true}
The discrete Hilbert transform of a sequence $x$ is $\frac1\pi \sum_{j \ne i} \frac{x_j}{i - j}$, $i \in \mathbb{Z}$. Let $w_i = |i|^a$ for $i \ne 0$ and $w_0 = 1$. For the sequences on $-N, \dots, N$ compute lower bounds for its norm on $\ell^2$ with the weight $w$, for $a = 0, \pm 0.5, 0.8, 0.9$ and $N = 100, 200, 400$. Compare them with $\frac{1}{1 - a^2}$. Why do the numbers for $a = 0.9$ still grow with $N$?
:::

::: exercise exr:hwt-lean {level=2 lean=true}
Let $w_1, \dots, w_n > 0$ with $n \ge 1$. Prove in Lean that the product of the means of $w_i$ and of $\frac{1}{w_i}$ is at least $1$, and that it is $1$ if and only if all $w_i$ are equal.
:::

::: lean exr:hwt-lean
:::

## Talk about it

- Explain to a friend why the condition $A_2$ compares the mean of $w$ with the mean of $\frac1w$.
- Discuss: which proofs of this chapter use the reverse Hölder inequality, and which use only the condition $A_p$ in each cube?
- Project: take the daily amounts of rain in one year, plus a small constant. Compute the characteristic for $p = 2$. In which block of days is it reached?
