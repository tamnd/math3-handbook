---
title: No stationary point
---

## Phase and amplitude

::: definition def:hos-oscillatory-integral (Oscillatory integral) {lean="none: new; Mathlib has the Fourier integral but no general phase"}
Let $U \subseteq \mathbb{R}^n$ be open, let $\varphi \colon U \to \mathbb{R}$ be smooth, and let $a \in C_c^\infty(U)$ have complex values. The integral
$$ I(\lambda) = \int_U e^{i\lambda\varphi(x)} \, a(x) \, dx \qquad (\lambda > 0) $$ {#eq:hos-integral}
is an **oscillatory integral** with the *phase* $\varphi$ and the *amplitude* $a$. A point $x$ with $\nabla\varphi(x) = 0$ is a *critical point* or stationary point of $\varphi$.
:::

Many books call @eq:hos-integral an oscillatory integral of the first kind. Section 10.8 treats those of the second kind, which are operators. Always $|I(\lambda)| \le \lVert a \rVert_1$. The question is how fast $I(\lambda)$ falls for $\lambda \to \infty$.

The phase $\varphi(x) = -2\pi x \cdot \omega$ with a unit vector $\omega$ gives $I(\lambda) = \hat a(\lambda\omega)$. Its gradient is never $0$. As $a$ is a Schwartz function, $\hat a(\lambda\omega)$ falls faster than each power of $\frac1\lambda$. The next theorem says that this holds for each phase with no critical point.

::: theorem thm:hos-nonstationary (Nonstationary phase) {lean="none: new; Mathlib has only the lemma of Riemann and Lebesgue for linear phases"}
In @def:hos-oscillatory-integral let $\nabla\varphi \ne 0$ on the support of $a$. Then for each $N \ge 0$ there is a constant $C_N$ with
$$ |I(\lambda)| \le C_N \, \lambda^{-N} \qquad (\lambda > 0) . $$ {#eq:hos-nonstationary}
Let $K \subset U$ be compact and let $B, c > 0$. One constant $C_N$ holds for all phases and amplitudes with $\operatorname{supp} a \subseteq K$, with $|\nabla\varphi| \ge c$ on $\operatorname{supp} a$, and with derivatives of $\varphi$ up to order $N + 1$ and of $a$ up to order $N$ that are bounded by $B$ on $K$.
:::

The idea is the one of Section 10.1. The function $e^{i\lambda\varphi}$ is $\frac1\lambda$ times a derivative of itself in the direction of $\nabla\varphi$. So each integration by parts gives one factor $\frac1\lambda$. This is the method of **nonstationary phase**.

::: proof
On the open set where $\nabla\varphi \ne 0$ let $v = \frac{\nabla\varphi}{|\nabla\varphi|^2}$. This vector field is smooth, and $v \cdot \nabla\varphi = 1$. So $v \cdot \nabla e^{i\lambda\varphi} = i\lambda \, e^{i\lambda\varphi}$. The field $a v$ is smooth with support in $\operatorname{supp} a$, and we extend it by $0$. Integration by parts in each variable has no boundary terms, because $av$ has compact support. It gives
$$ I(\lambda) = \frac{1}{i\lambda} \int a \, v \cdot \nabla e^{i\lambda\varphi} \, dx = \frac1\lambda \int e^{i\lambda\varphi} \, Da \, dx , \qquad Da = i \operatorname{div}(a v) . $$ {#eq:hos-parts}
The function $Da$ is again in $C_c^\infty(U)$ with support in $\operatorname{supp} a$. So we can repeat the step. After $N$ steps
$$ I(\lambda) = \lambda^{-N} \int e^{i\lambda\varphi} \, D^N a \, dx , \qquad |I(\lambda)| \le \lambda^{-N} \, \lVert D^N a \rVert_1 . $$

For the last statement we look at $D^N a$. By the rules for products and quotients it is a sum of products of derivatives of $a$ of order at most $N$, of derivatives of $\varphi$ of order at most $N + 1$, and of powers of $|\nabla\varphi|^{-2}$. The number of terms depends only on $n$ and $N$. On $\operatorname{supp} a$ each factor is bounded in terms of $B$ and $c$, and outside the support $D^N a = 0$. So $\lVert D^N a \rVert_1$ is at most a constant that depends only on $n$, $N$, $|K|$, $B$ and $c$.
:::

## The amplitude must be smooth

By @eq:hos-linear the function $1_{[-1, 1]}$ as an amplitude gives only the decay $\frac1\lambda$, although the phase $x$ has no critical point. At the jumps $\pm 1$ the integration by parts has boundary terms of the size $\frac1\lambda$. For an amplitude in $L^1$ and a linear phase the integral still tends to $0$ (@thm:ftr-riemann-lebesgue), but with no rate.

::: example ex:hos-corner (An amplitude with a corner)
Let $n = 1$, $\varphi(x) = x$ and $a(x) = \max(1 - |x|, 0)$. Two integrations by parts give
$$ \int a(x) \, e^{i\lambda x} \, dx = \frac{2 (1 - \cos\lambda)}{\lambda^2} . $$ {#eq:hos-corner}
The first step has no boundary term, because $a$ is continuous. In the second step the jumps of $a'$ remain. So a jump in the derivative of order $k$ costs the decay beyond $\lambda^{-k-1}$.
:::

## Only the critical points count

The theorem has a consequence that we use in each of the next sections. We cut an amplitude into a part near the critical points and a part far from them. For this we need smooth cutoff functions. Let $K$ be compact and let $V_1, \dots, V_m$ be open sets that cover $K$. Then there are functions
$$ \eta_j \in C_c^\infty(V_j) , \qquad 0 \le \eta_j \le 1 , \qquad \eta_1 + \dots + \eta_m = 1 \ \text{ on } K . $$ {#eq:hos-partition}
To see this, take a compact set $K'$ that contains all points with a distance at most $\delta$ from $K$ and is still covered. @prop:rmk-partition-unity gives continuous functions $h_j$ with these properties for $K'$. Then $\eta_j = h_j * \rho_\varepsilon$ is smooth for a mollifier $\rho$ (@prop:lcvx-bump). For small $\varepsilon < \delta$ its support lies in $V_j$, and the sum is $1$ on $K$.

::: corollary cor:hos-localization (Localization) {lean="none: new; Mathlib has no asymptotics of integrals with a general phase"}
Let $a, b \in C_c^\infty(U)$ be equal in a neighborhood of each critical point of $\varphi$. Then for each $N$ the integrals @eq:hos-integral with the amplitudes $a$ and $b$ differ by at most $C_N \lambda^{-N}$.
:::

::: proof
The function $a - b$ is $0$ in a neighborhood of each critical point. So its support has no critical point, and @thm:hos-nonstationary holds for $a - b$.
:::

::: check chk:hos-nonstationary
1. Compute $Da$ for $n = 1$ and $\varphi(x) = x$, and check @eq:hos-parts.
2. The phase $\varphi(x) = x^3 + x$ has no critical point on $\mathbb{R}$. For which amplitudes does @thm:hos-nonstationary apply?
3. Let $\varphi_s(x) = sx$ on $\mathbb{R}$ with $0 < s \le 1$, and fix $a \in C_c^\infty(\mathbb{R})$ with $\int a \, dx \ne 0$. Why is there no constant $C_1$ that holds for all $s$?
:::
