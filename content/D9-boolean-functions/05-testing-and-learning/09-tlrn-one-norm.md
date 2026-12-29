---
title: Decision trees, and what is hard to learn
---

The search of @sec:tlrn-goldreich-levin finds the large coefficients of any Boolean function. It gives a learning algorithm when the small coefficients carry little weight together. This holds for functions with a small sum of absolute values of the coefficients, and in particular for small decision trees. At the end of the section we look at the limits: a parity of many bits defeats the low-degree algorithm, and several questions are open.

::: definition def:tlrn-one-norm (Fourier 1-norm) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
The **Fourier 1-norm** of $f \colon \{-1, 1\}^n \to \mathbb{R}$ is

$$ \lVert \hat{f} \rVert_1 = \sum_{S \subseteq [n]} \lvert \hat{f}(S) \rvert . $$
:::

For a Boolean $f$, Parseval's identity gives $1 = \sum_S \hat{f}(S)^2 \le \max_S \lvert \hat{f}(S) \rvert \cdot \lVert \hat{f} \rVert_1 \le \lVert \hat{f} \rVert_1$, so $\lVert \hat{f} \rVert_1 \ge 1$. A parity $\pm \chi_S$ has $\lVert \hat{f} \rVert_1 = 1$. The bent function $\mathrm{IP}_{2k}$ has $4^k$ coefficients $\pm 2^{-k}$, so its 1-norm is $2^k$. The program finds $\lVert \widehat{\mathrm{AND}_n} \rVert_1 = 3 - 2^{2-n}$ for $n \le 6$ (@exr:tlrn-and-norm).

::: proposition prop:tlrn-one-norm (Trees have a small 1-norm) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
If $f \colon \{-1, 1\}^n \to \{-1, 1\}$ is computed by a decision tree of size $s$, then $\lVert \hat{f} \rVert_1 \le s$.
:::

::: proof
Remove the repeated questions on each path, as in @sec:tlrn-concentration; this does not add leaves. Then $f = \sum_P v_P \mathbf{1}_P$ over the paths $P$, at most $s$ of them, with $v_P = \pm 1$. By @eq:tlrn-path, $\mathbf{1}_P$ has $2^\ell$ coefficients, each $\pm 2^{-\ell}$, so $\lVert \widehat{\mathbf{1}_P} \rVert_1 = 1$. The coefficients of a sum are the sums of the coefficients, so the triangle inequality for absolute values gives $\lVert \hat{f} \rVert_1 \le \sum_P \lVert \widehat{\mathbf{1}_P} \rVert_1 \le s$.
:::

::: example ex:tlrn-selector-norm (A tree with four leaves)
The function of @ex:wcub-selector is $x_2$ when $x_1 = 1$ and $x_3$ when $x_1 = -1$. Its tree asks for $x_1$ and then for $x_2$ or $x_3$, so it has $4$ leaves. Its coefficients are $\frac{1}{2}$ at $\{2\}$, $\{3\}$ and $\{1, 2\}$, and $-\frac{1}{2}$ at $\{1, 3\}$. So $\lVert \hat{f} \rVert_1 = 2 \le 4$. Each path indicator has 1-norm $1$, but the four indicators share sets, and some coefficients cancel in the sum.
:::

::: lemma lem:tlrn-small-coefficients (The small coefficients) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $\tau > 0$. Then

$$ \sum_{S : \lvert \hat{f}(S) \rvert < \tau} \hat{f}(S)^2 \le \tau \lVert \hat{f} \rVert_1 . $$
:::

::: proof
Each term has $\hat{f}(S)^2 = \lvert \hat{f}(S) \rvert \cdot \lvert \hat{f}(S) \rvert \le \tau \lvert \hat{f}(S) \rvert$. Sum, and add the missing terms $\tau \lvert \hat{f}(S) \rvert \ge 0$ of the other sets.
:::

## Learning with queries

::: theorem thm:tlrn-kushilevitz-mansour (Kushilevitz and Mansour) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $s \ge 1$, $0 < \varepsilon < 1$ and $0 < \eta < 1$. The functions $f \colon \{-1, 1\}^n \to \{-1, 1\}$ with $\lVert \hat{f} \rVert_1 \le s$ are learnable with queries, with error $\varepsilon$ and failure probability $\eta$, by this algorithm.

