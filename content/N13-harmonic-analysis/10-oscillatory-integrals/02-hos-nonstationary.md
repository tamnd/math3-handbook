---
title: No stationary point
---

## Phase and amplitude

::: definition def:hos-oscillatory-integral (Oscillatory integral) {lean="none: new; Mathlib has the Fourier integral but no general phase"}
Let $U \subseteq \mathbb{R}^n$ be open, let $\varphi \colon U \to \mathbb{R}$ be smooth, and let $a \in C_c^\infty(U)$ have complex values. The integral
$$ I(\lambda) = \int_U e^{i\lambda\varphi(x)} \, a(x) \, dx \qquad (\lambda > 0) $$ {#eq:hos-integral}
is an **oscillatory integral** with the *phase* $\varphi$ and the *amplitude* $a$. A point $x$ with $\nabla\varphi(x) = 0$ is a *critical point* or stationary point of $\varphi$.
:::

Section 10.8 treats operators of this kind. Always $|I(\lambda)| \le \lVert a \rVert_1$. The question is how fast $I(\lambda)$ falls for $\lambda \to \infty$.

The phase $-2\pi x \cdot \omega$ with a unit vector $\omega$ gives $I(\lambda) = \hat a(\lambda\omega)$, and this falls faster than each power of $\frac1\lambda$. The next theorem says the same for each phase with no critical point.

::: theorem thm:hos-nonstationary (Nonstationary phase) {lean="none: new; Mathlib has only the lemma of Riemann and Lebesgue for linear phases"}
In @def:hos-oscillatory-integral let $\nabla\varphi \ne 0$ on the support of $a$. Then for each $N \ge 0$ there is a constant $C_N$ with
$$ |I(\lambda)| \le C_N \, \lambda^{-N} \qquad (\lambda > 0) . $$
Let $K \subset U$ be compact and let $B, c > 0$. Take all $\varphi$ and $a$ with $\operatorname{supp} a \subseteq K$ and $|\nabla\varphi| \ge c$ on $\operatorname{supp} a$ for which the derivatives of $\varphi$ up to order $N + 1$ and of $a$ up to order $N$ are at most $B$ on $K$. One constant $C_N$ holds for all of them.
:::

As in Section 10.1, $e^{i\lambda\varphi}$ is $\frac1\lambda$ times a derivative of itself. So each integration by parts gives one factor $\frac1\lambda$. This is the method of **nonstationary phase**.

::: proof
On the open set where $\nabla\varphi \ne 0$ let $v = \frac{\nabla\varphi}{|\nabla\varphi|^2}$. This vector field is smooth, and $v \cdot \nabla\varphi = 1$. So $v \cdot \nabla e^{i\lambda\varphi} = i\lambda \, e^{i\lambda\varphi}$. The field $a v$ is smooth with support in $\operatorname{supp} a$, and we extend it by $0$. Integration by parts in each variable has no boundary terms, because $av$ has compact support. It gives
$$ I(\lambda) = \frac{1}{i\lambda} \int a \, v \cdot \nabla e^{i\lambda\varphi} \, dx = \frac1\lambda \int e^{i\lambda\varphi} \, Da \, dx , \qquad Da = i \operatorname{div}(a v) . $$ {#eq:hos-parts}
The function $Da$ is again in $C_c^\infty(U)$ with support in $\operatorname{supp} a$. So we can repeat the step. After $N$ steps $I(\lambda) = \lambda^{-N} \int e^{i\lambda\varphi} \, D^N a \, dx$, so $|I(\lambda)| \le \lambda^{-N} \, \lVert D^N a \rVert_1$.

For the last statement we look at $D^N a$. By the rules for products and quotients it is a sum of products. The factors are derivatives of $a$ up to order $N$, derivatives of $\varphi$ up to order $N + 1$, and powers of $|\nabla\varphi|^{-2}$. The number of terms depends only on $n$ and $N$. On $\operatorname{supp} a$ each factor is bounded in terms of $B$ and $c$, and outside the support $D^N a = 0$. So $\lVert D^N a \rVert_1$ is at most a constant that depends only on $n$, $N$, $|K|$, $B$ and $c$.
:::

## The amplitude must be smooth

By @eq:hos-linear the amplitude $1_{[-1, 1]}$ gives only the decay $\frac1\lambda$, because the integration by parts has boundary terms at the jumps. For an amplitude in $L^1$ and a linear phase the integral still tends to $0$ (@thm:ftr-riemann-lebesgue), but with no rate.

## Only the critical points count

We will often cut an amplitude into a part near the critical points and a part far from them. Let $K$ be compact and let $V_1, \dots, V_m$ be open sets that cover $K$. Then there are functions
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
3. Show that $\int_{-1}^1 (1 - |x|) \, e^{i\lambda x} \, dx = 2\lambda^{-2} (1 - \cos\lambda)$. What does the corner of the amplitude cost?
4. Let $\varphi_s(x) = sx$ on $\mathbb{R}$ with $0 < s \le 1$, and fix $a \in C_c^\infty(\mathbb{R})$ with $\int a \, dx \ne 0$. Why is there no constant $C_1$ that holds for all $s$?
:::
