---
title: Periodic distributions and the Dirac comb
---

Place a unit mass at each integer. The result is a measure on $\mathbb{R}$ with infinite total mass, and its transform is the same measure. This is the Poisson summation formula of Chapter 7, read as one statement on $\mathcal{S}'(\mathbb{R})$.

## The comb

::: definition def:tdis-comb (Dirac comb)
Let $L$ be a lattice in $\mathbb{R}^n$. The **Dirac comb** of $L$ is the tempered distribution
$$ \delta_L = \sum_{v \in L} \delta_v , \qquad \delta_L(\varphi) = \sum_{v \in L} \varphi(v) . $$ {#eq:tdis-comb}
For $L = \mathbb{Z}$ it is the comb of the integers.
:::

::: lean def:tdis-comb
:::

The comb is tempered. By @eq:tdis-weight, $|\varphi(v)| \le C_n (1 + |v|^2)^{-n} q_{2n}(\varphi)$. The sum of $(1 + |v|^2)^{-n}$ over $L$ is finite, because $L = B\mathbb{Z}^n$ with $B$ invertible, and $|Bk| \ge c|k|$ for some $c > 0$. The partial sums over the $v$ with $|v| \le R$ tend to $\delta_L$ in $\mathcal{S}'(\mathbb{R}^n)$.

::: theorem thm:tdis-comb (The transform of the comb) {lean="none: this library has only the comb of the integers, not that of a lattice in `ℝⁿ`"}
Let $L$ be a lattice in $\mathbb{R}^n$ with the dual lattice $L^*$ (@def:psum-lattice-dual). Then
$$ \hat \delta_L = \frac{1}{\operatorname{vol}(L)} \, \delta_{L^*} . $$ {#eq:tdis-comb-transform}
In particular, the comb of $\mathbb{Z}$ is its own transform, and in $\mathcal{S}'(\mathbb{R})$
$$ \sum_{k \in \mathbb{Z}} e^{2\pi i k x} = \sum_{k \in \mathbb{Z}} \delta_k . $$ {#eq:tdis-comb-series}
:::

::: proof
Let $\varphi \in \mathcal{S}(\mathbb{R}^n)$. Apply @thm:psum-lattice at $x = 0$ to $f = \hat \varphi$, which lies in $\mathcal{S}(\mathbb{R}^n)$ and has $\hat f(w) = \varphi(-w)$. This gives
$$ \hat \delta_L(\varphi) = \sum_{v \in L} \hat \varphi(v) = \frac{1}{\operatorname{vol}(L)} \sum_{w \in L^*} \varphi(-w) = \frac{1}{\operatorname{vol}(L)} \, \delta_{L^*}(\varphi) , $$
since $-L^* = L^*$. The lattice $\mathbb{Z}$ has volume $1$ and is its own dual. By part 1 of @prop:tdis-delta-transform the transform of $\sum_{|k| \le N} \delta_k$ is $\sum_{|k| \le N} e^{2\pi i k \xi}$. By part 2 of @thm:tdis-isomorphism these transforms tend to $\hat \delta_{\mathbb{Z}} = \delta_{\mathbb{Z}}$.
:::

@fig:tdis-comb shows a case with $\operatorname{vol}(L) = 2$.

::: figure fig:tdis-comb {fig=n8-tdis-comb width=0.95}
Left: the comb of the lattice $2\mathbb{Z}$, with a unit mass at each even integer. Right: its transform, the comb of $\frac12 \mathbb{Z}$ with the mass $\frac12$ at each point.
:::

N7 stated the series @eq:tdis-comb-series without proof, for the period $2\pi$. The substitution $x \mapsto \frac{x}{2\pi}$, part 4 of @prop:tdis-operations, turns $\delta_k$ into $2\pi \delta_{2\pi k}$. So @eq:tdis-comb-series becomes
$$ \frac{1}{2\pi} \sum_{k \in \mathbb{Z}} e^{ikx} = \sum_{k \in \mathbb{Z}} \delta_{2\pi k} , $$ {#eq:tdis-comb-angle}
which is that statement (@eq:lcvx-comb), with convergence even in $\mathcal{S}'(\mathbb{R})$. The series converges at no point $x$, since its terms have absolute value $1$. @fig:tdis-delta shows two partial sums.

::: figure fig:tdis-delta {fig=n8-tdis-delta width=0.95}
The partial sums $\sum_{|k| \le N} e^{2\pi i k x}$ of the comb for $N = 2$ (dashed) and $N = 8$ (solid) on $[-1.5, 1.5]$. The peaks at the integers have the heights $2N + 1 = 5$ and $17$. Between them the sums oscillate and do not tend to $0$, but their integrals against a test function do.
:::

For $L = a\mathbb{Z}$, @eq:tdis-comb-transform says that $\sum_k \hat \varphi(ak) = \frac1a \sum_k \varphi(\frac ka)$.

::: algorithm alg:tdis-comb (Both sides of the comb formula)
1. input: $\varphi$ and $\hat \varphi$, a spacing $a > 0$ and a number $n$
2. set $\ell = 0$ and $r = 0$
3. for $k = -n, \dots, n$, add $\hat \varphi(ak)$ to $\ell$ and $\frac1a \varphi(\frac ka)$ to $r$
4. return $\ell$ and $r$
:::

```go file=examples/N8/tempered/tempered.go region=comb
for k := -n; k <= n; k++ {
    left += phihat(a * float64(k))
    right += phi(float64(k)/a) / a
}
return left, right
```

For $\varphi(x) = e^{-\pi x^2}$ and $a = 1$ both sides are $\vartheta(1) = 1.0864348$, the value of the theta function in Section 7.4. For $a = \frac12$ both are $2.0000139$.

## Periodic distributions

::: definition def:tdis-periodic (Periodic distribution) {lean="none: Mathlib has no translations of tempered distributions"}
A **periodic distribution** on $\mathbb{R}$ is a distribution $T \in \mathcal{D}'(\mathbb{R})$ with $T(\varphi(\cdot + 1)) = T(\varphi)$ for every $\varphi \in C_c^\infty(\mathbb{R})$.
:::

Every function with period $1$ that is integrable on $[0, 1]$ is an example, and so is $\delta_{\mathbb{Z}}$. The Fourier coefficients of a function are integrals over $[0, 1]$. The indicator of $[0, 1]$ is not a test function, so we cut smoothly. Take $\psi \in C_c^\infty(\mathbb{R})$ with $\psi \ge 0$, and $\psi > 0$ on $[0, 1]$. Then $\Psi(x) = \sum_k \psi(x + k)$ is smooth, positive and has period $1$. So
$$ \eta = \psi / \Psi \in C_c^\infty(\mathbb{R}) , \qquad \sum_{k \in \mathbb{Z}} \eta(x + k) = 1 \quad \text{for every } x . $$ {#eq:tdis-eta}
We define the coefficients of $T$ by
$$ c_n(T) = T\big( \eta(x) \, e^{-2\pi i n x} \big) , \qquad n \in \mathbb{Z} . $$ {#eq:tdis-coefficients}
For a function $F$ this is $\int_{\mathbb{R}} F \eta e^{-2\pi i n x} \, dx = \int_0^1 F(x) \, e^{-2\pi i n x} \sum_k \eta(x + k) \, dx$, the usual coefficient.

::: proposition prop:tdis-periodic (Fourier series of periodic distributions) {lean="none: Mathlib has no periodic distributions and no Fourier series of distributions"}
1. Let $T$ be a periodic distribution. Then $T$ is tempered, the numbers $c_n(T)$ do not depend on the choice of $\eta$, and there are $C$ and $m$ with $|c_n(T)| \le C (1 + |n|)^m$ for all $n$. In $\mathcal{S}'(\mathbb{R})$,
$$ T = \sum_{n \in \mathbb{Z}} c_n(T) \, e^{2\pi i n x} , \qquad \hat T = \sum_{n \in \mathbb{Z}} c_n(T) \, \delta_n . $$ {#eq:tdis-periodic-series}
2. Let $(c_n)$ be numbers with $|c_n| \le C (1 + |n|)^m$ for some $C$ and $m$. Then $\sum_n c_n e^{2\pi i n x}$ converges in $\mathcal{S}'(\mathbb{R})$ to a periodic distribution with the coefficients $c_n$.
:::

::: proof
Part 1. For $\varphi \in \mathcal{S}(\mathbb{R})$ let $P\varphi(x) = \sum_k \varphi(x + k)$. By @eq:tdis-weight, the series and all its derivatives converge uniformly on bounded sets, and $\sup |(P\varphi)^{(j)}| \le C_j \, q_{M}(\varphi)$ with $M = \max(2, j)$. For $\varphi \in C_c^\infty(\mathbb{R})$, @eq:tdis-eta and periodicity give
$$ T(\varphi) = \sum_k T\big( \eta(\cdot + k) \, \varphi \big) = \sum_k T\big( \eta \, \varphi(\cdot - k) \big) = T(\eta \, P\varphi) , $$ {#eq:tdis-unfold}
where only finitely many terms are not $0$. Let $K$ be the support of $\eta$. Since $T$ is a distribution, $|T(\eta P \varphi)| \le C p_m(\eta P \varphi) \le C' q_{m + 2}(\varphi)$ with $C$ and $m$ for the one set $K$. So $\varphi \mapsto T(\eta P\varphi)$ is a tempered distribution that agrees with $T$ on $C_c^\infty(\mathbb{R})$. We write $T$ for it.

If $\eta_1$ has the same properties as $\eta$, let $\varphi = \eta_1 e^{-2\pi i n x}$ in @eq:tdis-unfold. Then $P\varphi = e^{-2\pi i n x}$, so $T(\eta_1 e^{-2\pi i n x}) = T(\eta e^{-2\pi i n x})$. The $m$ derivatives of $\eta e^{-2\pi i n x}$ are at most $C''(1 + |n|)^m$, which bounds $c_n(T)$. By Poisson summation (@thm:psum-poisson), $P\varphi(x) = \sum_n \hat \varphi(n) e^{2\pi i n x}$. Since $\hat \varphi \in \mathcal{S}(\mathbb{R})$, this series converges uniformly with all its derivatives. So
$$ T(\varphi) = T(\eta P\varphi) = \sum_n \hat \varphi(n) \, c_{-n}(T) = \sum_n c_n(T) \, \hat \varphi(-n) = \sum_n c_n(T) \int e^{2\pi i n x} \varphi(x) \, dx . $$
This is the first series in @eq:tdis-periodic-series. The second is its transform, by @thm:tdis-isomorphism and @prop:tdis-delta-transform.

Part 2. By the decay of $\varphi$, $U(\varphi) = \sum_n c_n \varphi(n)$ is a tempered distribution, the limit of its partial sums. By @thm:tdis-isomorphism the partial sums of $\sum_n c_n e^{2\pi i n x}$ converge to $T = \check U$, and each is periodic. So $T$ is periodic. Pairing with $\eta e^{-2\pi i n x}$ gives $c_n(T) = \sum_k c_k \int_0^1 e^{2\pi i (k - n) x} \, dx = c_n$.
:::

In Chapters 2 and 3 the coefficients had to be small. Here any sequence of polynomial growth has a sum, and term by term differentiation is always allowed, with $c_n(T') = 2\pi i n \, c_n(T)$.

::: example ex:tdis-sawtooth (The derivative of a sawtooth)
Let $F$ have period $1$ with $F(x) = \frac12 - x$ for $0 < x < 1$. It jumps by $1$ at each integer, so $F' = \delta_{\mathbb{Z}} - 1$. By @eq:tdis-comb-series the coefficients of $F'$ are $c_n = 1$ for $n \ne 0$ and $c_0 = 0$. So $c_n(F) = \frac{1}{2\pi i n}$ for $n \ne 0$. The integral of $F$ over $[0, 1]$ is $0$, so $c_0(F) = 0$, and we have the Fourier series of $F$ with no integration by parts.
:::

::: check chk:tdis-comb
1. What is the transform of the comb of $\mathbb{Z}$, translated by $\frac12$?
2. Compute $c_n(T)$ for $T = \delta_{\mathbb{Z}}'$.
3. Is $\sum_{n \ge 0} 2^n \, e^{2\pi i n x}$ the Fourier series of a periodic distribution?
:::
