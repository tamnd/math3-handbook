---
title: Commutators
---

Multiply a function by $b$ and apply $T$, or first apply $T$ and then multiply by $b$. How much does the order matter? For $T = H$ the difference has the kernel $\frac1\pi \cdot \frac{b(x) - b(y)}{x - y}$. If $b$ varies slowly, then $b(x) - b(y)$ is small where the kernel of $H$ is large. The exact condition for a bounded difference is $b \in \mathrm{BMO}$.

Let $T$ be a Calderón-Zygmund operator and $b \in \mathrm{BMO}(\mathbb{R}^n)$. Let $L^\infty_c$ be the space of the bounded functions $f$ that are $0$ outside a bounded set. The **commutator** of $b$ and $T$ is
$$ [b, T] f = b \, Tf - T(b f) \qquad (f \in L^\infty_c) . $$ {#eq:hbm-commutator}
By @cor:hbm-lp-norms $b f \in L^m$ and $b \in L^m$ of each cube for all $m < \infty$. So $T(bf)$ and $Tf$ are in $L^2$, and $[b, T] f$ is locally integrable. For a constant $c$ we have $[b + c, T] = [b, T]$. For an unbounded $b$ the two terms of the commutator need not be in $L^2$. Only the difference has a bound.

::: example ex:hbm-commutator-x (Multiplication by $x$)
Let $n = 1$, $b(x) = x$ and $T = H$. The integrals @eq:hht-pointwise of $x Hf(x)$ and of $H(y f)(x)$ have the difference
$$ [b, H] f(x) = \lim_{\varepsilon \to 0} \frac1\pi \int_{|x - y| > \varepsilon} \frac{x - y}{x - y} \, f(y) \, dy = \frac1\pi \int f \, dy . $$ {#eq:hbm-commutator-x}
The kernel is the constant $\frac1\pi$, and the result is a constant function. So the commutator with $x$ is not bounded on any $L^p$ with $p < \infty$. The function $x$ is not in BMO.
:::

::: lemma lem:hbm-commutator-sharp (Pointwise bound) {lean="none: new; Mathlib has no singular integrals and no sharp function"}
Let $T$ be a Calderón-Zygmund operator with the constants $A$ and $\delta$, let $b \in \mathrm{BMO}(\mathbb{R}^n)$ and $1 < s < \infty$. Let $M_s g = (M |g|^s)^{1/s}$. There is $C$ that depends only on $n$, $\delta$ and $s$ such that for all $f \in L^\infty_c$ and all $x$
$$ ([b, T] f)^\#(x) \le C \, \lVert b \rVert_{\mathrm{BMO}} \, \big( M_s(Tf)(x) + A \, M_s f(x) \big) . $$ {#eq:hbm-commutator-sharp}
:::

::: proof
Let $Q$ be a cube with $x \in Q$ and the center $z$. Let $Q^* = 2 \sqrt n \, Q$ as in Section 7.4, and let $\beta = b_{Q^*}$. As $[b, T] = [b - \beta, T]$,
$$ [b, T] f = (b - \beta) \, Tf - T\big( (b - \beta) f 1_{Q^*} \big) - T\big( (b - \beta) f 1_{\mathbb{R}^n \setminus Q^*} \big) = g_1 - g_2 - g_3 . $$
We bound the means of $|g_1|$, $|g_2|$ and $|g_3 - c|$ over $Q$, for a constant $c$. Then @eq:hbm-any-constant gives the claim. The means of $|b - \beta|^m$ over $Q$ and $Q^*$ are at most $C_m \lVert b \rVert_{\mathrm{BMO}}^m$ by @cor:hbm-lp-norms. The cubes $Q$ and $2^k Q^*$ lie in balls around $x$ of comparable size. So the mean of $|g|^s$ over each of them is at most $C \, M_s g(x)^s$.

*The term $g_1$.* By Hölder's inequality with $s'$ and $s$ the mean of $|g_1|$ over $Q$ is at most $C \lVert b \rVert_{\mathrm{BMO}} \, M_s(Tf)(x)$.

*The term $g_2$.* Let $q = \frac{1 + s}{2}$, so $1 < q < s$, and let $\frac1q = \frac1m + \frac1s$. The operator $T$ is bounded on $L^q$ with a constant $CA$ by @eq:hcz-weak-lp. So the mean of $|g_2|$ over $Q$ is at most
$$ |Q|^{-1/q} \lVert g_2 \rVert_q \le C A \, |Q|^{-1/q} \Big( \int_{Q^*} |b - \beta|^q |f|^q \, dy \Big)^{1/q} \le C' A \, \lVert b \rVert_{\mathrm{BMO}} \, M_s f(x) , $$
by Hölder's inequality with the exponents $\frac mq$ and $\frac sq$.

*The term $g_3$.* Let $c = \int_{\mathbb{R}^n \setminus Q^*} K(z, y) (b(y) - \beta) f(y) \, dy$. This converges because $f \in L^\infty_c$. By @prop:hcz-kernel-formula and condition 3 of @def:hcz-kernel almost every $w \in Q$ satisfies
$$ |g_3(w) - c| \le A \Big( \frac{\sqrt n \, \ell(Q)}{2} \Big)^\delta \int_{\mathbb{R}^n \setminus Q^*} \frac{|b(y) - \beta| \, |f(y)|}{|y - z|^{n+\delta}} \, dy . $$
On $2^{k+1} Q^* \setminus 2^k Q^*$ we have $|y - z| \ge 2^k \sqrt n \, \ell(Q)$. So the right side is at most
$$ C A \sum_{k=0}^\infty 2^{-k \delta} \, \frac{1}{|2^{k+1} Q^*|} \int_{2^{k+1} Q^*} |b - \beta| \, |f| \, dy . $$
By @eq:hbm-drift $b_{2^{k+1} Q^*}$ and $\beta$ differ by at most $2^n (k + 1) \lVert b \rVert_{\mathrm{BMO}}$. With Hölder's inequality the $k$-th mean is at most $C (k + 2) \, \lVert b \rVert_{\mathrm{BMO}} \, M_s f(x)$. The sum over $k$ converges.
:::

::: theorem thm:hbm-commutator (Commutators with functions of BMO) {lean="none: new; Mathlib has no singular integrals and no BMO"}
Let $T$ be a Calderón-Zygmund operator with the constants $A$ and $\delta$, let $b \in \mathrm{BMO}(\mathbb{R}^n)$ and $1 < p < \infty$. There is $C$ that depends only on $n$, $\delta$ and $p$ with
$$ \lVert [b, T] f \rVert_p \le C A \, \lVert b \rVert_{\mathrm{BMO}} \lVert f \rVert_p \qquad (f \in L^\infty_c) . $$ {#eq:hbm-commutator-bound}
So $[b, T]$ has exactly one bounded extension to $L^p(\mathbb{R}^n)$, with the same bound.
:::

We would like to take the $L^p$ norm of @eq:hbm-commutator-sharp and use @thm:hbm-fefferman-stein. For this we must know first that $[b, T] f$ is in some $L^{p_0}$ with $p_0 \le p$. This is clear for bounded $b$, and a cut of $b$ gives the rest.

::: proof
*Bounded $b$.* Let $f \in L^\infty_c$ and $s = \frac{1 + p}{2}$, so $1 < s < p$. As $f$ and $bf$ are in $L^p$, @eq:hcz-weak-lp shows that $[b, T] f \in L^p$. So @thm:hbm-fefferman-stein with $p_0 = p$ and @lem:hbm-commutator-sharp give
$$ \lVert [b, T] f \rVert_p \le C \lVert ([b, T] f)^\# \rVert_p \le C' \lVert b \rVert_{\mathrm{BMO}} \big( \lVert M_s(Tf) \rVert_p + A \lVert M_s f \rVert_p \big) . $$
As $\frac ps > 1$, the maximal theorem gives $\lVert M_s g \rVert_p = \lVert M |g|^s \rVert_{p/s}^{1/s} \le C'' \lVert g \rVert_p$. With $\lVert Tf \rVert_p \le CA \lVert f \rVert_p$ we get @eq:hbm-commutator-bound. The constant depends on $b$ only through $\lVert b \rVert_{\mathrm{BMO}}$.

*Real $b$.* Let $b_N = \max(-N, \min(b, N))$. By @eq:hbm-lipschitz $\lVert b_N \rVert_{\mathrm{BMO}} \le 2 \lVert b \rVert_{\mathrm{BMO}}$. As $bf \in L^2$, dominated convergence gives $b_N f \to b f$ in $L^2$. So $T(b_N f) \to T(b f)$ in $L^2$, and almost everywhere for a subsequence. Also $b_N \, Tf \to b \, Tf$ at each point. So $[b_N, T] f \to [b, T] f$ almost everywhere for the subsequence, and Fatou's lemma gives @eq:hbm-commutator-bound with twice the constant.

*Complex $b$.* The seminorms of $\operatorname{Re} b$ and $\operatorname{Im} b$ are at most $\lVert b \rVert_{\mathrm{BMO}}$. Add the two bounds. The space $L^\infty_c$ is dense in $L^p$, so @thm:cmpl-extension gives the extension.
:::

The condition $b \in \mathrm{BMO}$ is also necessary. For the Hilbert transform the proof is a short computation with @eq:hbm-commutator-x.

::: proposition prop:hbm-commutator-converse (The converse for the Hilbert transform) {lean="none: new; Mathlib has no Hilbert transform"}
Let $b \in L^1_{\mathrm{loc}}(\mathbb{R})$ and $M \ge 0$ with $\lVert b \, Hf - H(bf) \rVert_2 \le M \lVert f \rVert_2$ for all $f \in L^\infty_c$. Then $b \in \mathrm{BMO}(\mathbb{R})$ and $\lVert b \rVert_{\mathrm{BMO}} \le \frac{\pi}{\sqrt 3} M$.
:::

Here $bf \in L^1$, and $H(bf)$ is the function of Chapter 3 that is defined almost everywhere. The proof is @exr:hbm-commutator-converse. In $\mathbb{R}^n$ the same is true if the commutators of $b$ with all Riesz transforms are bounded on $L^2$ [@coifmanrochbergweiss1976].

## VMO and compact commutators

When is the commutator not only bounded, but compact? The smooth functions with compact support give compact commutators. So we take their closure.

::: definition def:hbm-vmo (Vanishing mean oscillation) {lean="none: Mathlib has no functions of bounded mean oscillation"}
The space **VMO**, or $\mathrm{VMO}(\mathbb{R}^n)$, is the closure of $C_c^\infty(\mathbb{R}^n)$ in $\mathrm{BMO}(\mathbb{R}^n)$. Its elements have **vanishing mean oscillation**.
:::

Let $g$ be continuous with compact support, and let $\varphi_\varepsilon$ be a mollifier. Then $g * \varphi_\varepsilon \in C_c^\infty$, and it tends to $g$ uniformly, because $g$ is uniformly continuous. So $g \in \mathrm{VMO}$. For $b \in \mathrm{VMO}$ the mean oscillation over $Q$ tends to $0$ in three cases: for $\ell(Q) \to 0$, for $\ell(Q) \to \infty$, and for cubes of a fixed size that move to infinity. Each limit is uniform in the other data of $Q$. For $b \in C_c^\infty$ the mean oscillation is at most $\sqrt n \, \ell(Q) \sup |\nabla b|$ and at most $2 \lVert b \rVert_1 / |Q|$, and it is $0$ for cubes outside the support. An approximation in BMO gives the claim for all $b \in \mathrm{VMO}$. Conversely, a function of BMO with these three limits is in VMO [@uchiyama1978].

::: pitfall
In the paper of Sarason, and in other books, the name VMO means the larger space with the first limit only [@sarason1975]. On $\mathbb{R}^n$ the two spaces are different. The function $\sin x$ is bounded and uniformly continuous, so its mean oscillation over small intervals is small. But let $g \in C_c^\infty(\mathbb{R})$, and take an interval of the length $2\pi$ where $g = 0$. There the mean oscillation of $\sin x - g$ is $\frac{1}{2\pi} \int_0^{2\pi} |\sin x| \, dx = \frac2\pi$. So the distance from $\sin x$ to $C_c^\infty$ in BMO is at least $\frac2\pi$.
:::

::: example ex:hbm-vmo (One function in each gap)
*Bounded and not in VMO.* Let $f(x) = \sin(\log |x|)$. For $r = e^{-2\pi k}$ we have $f(rx) = f(x)$. So the mean oscillation over $(0, r)$ is the same number for all $k$, and this is not $0$. As $r \to 0$, $f$ is not in VMO.

*In VMO and not bounded.* Let $L(x) = \log \frac{1}{|x|}$, and let $f = \log L$ for $|x| < \frac1e$ and $f = 0$ elsewhere. For $N > 0$ let $f_N = \min(f, N)$. This is continuous with compact support, so $f_N \in \mathrm{VMO}$. With $\Lambda = e^N$
$$ f - f_N = \max(\log L - N, 0) = \varphi(L) , \qquad \varphi(s) = \max \Big( \log \frac s\Lambda , 0 \Big) \ (s > 0) , \quad \varphi(s) = 0 \ (s \le 0) . $$ {#eq:hbm-loglog}
The function $\varphi$ has the slope $\frac1s \le \frac1\Lambda$ for $s > \Lambda$ and $0$ for $s < \Lambda$. So @eq:hbm-lipschitz gives $\lVert f - f_N \rVert_{\mathrm{BMO}} \le \frac2\Lambda \lVert \log |x| \rVert_{\mathrm{BMO}} \to 0$, and $f \in \mathrm{VMO}$.
:::

::: figure fig:hbm-spaces {fig=n13-hbm-spaces width=0.95}
The spaces on the cube $(-1, 1)^n$, with one function in each gap. $L^\infty$ and VMO lie in BMO, and neither contains the other. BMO lies in $L^p$ of the cube for each $p < \infty$.
:::

::: corollary cor:hbm-compact (Compact commutators) {lean="none: new; Mathlib has no singular integrals and no VMO"}
Let $T$ be a Calderón-Zygmund operator, let $b \in \mathrm{VMO}(\mathbb{R}^n)$ and $1 < p < \infty$. Then $[b, T]$ is a compact operator on $L^p(\mathbb{R}^n)$.
:::

::: proof
*Reduction.* Let $b_i \in C_c^\infty$ with $b_i \to b$ in BMO. By @thm:hbm-commutator $[b_i, T] \to [b, T]$ in the operator norm on $L^p$. By @prop:fred-ideal a limit of compact operators is compact. So let $b \in C_c^\infty$, and let $L = \sup |\nabla b|$.

*The kernel.* We show that for $f \in L^\infty_c$ and almost every $x$
$$ [b, T] f(x) = \int k(x, y) f(y) \, dy , \qquad k(x, y) = (b(x) - b(y)) \, K(x, y) . $$ {#eq:hbm-commutator-kernel}
The integral converges absolutely, because $|k(x, y)| \le L A \, |x - y|^{1 - n}$. Let $Df$ be the difference of the two sides. Divide $\mathbb{R}^n$ into cubes $P$ of side $h$. By @prop:hcz-kernel-formula for $f$ and for $bf$, $D(f 1_{\mathbb{R}^n \setminus 3P}) = 0$ almost everywhere on $P$. So $Df = D(f 1_{3P})$ there. Neither side of @eq:hbm-commutator-kernel changes if we subtract from $b$ its value at the center of $P$. After this $|b| \le C L h$ on $3P$. So the bound of $T$ on $L^2$, and @prop:hip-schur for $k$ on $P \times 3P$, give $\lVert Df \rVert_{L^2(P)} \le C L A h \, \lVert f 1_{3P} \rVert_2$. Add the squares over all $P$. Each point lies in at most $3^n$ of the cubes $3P$ up to null sets, so $\lVert Df \rVert_2 \le C' L A h \, \lVert f \rVert_2$. This holds for all $h > 0$, so $Df = 0$.

*Three parts of the kernel.* Let $0 < \varepsilon < 1 < R$, and write $k = k_1 + k_2 + k_3$ for the parts with $|x - y| \le \varepsilon$, with $|x - y| > R$, and with $\varepsilon < |x - y| \le R$. The integral of $|k_1|$ over $x$ or over $y$ is at most $C L A \varepsilon$. By @prop:hip-schur the operator with the kernel $k_1$ has at most this norm on $L^p$.

For $k_2$ we use $|k_2| \le A |x - y|^{-n} (|b(x)| + |b(y)|)$. The norm of $|w|^{-n}$ in $L^m(|w| > R)$ is $C_m R^{-n/m'}$. So by the inequalities of Hölder and Minkowski the norm of the operator with the kernel $k_2$ is at most
$$ C A \, \big( R^{-n/p} \lVert b \rVert_p + R^{-n/p'} \lVert b \rVert_{p'} \big) . $$

The function $k_3$ is bounded and $0$ outside $E \times E$ for some cube $E$. Let $m = \max(p, p')$. If a kernel $a$ is $0$ outside $E \times E$, then Hölder's inequality bounds the norm of its operator on $L^p$ by $C_E \lVert a \rVert_{L^m(E \times E)}$. By @thm:lsp-dense there are step functions $a_i \to k_3$ in $L^m(E \times E)$. A step function is a finite sum of products $u(x) v(y)$, so its operator has [[finite-rank-operator|finite rank]] and is compact. Hence the operator with the kernel $k_3$ is compact.

So @eq:hbm-commutator-kernel defines a bounded operator on $L^p$, and it is the extension of $[b, T]$. For $\varepsilon \to 0$ and $R \to \infty$ the operators of $k_3$ converge to it in norm. So it is compact.
:::

For the larger space the corollary fails. Let $b(x) = \sin x$ on the line. As $b$ has the period $2\pi$ and $H$ commutes with translations, $[b, H]$ commutes with the translation by $2 \pi$. It is not $0$ by @prop:hbm-commutator-converse, because $\lVert b \rVert_{\mathrm{BMO}} > 0$. Let $f \in L^\infty_c$ with $g = [b, H] f \ne 0$, and let $f_k(x) = f(x - 2 \pi k)$. The sequence $(f_k)$ is bounded in $L^p$, and $[b, H] f_k = g(\cdot - 2\pi k)$. For $|k - l| \to \infty$ the norm of $g(\cdot - 2 \pi k) - g(\cdot - 2 \pi l)$ in $L^p$ tends to $2^{1/p} \lVert g \rVert_p$. So no subsequence converges, and $[b, H]$ is not compact.

With the definition of VMO that we use, the converse of @cor:hbm-compact is true: if $[b, H]$ is compact on $L^2(\mathbb{R})$, then $b \in \mathrm{VMO}(\mathbb{R})$ [@uchiyama1978]. @exr:hbm-compact-converse gives a proof of the three limits.

::: check chk:hbm-commutator
1. What is $[b, T]$ for $T = I$? Is this in agreement with @lem:hbm-commutator-sharp?
2. Why does the proof of @thm:hbm-commutator begin with bounded $b$?
3. Show that $\log |x|$ is not in $\mathrm{VMO}(\mathbb{R})$.
:::