1. Run the search of @thm:tlrn-goldreich-levin with $\theta = \varepsilon/(2s)$ and failure probability $\frac{\eta}{2}$. If it fails, output the constant $1$. Otherwise let $L$ be its list.
2. For each $U \in L$, estimate $\hat{f}(U)$ by $a_U$ from $m_2$ fresh random examples, with
$$ m_2 = \Big\lceil \frac{64 s^2}{\varepsilon^3} \ln \frac{64 s^2}{\varepsilon^2 \eta} \Big\rceil . $$
3. Output $h = \operatorname{sgn} g$, with $g = \sum_{U \in L} a_U \chi_U$ and $\operatorname{sgn} 0 = 1$.

The algorithm makes at most $(64 n s^2/\varepsilon^2) \, m + (16 s^2/\varepsilon^2) \, m_2$ queries, with $m = \lceil (512 s^4/\varepsilon^4) \ln (128 n s^2/(\varepsilon^2 \eta)) \rceil$, and $O(n)$ steps for each query.
:::

::: proof
A random example is a query at a uniform point, so step 2 can use queries. Put $\theta = \varepsilon/(2s) \le \frac{1}{2}$. With this $\theta$ and the failure probability $\frac{\eta}{2}$, the number $m$ of @thm:tlrn-goldreich-levin is the one in the statement, and its bound $(16n/\theta^2) m$ on the queries is $(64 n s^2/\varepsilon^2) m$.

*The search.* With probability at least $1 - \frac{\eta}{2}$, the search does not fail, $L$ contains every $U$ with $\lvert \hat{f}(U) \rvert \ge \theta$, and $\lvert L \rvert < 4/\theta^2 = 16 s^2/\varepsilon^2$. Call this event $G_1$.

*The estimates.* Let $\gamma^2 = \varepsilon^3/(32 s^2)$. Then $m_2 \gamma^2 / 2 \ge \ln(64 s^2/(\varepsilon^2 \eta))$. Given $L$, the examples of step 2 are fresh, so by @lem:tlrn-one-coefficient each $a_U$ is off by at least $\gamma$ with probability at most $2 \varepsilon^2 \eta/(64 s^2)$. On $G_1$ there are fewer than $16 s^2/\varepsilon^2$ estimates, so by the union bound all are within $\gamma$ except with probability at most $\frac{\eta}{2}$. Call the good event $G_2$.

*The error.* On $G_1$ and $G_2$, which together have probability at least $1 - \eta$, Parseval's identity gives

$$ \begin{aligned} \mathbb{E}[(f - g)^2] &= \sum_{U \in L} (\hat{f}(U) - a_U)^2 + \sum_{U \notin L} \hat{f}(U)^2 \\ &< \frac{16 s^2}{\varepsilon^2} \cdot \frac{\varepsilon^3}{32 s^2} + \sum_{U : \lvert \hat{f}(U) \rvert < \theta} \hat{f}(U)^2 \le \frac{\varepsilon}{2} + \theta s = \varepsilon , \end{aligned} $$

where the last sum uses that every $U \notin L$ has $\lvert \hat{f}(U) \rvert < \theta$, and then @lem:tlrn-small-coefficients. The step "distance" in the proof of @thm:tlrn-low-degree gives $\operatorname{dist}(f, h) \le \mathbb{E}[(f - g)^2] < \varepsilon$.

*Queries.* Step 1 makes at most $(64 n s^2/\varepsilon^2) m$ queries. Step 2 makes $\lvert L \rvert m_2 < (16 s^2/\varepsilon^2) m_2$.
:::

By @prop:tlrn-one-norm, the theorem learns decision trees of size $s$ with queries in time polynomial in $n$, $s$, $1/\varepsilon$ and $\log(1/\eta)$. The low-degree algorithm with @prop:tlrn-tree needs only random examples, but its time is $n^{O(\log(2s/\varepsilon))}$, which is not polynomial. Kushilevitz and Mansour found this use of the search [@kushilevitzmansour1993], [@odonnell2014, Section 3.6].

::: example ex:tlrn-km (A tree on six bits)
Let $n = 6$ and let $f$ be $x_4$ when $x_1 = 1$ and $x_6$ when $x_1 = -1$. Its coefficients are $\pm \frac{1}{2}$ at $\{4\}$, $\{1, 4\}$, $\{6\}$ and $\{1, 6\}$, so $\lVert \hat{f} \rVert_1 = 2$. Take $s = 2$, $\varepsilon = 0.5$ and $\eta = 0.1$, so $\theta = 0.125$. The run with the seed $(6, 4)$ finds exactly these four sets, with estimates $0.506$, $0.496$, $0.499$ and $-0.494$. It uses $m_2 = 18{,}912$ and $92{,}161{,}680$ queries in the search. The hypothesis is equal to $f$ at all $64$ points.
:::

