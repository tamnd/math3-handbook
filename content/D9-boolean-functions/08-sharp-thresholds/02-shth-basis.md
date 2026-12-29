---
title: The biased cube and its Fourier basis
---

On the fair cube of Chapter 1 the characters $\chi_S(x) = \prod_{i \in S} x_i$ form an orthonormal basis. For biased bits they do not. Take one bit $b \in \{0, 1\}$ with $\Pr[b = 1] = p = \frac{1}{4}$. Its mean is $\frac{1}{4}$ and its variance is $p(1 - p) = \frac{3}{16}$. Shift and scale it: the function $\varphi(b) = (b - p)/\sqrt{p(1 - p)}$ has $\varphi(1) = \sqrt{3}$ and $\varphi(0) = -1/\sqrt{3}$. Its mean is $\frac{1}{4} \sqrt{3} - \frac{3}{4} \cdot \frac{1}{\sqrt{3}} = 0$, and its second moment is $\frac{1}{4} \cdot 3 + \frac{3}{4} \cdot \frac{1}{3} = 1$. The pair $1, \varphi$ is an orthonormal basis of the functions of one bit. Products of such functions do the same on $n$ bits.

## The basis

In this section $0 < p < 1$ is fixed, and $\sigma = \sqrt{p(1 - p)} > 0$. Each point of $\{0, 1\}^n$ has positive mass under $\mu_p$. So $\langle f, g \rangle = \mathbb{E}_{\mu_p}[f g]$ is an inner product on the real functions on $\{0, 1\}^n$, a space of dimension $2^n$.

::: definition def:shth-basis (The $p$-biased Fourier basis) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $0 < p < 1$ and $\sigma = \sqrt{p(1 - p)}$. For $b \in \{0, 1\}$ put $\varphi(b) = (b - p)/\sigma$. For $S \subseteq [n]$ put $\varphi_S(x) = \prod_{i \in S} \varphi(x_i)$, with $\varphi_\emptyset = 1$. The functions $\varphi_S$ form the **$p$-biased Fourier basis**. For $f \colon \{0, 1\}^n \to \mathbb{R}$, the $p$-biased Fourier coefficient of $f$ at $S$ is $\hat{f}(S) = \mathbb{E}_{\mu_p}[f \varphi_S]$.
:::

The coefficients depend on $p$. When two values of $p$ appear at once, we say which one we use. The values of $\varphi$ are $\varphi(1) = \sqrt{(1 - p)/p}$ and $\varphi(0) = -\sqrt{p/(1 - p)}$, and their difference is $1/\sigma$.

::: proposition prop:shth-basis (Expansion in the biased basis) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $0 < p < 1$, $n \ge 0$ and $f \colon \{0, 1\}^n \to \mathbb{R}$.

1. The $2^n$ functions $\varphi_S$ are orthonormal for $\mu_p$, and $f = \sum_{S \subseteq [n]} \hat{f}(S) \, \varphi_S$.
2. $\mathbb{E}[f^2] = \sum_S \hat{f}(S)^2$, $\mathbb{E}[f] = \hat{f}(\emptyset)$ and $\operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2$.
3. Let $i \in [n]$ and $g_i(x) = \sigma \big( f(x^{i \to 1}) - f(x^{i \to 0}) \big)$. Then $g_i = \sum_{S \ni i} \hat{f}(S) \, \varphi_{S \setminus \{i\}}$, and
$$ \sum_{S \ni i} \hat{f}(S)^2 = \mathbb{E}[g_i^2] = \sigma^2 \, \mathbb{E}\big[ (f(x^{i \to 1}) - f(x^{i \to 0}))^2 \big] . $$
:::

::: proof
Part 1. Under $\mu_p$ the coordinates $x_1, \dots, x_n$ are independent, so the variables $X_i = \varphi(x_i)$ are independent. Each has $\mathbb{E}[X_i] = (p - p)/\sigma = 0$ and $\mathbb{E}[X_i^2] = p(1 - p)/\sigma^2 = 1$. By @ex:infl-multilinear the products $\varphi_S = \prod_{i \in S} X_i$ are orthonormal. Orthonormal vectors are linearly independent, and there are $2^n$ of them in a space of dimension $2^n$. So they form a basis, and the coefficient of $f$ at $\varphi_S$ is $\langle f, \varphi_S \rangle = \hat{f}(S)$. For $n = 0$ the only function is a constant $c = c \, \varphi_\emptyset$.

