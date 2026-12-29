---
title: Integral functionals
---

The entropy of a probability density $u$ on $[0, 1]$ is $\int_0^1 u \log u \, d\omega$. It is built from the convex function $\xi \log \xi$, whose conjugate is $e^{\eta - 1}$. Is its conjugate $\int_0^1 e^{v - 1} \, d\omega$? In this section we prove that the conjugate of an integral is the integral of the conjugate, under hypotheses that fit many examples.

## The setting

Let $(\Omega, \mathcal{A}, \mu)$ be a finite measure space, $m \ge 1$, and $1 \le p < \infty$. Let $q = \frac{p}{p - 1}$, with $q = \infty$ for $p = 1$. Write $L^p$ and $L^q$ for the spaces $L^p(\mu; \mathbb{R}^m)$ and $L^q(\mu; \mathbb{R}^m)$. By Hölder's inequality the form $\langle u, v \rangle = \int u \cdot v \, d\mu$ is defined, and it makes $(L^p, L^q)$ a dual pair: for $u \ne 0$ the bounded map $v = u / (1 + \lvert u \rvert)$ gives $\langle u, v \rangle > 0$, and similarly for $v \ne 0$. By @thm:refl-lp-dual and @thm:refl-l1-dual, applied to each coordinate, $L^q$ is the norm dual of $L^p$, so $\Gamma_0(L^p)$ is the same for the norm and for $\sigma(L^p, L^q)$. Since $\mu$ is finite, $L^p$ and $L^q$ contain the bounded measurable maps.

The integrand $\varphi \colon \Omega \times \mathbb{R}^m \to (-\infty, +\infty]$ satisfies one of two hypotheses.

- (H1) $\varphi(\omega, \xi) = \varphi_0(\xi)$ with one $\varphi_0 \in \Gamma_0(\mathbb{R}^m)$.
- (H2) For each $\xi$ the function $\varphi(\cdot, \xi)$ is measurable and integrable, and for each $\omega$ the function $\varphi(\omega, \cdot)$ is finite and convex.

The conjugate integrand is $\varphi^*(\omega, \eta) = \sup_\xi (\xi \cdot \eta - \varphi(\omega, \xi))$.

::: definition def:lcvf-integral-functional (Convex integral functional) {lean="none: the statement is left to a later pass"}
For a measurable $u \colon \Omega \to \mathbb{R}^m$ let $\alpha(\omega) = \varphi(\omega, u(\omega))$. Its integral is $+\infty$ if $\int \alpha_+ \, d\mu = \infty$, and $\int \alpha_+ \, d\mu - \int \alpha_- \, d\mu \in [-\infty, \infty)$ otherwise. The **convex integral functional** of $\varphi$ is $I_\varphi(u) = \int \varphi(\omega, u(\omega)) \, d\mu(\omega)$ on $L^p$, and $I_{\varphi^*}$ on $L^q$ is defined in the same way.
:::

So the value is $+\infty$ when both parts have an infinite integral. The integrals make sense, because $\alpha$ is measurable.

- Under (H1), $\varphi_0$ and $\varphi_0^*$ have closed sublevel sets, so they are Borel functions.
- Under (H2) each $\varphi(\omega, \cdot)$ is convex and finite on $\mathbb{R}^m$, so it is continuous. Take measurable maps $u_k$ with finitely many values that converge to $u$ at each point. If $u_k = \xi_j$ on $A_j$, then $\varphi(\omega, u_k(\omega)) = \sum_j 1_{A_j}(\omega) \varphi(\omega, \xi_j)$ is measurable. By continuity in $\xi$ these functions converge to $\alpha$, so $\alpha$ is measurable.
- Under (H2), $\varphi^*(\omega, \eta) = \sup_{\xi \in \mathbb{Q}^m} (\xi \cdot \eta - \varphi(\omega, \xi))$ by continuity. So $\varphi^*(\cdot, v(\cdot))$ is a countable supremum of measurable functions.

The negative parts are integrable in most cases. Under (H1) an affine minorant $\xi \cdot a - c$ of $\varphi_0$ gives $\varphi_0(u) \ge -\lvert a \rvert \lvert u \rvert - c$, so $I_\varphi > -\infty$, and in the same way $I_{\varphi^*} > -\infty$. Under (H2) the choice $\xi = 0$ gives $\varphi^*(\omega, \eta) \ge -\varphi(\omega, 0)$, so again $I_{\varphi^*} > -\infty$. But $I_\varphi$ can take the value $-\infty$. On $\Omega = [0, 1]$ with $p = 1$ let $\varphi(\omega, \xi) = -\omega^{-1/2} \xi$ and $u(\omega) = \omega^{-1/2}$. Then $u \in L^1$ and $\varphi(\omega, u(\omega)) = -\omega^{-1}$, so $I_\varphi(u) = -\infty$.

## The conjugate of an integral functional

