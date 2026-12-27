---
title: "Wiener chaos"
---

@thm:mrep-ito says that each $F \in L^2(\mathcal{F}_T)$ is $\mathbb{E} F + \int_0^T H \, dB$. The integrand $H_s$ is again a square-integrable variable, measurable for $\mathcal{F}_s$, so it has a representation of its own, and its integrand has one too. Unrolled, this writes $F$ as a sum of integrals over $n$ times, one for each $n$. This section builds these integrals directly, by products of increments over disjoint cells, and proves that they exhaust $L^2(\mathcal{F}_T)$.

Write $\langle f, g \rangle$ and $\lVert f \rVert$ for the inner product and the norm of $L^2([0, T]^n)$ with the Lebesgue measure. The symmetrization of $f$ is
$$ \tilde f (s_1, \dots, s_n) = \frac{1}{n!} \sum_{\pi} f(s_{\pi(1)}, \dots, s_{\pi(n)}) , $$
the sum over the permutations $\pi$ of $\{1, \dots, n\}$. It is an average of $n!$ maps that preserve the norm, so $\lVert \tilde f \rVert \le \lVert f \rVert$. For $f$ on $[0, T]$, $f^{\otimes n}(s_1, \dots, s_n) = f(s_1) \cdots f(s_n)$.