Part 2. Expand $\mathbb{E}[f^2] = \langle f, f \rangle$ in the orthonormal basis. Also $\mathbb{E}[f] = \langle f, \varphi_\emptyset \rangle = \hat{f}(\emptyset)$, and $\operatorname{Var}(f) = \mathbb{E}[f^2] - \hat{f}(\emptyset)^2$.

Part 3. Split the expansion by whether $S$ contains $i$:

$$ f = a + \varphi(x_i) \, b , \qquad a = \sum_{S \not\ni i} \hat{f}(S) \, \varphi_S , \qquad b = \sum_{S \ni i} \hat{f}(S) \, \varphi_{S \setminus \{i\}} . $$

Neither $a$ nor $b$ depends on $x_i$. So $f(x^{i \to 1}) - f(x^{i \to 0}) = (\varphi(1) - \varphi(0)) \, b(x) = b(x)/\sigma$, and $g_i = b$. The functions $\varphi_{S \setminus \{i\}}$ for $S \ni i$ are distinct members of the basis, so $\mathbb{E}[b^2] = \sum_{S \ni i} \hat{f}(S)^2$.
:::

For $p = \frac{1}{2}$, $\varphi(b) = 2b - 1$ is minus the sign that Chapter 1 gives to the bit $b$. So $\varphi_S = (-1)^{\lvert S \rvert} \chi_S$, and the basis is the set of characters of Chapter 1 up to signs.

## Influence on the biased cube

::: definition def:shth-influence (Influence of a coordinate for biased bits) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A \subseteq \{0, 1\}^n$, $i \in [n]$ and $0 \le p \le 1$. The coordinate $i$ is a pivotal coordinate for $A$ at $x$ if exactly one of the points $x^{i \to 0}$ and $x^{i \to 1}$ is in $A$. The *$p$-biased influence* of $i$ and the *$p$-biased total influence* of $A$ are

$$ \begin{aligned} \operatorname{Inf}_i^{(p)}[A] &= \Pr_{x \sim \mu_p}[i \text{ is a pivotal coordinate for } A \text{ at } x] , \\ \mathbf{I}^{(p)}[A] &= \sum_{i = 1}^n \operatorname{Inf}_i^{(p)}[A] . \end{aligned} $$
:::

Whether $i$ is a pivotal coordinate at $x$ does not depend on $x_i$. So the probability does not change if coordinate $i$ has another bias, a fact that @sec:shth-russo uses. Let $p = \frac{1}{2}$, and let $F$ be $-1$ on $A$ and $1$ off $A$. Then the definition agrees with @def:infl-influence: a change of the bit $i$ changes the value of $F$ exactly when $i$ is a pivotal coordinate. Then $\operatorname{Inf}_i^{(1/2)}[A] = \operatorname{Inf}_i[F]$ and $\mathbf{I}^{(1/2)}[A] = \mathbf{I}[F]$.

::: corollary cor:shth-influence-fourier (Influences and coefficients) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $0 < p < 1$, $\sigma^2 = p(1 - p)$, $A \subseteq \{0, 1\}^n$ and $f = 1_A$. Then

$$ \sum_{S \ni i} \hat{f}(S)^2 = \sigma^2 \operatorname{Inf}_i^{(p)}[A] , \qquad \sum_{S} \lvert S \rvert \, \hat{f}(S)^2 = \sigma^2 \, \mathbf{I}^{(p)}[A] , $$

and $\mu_p(A) (1 - \mu_p(A)) \le \sigma^2 \, \mathbf{I}^{(p)}[A]$.
:::

::: proof
The difference $f(x^{i \to 1}) - f(x^{i \to 0})$ is $\pm 1$ when $i$ is a pivotal coordinate at $x$ and $0$ otherwise. So its square is the indicator of this event, and part 3 of @prop:shth-basis gives the first formula. Sum it over $i$: each $S$ appears once for each of its $\lvert S \rvert$ elements. Last, $\operatorname{Var}(f) = \mu_p(A) - \mu_p(A)^2$, and $\sum_{S \ne \emptyset} \hat{f}(S)^2 \le \sum_S \lvert S \rvert \, \hat{f}(S)^2$.
:::