::: theorem thm:lcvf-integral-conjugate (Conjugate of an integral functional) {lean="none: the statement is left to a later pass"}
Let $\varphi$ satisfy (H1) or (H2).

1. For each $v \in L^q$, $(I_\varphi)^*(v) = I_{\varphi^*}(v)$, where the conjugate is taken for the dual pair $(L^p, L^q)$.
2. If $I_{\varphi^*}(v_0) < \infty$ for some $v_0 \in L^q$, then $I_\varphi \in \Gamma_0(L^p)$, and $I_\varphi = (I_{\varphi^*})^*$. Under (H1) such a $v_0$ always exists.
:::

::: proof
Plan: the inequality $\le$ is Fenchel-Young at each point. For $\ge$, we take at each point the best of finitely many constant values, and then a limit by monotone convergence.

Fix $v \in L^q$. For $\le$ we may assume $I_{\varphi^*}(v) < \infty$. Then $\varphi^*(\cdot, v)$ is integrable, since its negative part is integrable. For $u \in L^p$ the Fenchel-Young inequality at each point gives $\varphi(\omega, u(\omega)) \ge u(\omega) \cdot v(\omega) - \varphi^*(\omega, v(\omega))$. The right side is integrable, so $I_\varphi(u) > -\infty$. If $I_\varphi(u) < \infty$, we integrate and get $\langle u, v \rangle - I_\varphi(u) \le I_{\varphi^*}(v)$. If $I_\varphi(u) = \infty$, the left side is $-\infty$. So $(I_\varphi)^*(v) \le I_{\varphi^*}(v)$.

For $\ge$ we need a countable set $\{ \xi_1, \xi_2, \dots \}$ with $\varphi^*(\omega, \eta) = \sup_k (\xi_k \cdot \eta - \varphi(\omega, \xi_k))$ and $\varphi(\omega, \xi_k)$ finite. Under (H2) we take an enumeration of $\mathbb{Q}^m$. Under (H1) we take $\xi_k$ such that the points $(\xi_k, \varphi_0(\xi_k))$ are dense in the graph of $\varphi_0$ over $\operatorname{dom} \varphi_0$. A subset of $\mathbb{R}^{m+1}$ has a countable dense subset, so these points exist. They approximate each $\xi \in \operatorname{dom} \varphi_0$ together with the value $\varphi_0(\xi)$, so the supremum over them is $\varphi_0^*$.

Let $a_k(\omega) = \xi_k \cdot v(\omega) - \varphi(\omega, \xi_k)$, an integrable function, and $\psi_N = \max_{k \le N} a_k$. Let $k_N(\omega)$ be the smallest $k \le N$ with $a_k(\omega) = \psi_N(\omega)$. The set $\{ k_N = j \}$ is the set where $a_j > a_i$ for $i < j$ and $a_j \ge a_i$ for $j < i \le N$, so it is measurable. Put $u_N(\omega) = \xi_{k_N(\omega)}$. It takes finitely many values on measurable sets, so $u_N \in L^p$. Also $\varphi(\cdot, u_N) = \sum_{j \le N} 1_{\{ k_N = j \}} \varphi(\cdot, \xi_j)$ is integrable, and $u_N \cdot v - \varphi(\cdot, u_N) = \psi_N$. So
$$ (I_\varphi)^*(v) \ge \langle u_N, v \rangle - I_\varphi(u_N) = \int \psi_N \, d\mu . $$
The functions $\psi_N - \psi_1 \ge 0$ increase to $\varphi^*(\cdot, v) - \psi_1$. By the [[monotone-convergence-theorem|monotone convergence theorem]] (@thm:mct-monotone), $\int \psi_N \, d\mu \to \int \psi_1 \, d\mu + \int (\varphi^*(\cdot, v) - \psi_1) \, d\mu = I_{\varphi^*}(v)$. This holds also when the limit is $+\infty$. So $(I_\varphi)^*(v) \ge I_{\varphi^*}(v)$.