The numbers show the cost of the constants of the proof. The search reads more than ninety million values of a function with $64$ values. The theorem matters as $n$ grows, since the queries grow like $n \log n$ for fixed $s$, $\varepsilon$ and $\eta$.

## A parity of many bits

::: proposition prop:tlrn-parity (Parities hide from low degrees) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $0 \le d < k \le n$, let $\lvert T \rvert = k$, and let $f = \chi_T$.

1. $\hat{f}(S) = 0$ for every $S$ with $\lvert S \rvert \le d$. Every $g$ of degree at most $d$ has $\mathbb{E}[(f - g)^2] = 1 + \mathbb{E}[g^2] \ge 1$.
2. Let $\lvert S \rvert \le d$. From $m$ random examples of $f$, the estimate $a_S$ of @lem:tlrn-one-coefficient has the law of the mean of $m$ independent uniform signs. This law is the same for every $T$ of size $k$.
:::

::: proof
Part 1. $S \ne T$, since the sizes differ, and $\hat{\chi}_T(S) = 0$ for $S \ne T$. For $g$ of degree at most $d$, $\hat{g}(T) = 0$, so the coefficients of $f - g$ are $1$ at $T$ and $-\hat{g}(S)$ elsewhere. Parseval's identity gives $1 + \sum_S \hat{g}(S)^2$.

Part 2. Here $f(x) \chi_S(x) = \chi_T(x) \chi_S(x) = \chi_{T \mathbin{\triangle} S}(x)$, and $T \mathbin{\triangle} S \ne \emptyset$. Take $i \in T \mathbin{\triangle} S$. The map $x \mapsto x^{\oplus i}$ is a bijection of the cube that changes the sign of $\chi_{T \mathbin{\triangle} S}$. So for uniform $x$ the value is $1$ or $-1$ with probability $\frac{1}{2}$ each. The examples are independent, so the $m$ values are independent uniform signs.
:::

So @thm:tlrn-low-degree gives nothing for a parity of $k$ bits when $d < k$. Each single estimate looks like coin flips, whatever $T$ is, and $g$ is far from $f$ in mean square. This does not make parities hard to learn by other means. Each example gives a linear equation over the field with two elements for the indicator vector of $T$. Once the equations determine $T$, Gaussian elimination finds it; with somewhat more than $n$ examples this happens with high probability. We do not prove this. Here the structure of the class is algebraic, not spectral.

## Juntas, and an open question

A function is a *$k$-junta* if it depends on at most $k$ coordinates. Let $f$ not depend on $x_i$, and let $i \in S$. The bijection $x \mapsto x^{\oplus i}$ keeps $f$ and changes the sign of $\chi_S$, so $\hat{f}(S) = -\hat{f}(S) = 0$. So a $k$-junta has degree at most $k$. The low-degree algorithm with $d = k$ learns the $k$-juntas with error $\varepsilon$ in time $n^{O(k)} \varepsilon^{-1} \log(1/\eta)$. Mossel, O'Donnell and Servedio [@mosselodonnellservedio2004] found a faster method. In O'Donnell's form, for $k \le O(\log n)$, the $k$-juntas can be learned exactly from random examples in time $n^{(3/4) k} \operatorname{poly}(n)$ [@odonnell2014, Theorem 6.36]. We do not prove this.

The squares $\hat{f}(S)^2$ of a Boolean $f$ form a probability distribution on the sets. Its entropy $H[f] = \sum_S \hat{f}(S)^2 \log_2 (1/\hat{f}(S)^2)$, with $0 \log_2(1/0) = 0$, measures how spread out the weight is. Friedgut and Kalai [@friedgutkalai1996] asked whether $H[f] \le C \, \mathbf{I}[f]$ for a universal constant $C$. This question is called the Fourier entropy-influence conjecture. As of 29 December 2026 it is open in general. A positive answer would give a family of at most $2^{C \mathbf{I}[f]/\varepsilon}$ sets that carries all but $\varepsilon$ of the weight, by Markov's inequality for $\log_2(1/\hat{f}(S)^2)$.

The bounds of this chapter control the weight on high degrees. They do not control how large a function of low degree can be at a point, or its higher moments. Chapter 6 gives such a bound: for $f$ of degree at most $k$, $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$.

::: check chk:tlrn-one-norm

1. Compute $\lVert \hat{f} \rVert_1$ for $\mathrm{Maj}_3$.
2. Let $\lVert \hat{f} \rVert_1 \le 3$ and $\tau = 0.01$. Bound the weight on the coefficients with $\lvert \hat{f}(S) \rvert < \tau$.
3. Why does part 2 of @prop:tlrn-parity need $\lvert S \rvert \le d < k$?
:::