The last bound is the inequality of Poincaré for biased bits. Chapter 2 proved it in the same form, as @ex:infl-biased after @prop:infl-product. In the notation of that chapter, the product-space influence of @def:infl-product-influence is $\operatorname{Inf}_i[1_A] = \sigma^2 \operatorname{Inf}_i^{(p)}[A]$.

::: example ex:shth-two-of-three (Two of three bits)
Let $A$ be the set of points of $\{0, 1\}^3$ with at least two ones, and $f = 1_A = x_1 x_2 + x_1 x_3 + x_2 x_3 - 2 x_1 x_2 x_3$. Then $\mu_p(A) = 3p^2 (1 - p) + p^3 = 3p^2 - 2p^3$. For $i = 1$, $g_1 = \sigma (x_2 + x_3 - 2 x_2 x_3)$, which is $\sigma$ when $x_2 \ne x_3$ and $0$ otherwise. A bit has $\mathbb{E}[x_j] = p$ and $\mathbb{E}[x_j \varphi(x_j)] = \mathbb{E}[(x_j - p) \varphi(x_j)] = \sigma$. With part 3 of @prop:shth-basis,

$$ \begin{aligned} \hat{f}(\{1\}) &= \mathbb{E}[g_1] = 2\sigma^3 , \qquad \hat{f}(\{1, 2, 3\}) = -2\sigma^3 , \\ \hat{f}(\{1, 2\}) &= \mathbb{E}[g_1 \varphi(x_2)] = \sigma^2 (1 - 2p) . \end{aligned} $$

By symmetry the same values hold for the other sets of the same size, and $\hat{f}(\emptyset) = \mu_p(A)$. The coordinate $1$ is a pivotal coordinate exactly when $x_2 \ne x_3$, so $\operatorname{Inf}_1^{(p)}[A] = 2p(1 - p) = 2\sigma^2$. And indeed $\sum_{S \ni 1} \hat{f}(S)^2 = 8\sigma^6 + 2\sigma^4 (1 - 2p)^2 = 2\sigma^4 (4p - 4p^2 + 1 - 4p + 4p^2) = 2\sigma^4$.
:::

At $p = \frac{1}{2}$ the coefficient at $\{1, 2\}$ is $0$, as for the majority of three signs in Chapter 1. For other $p$ it is not, so the weights at each level move with $p$.

::: pitfall pit:shth-normalization (Four normalizations of influence)
Sources measure the influence of a set on biased bits in different units. Let $\sigma^2 = p(1 - p)$ and $\delta_i = \operatorname{Inf}_i^{(p)}[A]$, the probability of this chapter.

1. The influence of $1_A$ in @def:infl-product-influence is $\sigma^2 \delta_i$, since the values are $0$ and $1$.
2. The influence of the function that is $\pm 1$ is $4\sigma^2 \delta_i$, since its values differ by $2$. The book of O'Donnell uses these values. There the symbol $\sigma^2$ stands for $4p(1 - p)$, and his total influence $\mathbf{I}[f^{(p)}]$ is $4p(1 - p) \, \mathbf{I}^{(p)}[A]$ [@odonnell2014, (8.8) and (8.9)].
3. The paper [@keevashlifshitzlongminzer2023] puts $I_i(f) = \lVert f_{i \to 1} - f_{i \to 0} \rVert_2^2$, which is $\delta_i$ itself for $f = 1_A$.
4. The preprint [@liumeng2026] uses the resampling influence, which is $2\sigma^2 \delta_i$.

A bound such as "$\mathbf{I}[f] \le K$" in a source thus means a different set of functions in each normalization. For small $p$ the factors differ by about $p$, which is not a constant.
:::

::: check chk:shth-basis

1. Let $p = \frac{1}{4}$. Write $x_1$ as $a + b \, \varphi(x_1)$, and find $a$ and $b$.
2. For the OR of two bits, $A = \{ x \in \{0, 1\}^2 : x \ne 0 \}$, compute $\operatorname{Inf}_1^{(p)}[A]$ and $\mathbf{I}^{(p)}[A]$.
3. Why is the inner product $\mathbb{E}_{\mu_p}[f g]$ not positive definite for $p = 0$, and where does the proof of @prop:shth-basis use $0 < p < 1$?
:::