For part 2, let $\beta(\omega) = \varphi^*(\omega, v_0(\omega))$, which is integrable. Fenchel-Young gives $\tilde\varphi(\omega, \xi) = \varphi(\omega, \xi) - \xi \cdot v_0(\omega) + \beta(\omega) \ge 0$, and $I_\varphi(u) = I_{\tilde\varphi}(u) + \langle u, v_0 \rangle - \int \beta \, d\mu$. The middle term is continuous on $L^p$. So it is enough to show that $I_{\tilde\varphi}$ is lower semicontinuous for the norm. Let $u_k \to u$ in $L^p$, and pass to a subsequence along which $I_{\tilde\varphi}(u_k)$ tends to $\liminf_k I_{\tilde\varphi}(u_k)$. A further subsequence converges at almost every point (@prop:lsp-riesz-subsequence). Each $\varphi(\omega, \cdot)$ is lower semicontinuous, and [[fatou-lemma|Fatou's lemma]] (@thm:mct-fatou) gives $I_{\tilde\varphi}(u) \le \liminf_k I_{\tilde\varphi}(u_k)$. The integrand is convex in $\xi$, and $I_\varphi > -\infty$, so $I_\varphi$ is convex. It is proper, since $I_\varphi(0) < \infty$ under (H2), and $I_\varphi(\xi_1) < \infty$ for the constant map $\xi_1$ under (H1). So $I_\varphi \in \Gamma_0(L^p)$, and $I_\varphi = (I_\varphi)^{**} = (I_{\varphi^*})^*$ by part 1 and @thm:lcvf-fenchel-moreau. Under (H1) take $v_0$ constant, equal to a point of $\operatorname{dom} \varphi_0^*$.
:::

The example $\varphi(\omega, \xi) = -\omega^{-1/2} \xi$ above shows that part 2 needs some $v_0$. Here $\varphi^*(\omega, \eta)$ is $0$ for $\eta = -\omega^{-1/2}$ and $+\infty$ otherwise. No $v \in L^\infty$ equals $-\omega^{-1/2}$ almost everywhere, so $I_{\varphi^*} \equiv +\infty$. The functional $I_\varphi$ is not lower semicontinuous. For a bounded $w$ the value $I_\varphi(w)$ is finite. But $w + \frac1k u \to w$ in $L^1$ with $u = \omega^{-1/2}$, and $I_\varphi(w + \frac1k u) = -\infty$ for each $k$.

::: example ex:lcvf-entropy (Entropy)
Let $\Omega = [0, 1]$ with the Lebesgue measure, $p = 1$, and $\varphi_0(\xi) = \xi \log \xi$, with $0 \log 0 = 0$ and $+\infty$ for $\xi < 0$. This is (H1), and $\varphi_0^*(\eta) = e^{\eta - 1}$. So the conjugate of the entropy $I_\varphi(u) = \int_0^1 u \log u \, d\omega$ is $\int_0^1 e^{v - 1} \, d\omega$ on $L^\infty$. For $v = 1$ on $[0, \frac12]$ and $v = 0$ elsewhere, it is $\frac12 (1 + e^{-1}) = 0.6839$. The best $u$ is $e^{v - 1}$ at each point, that is, $1$ on $[0, \frac12]$ and $e^{-1}$ elsewhere. For the density $u = 2$ on $[0, \frac12]$ and $0$ elsewhere, the entropy is $I_\varphi(u) = \log 2 = 0.6931$.
:::

## Normal integrands

Neither hypothesis covers a constraint that moves with $\omega$, such as $\varphi(\omega, \xi) = \iota_{[-r(\omega), r(\omega)]}(\xi)$ with $m = 1$ and a measurable $r \ge 0$. Normal integrands cover it. A function $f \colon \Omega \times \mathbb{R}^m \to \overline{\mathbb{R}}$ is a normal integrand if the map $\omega \mapsto \operatorname{epi} f(\omega, \cdot)$ has closed values and is measurable [@rockafellar1998, Def. 14.27]. Then $f(\cdot, u(\cdot))$ is measurable for measurable $u$ [@rockafellar1998, Prop. 14.28], and $f^*$ is again a normal integrand [@rockafellar1998, Thm. 14.50]. Rockafellar proved the following result [@rockafellar1968, Thm. 2], and we state it without proof.

Let $L$ and $L^*$ be spaces of measurable maps $\Omega \to \mathbb{R}^m$ in duality by $\int u \cdot v \, d\mu$. Let both be decomposable: each contains the bounded measurable maps that vanish off a set of finite measure. Each also contains $1_E u$ for each $u$ in it and each $E$ of finite measure. Let $f$ be a normal convex integrand with $f(\cdot, u(\cdot))$ integrable for at least one $u \in L$, and $f^*(\cdot, v(\cdot))$ integrable for at least one $v \in L^*$. Then $I_f$ on $L$ and $I_{f^*}$ on $L^*$ are proper convex functions, and each is the conjugate of the other. The paper uses an earlier form of the definition of a normal convex integrand. The commentary to Chapter 14 of @rockafellar1998 tells how the forms were reconciled.

The spaces $L^p$ and $L^q$ are decomposable, and $u = 0$, $v = 0$ give integrable functions for the moving interval. So the indicator of the set $\{ u \in L^p : \lvert u \rvert \le r \text{ a.e.} \}$ has the conjugate $\int r \lvert v \rvert \, d\mu$ on $L^q$.

::: check chk:lcvf-integral
(a) Let $\varphi_0(\xi) = \frac12 \lvert \xi \rvert^2$ and $p = 2$. Find $(I_\varphi)^*$ on $L^2$, and compare it with the table of @sec:lcvf-conjugate. (b) Let $m = 1$, $p = 1$ and $\varphi_0(\xi) = \lvert \xi \rvert$. Find $(I_\varphi)^*$ on $L^\infty$, and compare it with the second row of the table.
:::