Let $0 = r_0 < r_1 < \dots < r_m = T$ be a partition of $[0, T]$, with the cells $A_k = (r_{k-1}, r_k]$, the increments $\Delta B_k = B_{r_k} - B_{r_{k-1}}$ and the mesh $\max_k \lvert A_k \rvert$. An elementary function of order $n$ is a function
$$ f = \sum_{k_1, \dots, k_n = 1}^m a_{k_1 \dots k_n} \mathbf{1}_{A_{k_1} \times \dots \times A_{k_n}} \quad \text{with } a_{k_1 \dots k_n} = 0 \text{ when two indices are equal}. $$ {#eq:mrep-elementary}
It vanishes on the cells that touch a diagonal $s_i = s_j$.

::: definition def:mrep-multiple-integral (Multiple Wiener-Itô integral)
For an elementary $f$ as in @eq:mrep-elementary, let
$$ I_n(f) = \sum_{k_1, \dots, k_n = 1}^m a_{k_1 \dots k_n} \Delta B_{k_1} \cdots \Delta B_{k_n} . $$
For $f \in L^2([0, T]^n)$, let $I_n(f)$ be the limit in $L^2(\mathbb{P})$ of $I_n(f_j)$ for elementary $f_j \to f$ in $L^2([0, T]^n)$. This is the **multiple Wiener-Itô integral** of $f$ of order $n$. Let $I_0(c) = c$ for constants. The chaos of order $n$ is $\mathcal{H}_n = \{ I_n(f) : f \in L^2([0, T]^n) \}$, and $\mathcal{H}_0$ is the space of constants.
:::

The definition needs four facts. First, $I_n(f)$ for an elementary $f$ does not depend on the partition. A refinement of the partition splits each off-diagonal cell into off-diagonal cells, and splits each $\Delta B_k$ into a sum of increments, so the product expands into the same value. Two partitions have a common refinement.

Second, $I_n(f) = I_n(\tilde f)$, since the product $\Delta B_{k_1} \cdots \Delta B_{k_n}$ does not change when the indices are permuted.

Third, the isometry. Let $f$ and $g$ be elementary of the orders $n$ and $n'$ on one partition, with the coefficients $a$ and $b$. For distinct $k_1, \dots, k_n$ and distinct $l_1, \dots, l_{n'}$, the mean of $\Delta B_{k_1} \cdots \Delta B_{k_n} \Delta B_{l_1} \cdots \Delta B_{l_{n'}}$ is a product over the cells of $\mathbb{E} \Delta B_k^e$ with $e \le 2$, by independence. A cell that occurs once gives the factor $0$, so the mean is $0$ unless the two sets of indices are equal, and then it is $\lvert A_{k_1} \rvert \cdots \lvert A_{k_n} \rvert$. So $\mathbb{E} I_n(f) I_{n'}(g) = 0$ for $n \ne n'$. For $n = n'$ and symmetric $f$ and $g$, each set of indices comes from $n!$ ordered tuples on each side, so
$$ \mathbb{E} I_n(f) I_n(g) = n! \sum_{k_1, \dots, k_n} a_{k_1 \dots k_n} b_{k_1 \dots k_n} \lvert A_{k_1} \rvert \cdots \lvert A_{k_n} \rvert = n! \langle f, g \rangle . $$
With the second fact, for all elementary $f$ and $g$,
$$ \mathbb{E} I_n(f) I_{n'}(g) = \delta_{n n'} \, n! \, \langle \tilde f, \tilde g \rangle , \qquad \mathbb{E} I_n(f)^2 = n! \, \lVert \tilde f \rVert^2 \le n! \, \lVert f \rVert^2 . $$ {#eq:mrep-chaos-isometry}

Fourth, the elementary functions are dense in $L^2([0, T]^n)$. Let $K$ be the closure of the step functions on the cells of the partitions $r_k = k T 2^{-j}$. The Borel sets $A \subseteq [0, T]^n$ with $\mathbf{1}_A \in K$ form a Dynkin system, by dominated convergence for increasing unions, and they contain the products of these dyadic intervals, a π-system that generates the Borel sets. By @thm:salg-pi-lambda every $\mathbf{1}_A$ lies in $K$, so $K = L^2([0, T]^n)$ by @thm:lsp-dense. A step function $g$ with $\lvert g \rvert \le c$ on the dyadic grid of level $j$ is also one on every finer level $j' \ge j$. There the cells with $k_i = k_{i'}$ for one pair $i < i'$ have the total measure $T^n 2^{-j'}$, so removing the cells that touch a diagonal changes $g$ by at most $c^2 \binom{n}{2} T^n 2^{-j'}$ in the squared norm. This tends to $0$.

By @eq:mrep-chaos-isometry, $I_n(f_j)$ is a Cauchy sequence when $f_j$ is, and two sequences with the same limit give the same limit. So $I_n(f)$ is well defined, and @eq:mrep-chaos-isometry and $I_n(f) = I_n(\tilde f)$ hold for all $f$ by continuity. Each $I_n(f)$ is measurable for $\mathcal{F}_T$, and it has mean $0$ for $n \ge 1$, being orthogonal to $\mathcal{H}_0$. On the symmetric functions, $I_n / \sqrt{n!}$ preserves the norm, so $\mathcal{H}_n$ is the image of a complete space under an isometry, a closed subspace of $L^2(\mathcal{F}_T)$. The chaoses of different orders are orthogonal.

The integrals of products $f^{\otimes n}$ are polynomials in a Gaussian variable. Recall the space-time polynomials $H_n(t, x)$ of @eq:itof-space-time. They solve @eq:itof-backward-heat, they have $H_n(0, x) = x^n$, and the $x$-derivative of the series gives $\partial_x H_n = n H_{n-1}$. The polynomial $\mathrm{He}_n(x) = H_n(1, x)$ is the Hermite polynomial of degree $n$, and $H_n(t, x) = t^{n/2} \mathrm{He}_n(x/\sqrt t)$ for $t > 0$, by the substitution $\theta \mapsto \theta/\sqrt t$ in @eq:itof-space-time.

::: proposition prop:mrep-hermite (Products are Hermite polynomials)
Let $f$ be a step function on $[0, T]$, let $X_t = \int_0^t f \, dB$ and $V_t = \int_0^t f(s)^2 \, ds$. For $n \ge 1$ and $t \in [0, T]$,
$$ I_n \big( (f \mathbf{1}_{[0, t]})^{\otimes n} \big) = H_n(V_t, X_t) = n \int_0^t H_{n-1}(V_s, X_s) \, f(s) \, dB_s . $$ {#eq:mrep-hermite}
In particular $I_n(\mathbf{1}_{[0, 1]^n}) = \mathrm{He}_n(B_1)$, and $\mathbb{E} \mathrm{He}_n(B_1) \mathrm{He}_{n'}(B_1) = \delta_{n n'} \, n!$.
:::

::: proof
The second equality. Let $f = a_j$ on $(s_{j-1}, s_j]$. There $V_s = V_{s_{j-1}} + a_j^2 (s - s_{j-1})$, so $u(s, x) = H_n(V_s, x)$ is a polynomial in $(s, x)$ with $\partial_s u = a_j^2 \partial_t H_n(V_s, x)$. The process $X$ is a continuous martingale with $\langle X \rangle_s = V_s$. On $[s_{j-1}, s_j]$, @cor:itof-time and the backward heat equation give
$$ H_n(V_s, X_s) - H_n(V_{s_{j-1}}, X_{s_{j-1}}) = \int_{s_{j-1}}^s n H_{n-1}(V_r, X_r) \, dX_r , $$
and $dX = f \, dB$ by @eq:itoi-associativity. Sum over $j$ and use $H_n(0, 0) = 0$.

The first equality, by induction on $n$. For $n = 1$ both sides are $X_t$. Let $n \ge 2$, assume the claim for $n - 1$ at all times, and fix $t$; we may take $t = T$. Let $c = \max \lvert f \rvert$, $Z_s = H_{n-1}(V_s, X_s)$, and take partitions of $[0, T]$ that contain the jump points of $f$, so that $f = c_k$ on $A_k$. For $j \le m$ let $G^n_j$ be the sum of $c_{k_1} \Delta B_{k_1} \cdots c_{k_n} \Delta B_{k_n}$ over the ordered tuples of distinct indices in $\{1, \dots, j\}$. It is $I_n$ of the off-diagonal part of $(f \mathbf{1}_{[0, r_j]})^{\otimes n}$, which differs from $(f \mathbf{1}_{[0, r_j]})^{\otimes n}$ on the cells that touch a diagonal, of the measure at most $\binom{n}{2} T^{n-1} h$ for the mesh $h$. By @eq:mrep-chaos-isometry,
$$ \mathbb{E} \big( G^n_j - I_n((f \mathbf{1}_{[0, r_j]})^{\otimes n}) \big)^2 \le \varepsilon_n h , \qquad \varepsilon_n = n! \binom{n}{2} c^{2n} T^{n-1} , $$ {#eq:mrep-offdiagonal}
for every $j$. A tuple with the index $j$ has it in one of $n$ places, so $G^n_j = G^n_{j-1} + n c_j \Delta B_j \, G^{n-1}_{j-1}$, and $G^n_m = n \sum_k c_k \Delta B_k \, G^{n-1}_{k-1}$. Hence
$$ G^n_m - n \int_0^T Z_s f(s) \, dB_s = n \sum_k c_k \Delta B_k \, D_k - n \sum_k c_k \int_{A_k} (Z_s - Z_{r_{k-1}}) \, dB_s , $$
with $D_k = G^{n-1}_{k-1} - Z_{r_{k-1}}$. By the hypothesis for $n - 1$ at the time $r_{k-1}$, $Z_{r_{k-1}} = I_{n-1}((f \mathbf{1}_{[0, r_{k-1}]})^{\otimes (n-1)})$, so $\mathbb{E} D_k^2 \le \varepsilon_{n-1} h$ by @eq:mrep-offdiagonal. Each $D_k$ is measurable for $\mathcal{F}_{r_{k-1}}$ and $\Delta B_k$ is independent of it, so the terms of the first sum are orthogonal, and its mean square is $n^2 \sum_k c_k^2 \lvert A_k \rvert \mathbb{E} D_k^2 \le n^2 c^2 T \varepsilon_{n-1} h$. By the isometry the second sum has the mean square $n^2 \sum_k c_k^2 \int_{A_k} \mathbb{E} (Z_s - Z_{r_{k-1}})^2 \, ds$. The polynomial $Z_s$ is bounded by a constant times $1 + \sup_{r \le T} \lvert X_r \rvert^{n-1}$, which lies in $L^2$ by @prop:ctm-doob, so $s \mapsto Z_s$ is continuous in $L^2$ by dominated convergence, uniformly on $[0, T]$, and this sum tends to $0$ with $h$. With @eq:mrep-offdiagonal for $j = m$ and the second equality, $I_n(f^{\otimes n}) = H_n(V_T, X_T)$.

For $T = 1$ and $f = 1$, $V_1 = 1$ and $X_1 = B_1$. The last claim is @eq:mrep-chaos-isometry with $\lVert \mathbf{1}_{[0, 1]^n} \rVert = 1$.
:::

The proposition gives the Hermite polynomials and their orthogonality for the standard normal law without a single integral against $\varphi$. They obey a recurrence. Differentiate $e^{\theta x - \theta^2/2} = \sum_n \theta^n \mathrm{He}_n(x)/n!$ in $\theta$: the left side becomes $(x - \theta) e^{\theta x - \theta^2/2}$, and comparing the coefficients of $\theta^n/n!$ gives
$$ \mathrm{He}_0 = 1 , \quad \mathrm{He}_1 = x , \quad \mathrm{He}_{n+1}(x) = x \, \mathrm{He}_n(x) - n \, \mathrm{He}_{n-1}(x) . $$ {#eq:mrep-hermite-recurrence}
So $\mathrm{He}_2 = x^2 - 1$, $\mathrm{He}_3 = x^3 - 3x$ and $\mathrm{He}_4 = x^4 - 6x^2 + 3$ (@fig:mrep-hermite).

::: figure fig:mrep-hermite {fig=p6-mrep-hermite width=0.95 panels=2}
(a) The Hermite polynomials $\mathrm{He}_0 = 1$, $\mathrm{He}_1 = x$ and $\mathrm{He}_2 = x^2 - 1$ on $[-3, 3]$. (b) $\mathrm{He}_3 = x^3 - 3x$, with its zeros $0$ and $\pm \sqrt 3$ filled, and $\mathrm{He}_4 = x^4 - 6x^2 + 3$, with its zeros $\pm 0.74$ and $\pm 2.33$ hollow. The polynomial $\mathrm{He}_n$ has $n$ real zeros.
:::

::: algorithm alg:mrep-hermite (Hermite polynomials by the recurrence)
The function `Hermite` returns $\mathrm{He}_n(x)$ by @eq:mrep-hermite-recurrence, keeping two values. It takes $n$ steps and never forms the coefficients, which grow like $n!$ in size.

```go file=examples/P6/representation/representation.go region=hermite
prev, cur := 1.0, x
for k := 1; k < n; k++ {
    prev, cur = cur, x*cur-float64(k)*prev
}
```
:::

The package checks `Hermite` against the coefficients for $n \le 8$, and $\mathbb{E} \mathrm{He}_n(Z) \mathrm{He}_{n'}(Z) = \delta_{n n'} n!$ for $n, n' \le 5$ by the midpoint rule on $[-12, 12]$, within $10^{-8}$.

::: example ex:mrep-hermite-three (The third chaos of $B_1$)
By @prop:mrep-hermite with $T = 1$, $f = 1$ and $n = 3$,
$$ \mathrm{He}_3(B_1) = B_1^3 - 3 B_1 = I_3(\mathbf{1}_{[0, 1]^3}) = 3 \int_0^1 (B_s^2 - s) \, dB_s . $$
This agrees with @eq:mrep-cube: there $B_1^3 = \int_0^1 3 (B_s^2 + 1 - s) \, dB_s$, and $3 B_1 = \int_0^1 3 \, dB_s$, so the difference has the integrand $3 (B_s^2 - s)$. The variance is $3! = 6$, which is also $\mathbb{E} B_1^6 - 6 \mathbb{E} B_1^4 + 9 \mathbb{E} B_1^2 = 15 - 18 + 9$. At $B_1 = 1.5$, $\mathrm{He}_3(1.5) = 3.375 - 4.5 = -1.125$. The integral form shows why the chaoses are orthogonal: the integrand $3 (B_s^2 - s)$ is itself $3 I_2$ of $\mathbf{1}_{[0, s]^2}$, which lies in the second chaos at the time $s$.
:::

Unrolling @eq:mrep-hermite writes $\mathrm{He}_n(B_1)$ as $n!$ times the iterated integral $\int_0^1 \int_0^{s_n} \cdots \int_0^{s_2} dB_{s_1} \cdots dB_{s_n}$ over the simplex $0 < s_1 < \dots < s_n < 1$. The cube $[0, 1]^n$ is the union of $n!$ such simplices, one for each order of the coordinates, each of the volume $1/n!$, up to the diagonals (@fig:mrep-simplex). The elementary sums of @def:mrep-multiple-integral run over all of them, and that is where the factor $n!$ comes from.

::: figure fig:mrep-simplex {fig=p6-mrep-simplex width=0.95 panels=2}
(a) The triangle $0 < s_1 < s_2 < 1$, of the area $\frac12$, in the unit square. A double integral $I_2$ is twice the iterated integral over it. (b) The simplex $0 < s_1 < s_2 < s_3 < 1$, of the volume $\frac16$, with the corners $(0, 0, 0)$, $(0, 0, 1)$, $(0, 1, 1)$ and $(1, 1, 1)$ in the unit cube. Six such simplices fill the cube.
:::

::: theorem thm:mrep-chaos (Wiener chaos expansion)
The chaoses are orthogonal closed subspaces with $L^2(\mathcal{F}_T) = \bigoplus_{n \ge 0} \mathcal{H}_n$. Every $F \in L^2(\mathcal{F}_T)$ is
$$ F = \sum_{n \ge 0} I_n(f_n) \quad \text{in } L^2 , \qquad \mathbb{E} F^2 = \sum_{n \ge 0} n! \, \lVert f_n \rVert^2 , $$ {#eq:mrep-chaos}
with $f_0 = \mathbb{E} F$ and symmetric $f_n \in L^2([0, T]^n)$ that are unique up to a null set.
:::

This is the **Wiener chaos expansion** of $F$.

::: proof
The orthogonality and the closedness were shown after @def:mrep-multiple-integral. Let $Z \in L^2(\mathcal{F}_T)$ be orthogonal to every $\mathcal{H}_n$. Let $f$ be a step function on $[0, T]$ with $X_T$ and $V_T$ as in @prop:mrep-hermite. The terms $H_n(V_T, X_T)/n! = I_n(f^{\otimes n})/n!$ are orthogonal with the mean squares $n! V_T^n / (n!)^2 = V_T^n/n!$, which are summable, so the series $\sum_n H_n(V_T, X_T)/n!$ converges in $L^2$. By @eq:itof-space-time with $\theta = 1$ it converges pointwise to $e^{X_T - V_T/2}$, and a subsequence of the partial sums converges almost surely to the limit in $L^2$, so the two limits agree. So $Z$ is orthogonal to $e^{X_T}$. The step functions $f = \sum_j \mu_j \mathbf{1}_{(0, t_j]}$ give $X_T = \sum_j \mu_j B_{t_j}$, so @lem:mrep-dense with $S = T$ gives $\mathbb{E}[Z \mathbf{1}_G] = 0$ for every $G$ in $\sigma(\mathcal{F}^0_T \cup \mathcal{N})$, which is $\mathcal{F}_T$ by @thm:mrep-ito. By @thm:lsp-dense, $\mathbb{E} Z^2 = 0$.

Let $F \in L^2(\mathcal{F}_T)$ and let $P_n F$ be its orthogonal projection on $\mathcal{H}_n$ (@thm:hilb-decomposition). The projections are orthogonal, so $\sum_{n \le N} \mathbb{E} (P_n F)^2 \le \mathbb{E} F^2$ for every $N$, and the partial sums $\sum_{n \le N} P_n F$ form a Cauchy sequence. Their limit $G$ has $P_n G = P_n F$, so $F - G$ is orthogonal to every chaos, and $F = G$ by the first part. Write $P_n F = I_n(f_n)$ with $f_n$ symmetric. Then $\mathbb{E} F^2 = \sum_n \mathbb{E} I_n(f_n)^2 = \sum_n n! \lVert f_n \rVert^2$. If $\sum_n I_n(g_n)$ is a second expansion, projecting on $\mathcal{H}_n$ gives $I_n(g_n) = I_n(f_n)$, and @eq:mrep-chaos-isometry gives $\lVert g_n - f_n \rVert = 0$.
:::

The theorem and @thm:mrep-ito are two views of one fact. For a symmetric $f_n$ the integrand of $I_n(f_n)$ is $H_s = n I_{n-1}(f_n(\cdot, s) \mathbf{1}_{[0, s]^{n-1}})$, an element of the chaos of order $n - 1$ at the time $s$. For a product $f_n = f^{\otimes n}$ this is @eq:mrep-hermite, since $I_{n-1}((f \mathbf{1}_{[0, s]})^{\otimes (n-1)}) = H_{n-1}(V_s, X_s)$. For other $f_n$ it follows by linear combinations and limits, which we do not carry out.

::: example ex:mrep-exp-chaos (The chaos of an exponential)
Take $T = 1$ and $F = e^{B_1 - 1/2}$. The proof above, with $f = 1$, gives
$$ e^{B_1 - 1/2} = \sum_{n \ge 0} \frac{\mathrm{He}_n(B_1)}{n!} , \qquad f_n = \frac{1}{n!} \mathbf{1}_{[0, 1]^n} . $$
The chaos of order $n$ has the variance $n! \lVert f_n \rVert^2 = 1/n!$, and @eq:mrep-chaos reads $\mathbb{E} e^{2 B_1 - 1} = e = \sum_n 1/n!$. So $\operatorname{Var} F = e - 1$. Cutting the series after the order $n$ leaves the error $(\sum_{k > n} 1/k!)^{1/2}$ in $L^2$:

| order $n$ | $\sum_{k \le n} 1/k!$ | error in $L^2$ |
| --- | --- | --- |
| $0$ | $1$ | $1.310832$ |
| $1$ | $2$ | $0.847515$ |
| $2$ | $2.5$ | $0.467206$ |
| $3$ | $2.6666666667$ | $0.227190$ |
| $4$ | $2.7083333333$ | $0.099742$ |
| $6$ | $2.7180555556$ | $0.015042$ |
| $8$ | $2.7182787698$ | $0.001749$ |

The variances fall like $1/n!$, so a few chaoses carry almost all of $F$ (@fig:mrep-chaos). The error at the order $0$ is the standard deviation $\sqrt{e - 1}$.
:::

::: figure fig:mrep-chaos {fig=p6-mrep-chaos width=0.95 panels=2}
(a) The variance $1/n!$ of the chaos of order $n$ of $e^{B_1 - 1/2}$, for $n = 0, \dots, 6$. (b) The partial sums $\sum_{k \le n} 1/k!$ for $n = 0, \dots, 8$, rising to $\mathbb{E} F^2 = e$, the dashed line.
:::

::: algorithm alg:mrep-chaoscut (The expansion cut at the order n)
The function `ChaosCut` returns $\sum_{k \le n} \mathrm{He}_k(x)/k!$, the expansion of @ex:mrep-exp-chaos cut after the order $n$, at $x = B_1$. It runs the recurrence of @alg:mrep-hermite and adds each new polynomial with its weight.

```go file=examples/P6/representation/representation.go region=chaoscut
prev, cur := 1.0, x
s = 1
if n >= 1 {
    s += x
}
for k := 1; k < n; k++ {
    prev, cur = cur, x*cur-float64(k)*prev
    s += cur / Factorial(k+1)
}
```
:::

The chaoses have more structure than this chapter uses, and volume P8 High-Dimensional Probability develops it. A variable in a fixed chaos has all its moments controlled by its variance: for $q \ge 2$, $\lVert I_n(f) \rVert_q \le (q - 1)^{n/2} \lVert I_n(f) \rVert_2$ [@nualart2006, Chapter 1]. This is the hypercontractivity of Gauss space, which follows from the logarithmic Sobolev inequality of @thm:lsi-gauss, and @exr:lsi-hypercontractive asks for its version on the hypercube. For an elementary $f$, $I_2(f) = \sum_{k \ne l} a_{kl} \Delta B_k \Delta B_l$ is a quadratic form $\langle Y, A Y \rangle$ in the independent standard normal variables $Y_k = \Delta B_k / \sqrt{\lvert A_k \rvert}$, with a matrix $A$ whose diagonal is $0$, so @thm:rmn-hanson-wright bounds its tails. This chapter proves none of these bounds.

::: check chk:mrep-chaos
1. Why does the definition of $I_n$ on elementary functions leave out the cells on the diagonals? Compute $\sum_k \Delta B_k^2$ for a partition of $[0, 1]$ and compare it with $I_2(\mathbf{1}_{[0, 1]^2})$.
2. Find the chaos expansion of $B_1^2$ and of $B_{1/2} B_1$ on $[0, 1]$.
:::
