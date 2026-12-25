---
title: Complete statistics
---

A sufficient statistic can hold a part whose law does not depend on $\theta$. In the uniform family of @ex:smod-uniform-interval the range $R = X_{(n)} - X_{(1)}$ is a function of the minimal statistic, and its law is the same for every $\theta$. Then $R - E_\theta R$ is a function of the statistic with mean $0$ for all $\theta$. A complete statistic has no such function.

::: definition def:smod-complete (Complete and boundedly complete)
Let $T$ be a statistic with values in a measurable space $\mathcal{T}$. It is [[complete-statistic|complete]] for the model if for every measurable $\varphi \colon \mathcal{T} \to \mathbb{R}$ with $E_\theta \lvert \varphi(T) \rvert < \infty$ for all $\theta$
$$ E_\theta \, \varphi(T) = 0 \ \text{ for all } \theta \quad \text{implies} \quad \varphi(T) = 0 \ P_\theta\text{-almost surely for all } \theta . $$ {#eq:smod-complete}
It is a **boundedly complete statistic** if @eq:smod-complete holds for every bounded measurable $\varphi$.
:::

If $T$ is complete, two functions of $T$ with the same mean for all $\theta$ are equal almost surely. Chapter 3 builds best unbiased estimators on this fact, as in @thm:pest-lehmann-scheffe. A larger model has more conditions on $\varphi$. So a larger model helps completeness, while it makes sufficiency harder.

## Families with an open set of parameters

::: lemma lem:smod-laplace (Transforms on an open set) {lean="none: Mathlib has MeasureTheory.Measure.ext_of_complexMGF_eq only on the line"}
Let $\nu_1$ and $\nu_2$ be measures on the Borel sets of $\mathbb{R}^k$, and let $O \subseteq \mathbb{R}^k$ be open and not empty. If
$$ \int e^{\langle \eta, t \rangle} \, \nu_1(dt) = \int e^{\langle \eta, t \rangle} \, \nu_2(dt) < \infty \qquad \text{for all } \eta \in O , $$
then $\nu_1 = \nu_2$.
:::

::: proof
Choose $\eta_0 \in O$ and $r > 0$ with $\eta_0 + u \in O$ for $\lvert u \rvert < r$. Let $c$ be the common value of the integrals at $\eta_0$. If $c = 0$, both measures are $0$. Otherwise $Q_i(dt) = \frac1c e^{\langle \eta_0, t \rangle} \nu_i(dt)$ are probability measures with
$$ \int e^{\langle u, t \rangle} \, Q_1(dt) = \int e^{\langle u, t \rangle} \, Q_2(dt) < \infty \qquad (\lvert u \rvert < r) . $$ {#eq:smod-tilt}
Fix any $u \ne 0$ in $\mathbb{R}^k$ and look at the real variable $\langle u, t \rangle$ under $Q_1$ and under $Q_2$. By @eq:smod-tilt its two moment generating functions are finite and equal at every $s$ with $\lvert s \rvert < r/\lvert u \rvert$. By @prop:chf-mgf-uniqueness the two laws of $\langle u, t \rangle$ are equal. So their characteristic functions agree at $1$, that is, $\int e^{\mathrm{i}\langle u, t \rangle} dQ_1 = \int e^{\mathrm{i}\langle u, t \rangle} dQ_2$. This holds for each $u$, so $Q_1 = Q_2$ by @prop:chf-vector-uniqueness. The density $\frac1c e^{\langle \eta_0, t \rangle}$ is positive, so $\nu_1 = \nu_2$.
:::

::: theorem thm:smod-full-rank-complete (Completeness in exponential families) {lean="none: Mathlib has no complete statistics"}
Let $\{P_\eta : \eta \in \Xi_0\}$ be an exponential family as in @def:smod-exponential, and let $\Xi_0$ contain a nonempty open set $O$. Then the statistic $T$ is complete.
:::

::: proof
Let $E_\eta \varphi(T) = 0$ for all $\eta \in \Xi_0$, and let $\varphi^+$ and $\varphi^-$ be the positive and the negative part of $\varphi$. Define measures on $\mathbb{R}^k$ by $\nu_\pm(B) = \int \varphi^\pm(T) \, \mathbf{1}\{T \in B\} \, h \, d\mu$. For $\eta \in O$
$$ \int e^{\langle \eta, t \rangle} \, \nu_+(dt) - \int e^{\langle \eta, t \rangle} \, \nu_-(dt) = e^{A(\eta)} E_\eta \varphi(T) = 0 , $$
and both integrals are finite, since $E_\eta \lvert \varphi(T) \rvert < \infty$. So $\nu_+ = \nu_-$ by @lem:smod-laplace. But $\nu_-$ is $0$ on $\{\varphi > 0\}$ and $\nu_+$ is $0$ on its complement. Hence both are $0$, and $\varphi(T) = 0$ outside a set $N$ with $\int_N h \, d\mu = 0$, which is null for every $P_\eta$.
:::

So the sum is complete for a Poisson, a binomial or an exponential sample, and $\big( \sum_i X_i, \sum_i X_i^2 \big)$ is complete for the normal laws with both parameters unknown.

## Complete implies minimal

::: theorem thm:smod-bahadur (Bahadur) {lean="none: Mathlib has no sufficient statistics"}
Let $T$ be a statistic with values in $\mathbb{R}^k$. If $T$ is sufficient and boundedly complete, then $T$ is minimal sufficient.
:::

::: proof
Let $U$ be a sufficient statistic, and let $Y = J(T)$ with $J$ from @lem:smod-one-number, so $0 < Y < 1$. Since $U$ is sufficient, $a(U) = E_\theta(Y \mid U)$ is one function $a$ for all $\theta$, namely the integral of $J(T)$ under the kernel of $U$. Since $T$ is sufficient, $b(T) = E_\theta(a(U) \mid T)$ is one function $b$ for all $\theta$. Then
$$ E_\theta \big( b(T) - J(T) \big) = E_\theta \, a(U) - E_\theta Y = 0 \qquad \text{for all } \theta . $$
The function $b - J$ is bounded, so $b(T) = J(T) = Y$ almost surely. Compute $E_\theta(Y a(U))$ in two ways, by conditioning on $U$ and by conditioning on $T$:
$$ E_\theta(Y a(U)) = E_\theta(a(U)^2) , \qquad E_\theta(Y a(U)) = E_\theta(Y b(T)) = E_\theta(Y^2) . $$
Therefore $E_\theta (Y - a(U))^2 = E_\theta Y^2 - 2 E_\theta(Y a(U)) + E_\theta(a(U)^2) = 0$, so $Y = a(U)$ almost surely under each $P_\theta$. Then $T = K(Y) = K(a(U))$, with $K$ set to $0$ outside $(0, 1)$. So $T$ is a function of $U$.
:::

This is **Bahadur's theorem**. The converse is false.

::: example ex:smod-minimal-not-complete (Minimal and not boundedly complete)
By @ex:smod-normal-curve the pair $\big( \sum_i X_i, \sum_i X_i^2 \big)$ is minimal for $N(\theta, \theta^2)$ with $\theta > 0$ and $n \ge 2$. We have $E_\theta \sum_i X_i^2 = 2n\theta^2$ and $E_\theta \big( \sum_i X_i \big)^2 = n\theta^2 + n^2\theta^2$. So $(n + 1) \sum_i X_i^2 - 2 \big( \sum_i X_i \big)^2$ has the mean $0$ for all $\theta$, and the pair is not complete. This function is not bounded. But take
$$ V = \frac{\big( \sum_i X_i \big)^2}{\sum_i X_i^2} , \qquad 0 \le V \le n . $$
Write $X_i = \theta Z_i$ with $Z_i$ from $N(1, 1)$. The factor $\theta$ cancels in $V$, so the law of $V$ does not depend on $\theta$. The function $V - E V$ is bounded, it has the mean $0$, and it is not $0$. So the pair is not even boundedly complete.
:::

## All laws with a density

If nothing is known about the law beyond a density, the ordered sample is complete.

::: theorem thm:smod-order-complete (The ordered sample is complete) {lean="none: Mathlib has no complete statistics"}
Let $\mathcal{P}$ be a family of laws on $\mathbb{R}$ with densities with respect to Lebesgue measure. Suppose that $\mathcal{P}$ contains every law $Q_\eta$, $\eta \in \mathbb{R}^n$, with a density in proportion to
$$ \exp\big( \eta_1 x + \eta_2 x^2 + \cdots + \eta_n x^n - x^{2n} \big) . $$ {#eq:smod-power-family}
For a sample of size $n$ from an unknown law in $\mathcal{P}$ the ordered sample is sufficient and complete.
:::

::: proof
It is sufficient by @ex:smod-ordered. The function in @eq:smod-power-family is integrable for every $\eta$, since $x^{2n}$ grows faster than the other terms. So samples from the laws $Q_\eta$ form an exponential family with the parameter set $\mathbb{R}^n$ and the statistic $W = (W_1, \ldots, W_n)$, $W_j = \sum_i x_i^j$. By @thm:smod-full-rank-complete $W$ is complete for it.

*The power sums fix the ordered sample.* Let $P(z) = \prod_{i=1}^n (1 - x_i z) = \sum_{j=0}^n c_j z^j$. For small $\lvert z \rvert$ the geometric series gives
$$ \frac{P'(z)}{P(z)} = -\sum_{i=1}^n \frac{x_i}{1 - x_i z} = -\sum_{j \ge 1} W_j \, z^{j - 1} . $$
Multiply by $P(z)$ and compare the coefficients of $z^{j-1}$: $c_0 = 1$ and $j c_j = -\sum_{i=1}^{j} W_i \, c_{j-i}$ for $1 \le j \le n$. So $W$ fixes $c_1, \ldots, c_n$ one after the other, hence it fixes $P$. The zeros of $P$ are the numbers $1/x_i$ with $x_i \ne 0$, with multiplicity, and the other $x_i$ are $0$. So the continuous map from the ordered sample to $W$ is one-to-one on the closed set $\{x_1 \le \cdots \le x_n\}$, and by @lem:smod-inverse the ordered sample is $G(W)$ with a measurable $G$.

Now let $\varphi$ of the ordered sample have the mean $0$ under all laws in $\mathcal{P}$. Under the laws $Q_\eta$ this function is $\varphi(G(W))$, and $W$ is complete. So the set $N \subseteq \mathbb{R}^n$ of the samples for which $\varphi$ is not $0$ is null for $Q_\eta$. The joint density of a sample from $Q_\eta$ is positive on $\mathbb{R}^n$, so $N$ has Lebesgue measure $0$. Each law in $\mathcal{P}$ has a density, so $N$ is null for every law in $\mathcal{P}$.
:::

The theorem holds for the family of all laws with a density, for the family of all laws with a continuous positive density, and for all laws with a density and finite moments.

::: check chk:smod-completeness
1. Let $X$ take the values $-1, 0, 1$ with the chances $\theta, 1 - 2\theta, \theta$, for $0 < \theta < \frac12$. Is $X$ complete? Is $\lvert X \rvert$ complete?
2. Where does the proof of @thm:smod-bahadur use that $T$ is sufficient, and where that $U$ is?
3. For $n = 2$ find $x_1 \le x_2$ from $W_1 = 3$ and $W_2 = 5$ with the polynomial $P$.
:::
