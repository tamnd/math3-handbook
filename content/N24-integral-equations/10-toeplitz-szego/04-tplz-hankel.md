---
title: Hankel operators
---

The formula $T(ab) - T(a) T(b) = H(a) H(\tilde b)$ moves the error of the product into two Hankel operators. The section shows that this error is small in many cases: it is a compact operator if one of the two symbols is continuous.

## When a Hankel operator is compact

::: proposition prop:tplz-hankel-compact (Compact Hankel operators) {lean="none: the library has no Hankel operators"}
Let $a \in L^\infty(\mathbb{T})$.

1. If $a$ is continuous, then $H(a)$ is compact.
2. The operator $H(a)$ is a Hilbert-Schmidt operator exactly when $\sum_{k \ge 1} k \, |a_k|^2 < \infty$. In this case
$$ \lVert H(a) \rVert_{\mathrm{HS}}^2 = \sum_{k=1}^{\infty} k \, |a_k|^2 . $$ {#eq:tplz-hankel-hs}
:::

::: proof
1. Let $a$ be continuous. The Fejér mean $\sigma_N a$ has the coefficient $\big( 1 - \frac{|k|}{N+1} \big) a_k$ for $|k| \le N$, and 0 for the other $k$ (@prop:fejr-fejer-formula). So the matrix of $H(\sigma_N a)$ has only finitely many entries that are not 0, and $H(\sigma_N a)$ has finite rank. We have $\lVert H(b) \rVert \le \lVert b \rVert_\infty$ for each $b \in L^\infty(\mathbb{T})$, since $J$ keeps norms and $\lVert P \rVert = 1$. So
$$ \lVert H(a) - H(\sigma_N a) \rVert \le \lVert a - \sigma_N a \rVert_\infty \longrightarrow 0 $$
by Fejér's theorem (@thm:fejr-fejer). A limit of operators of finite rank in norm is compact (@prop:fred-ideal).

2. The square of the Hilbert-Schmidt norm is the sum of $|a_{j+k+1}|^2$ over all $j, k \ge 0$ (@def:cst-hilbert-schmidt). The number $l = j + k + 1$ occurs for exactly $l$ pairs $(j, k)$.
:::

::: corollary cor:tplz-product-error (The error of a product) {lean="none: the library has no Toeplitz and no Hankel operators"}
Let $a, b \in L^\infty(\mathbb{T})$.

1. If $a$ or $b$ is continuous, then $T(ab) - T(a) T(b)$ is compact.
2. If $\sum_{k \ge 1} k \, |a_k|^2 < \infty$ and $\sum_{k \ge 1} k \, |b_{-k}|^2 < \infty$, then $T(ab) - T(a) T(b)$ is a product of two Hilbert-Schmidt operators, and its trace is
$$ \operatorname{tr} \big( T(ab) - T(a) T(b) \big) = \sum_{k=1}^{\infty} k \, a_k \, b_{-k} . $$ {#eq:tplz-product-trace}
:::

::: proof
By @prop:tplz-product the difference is $H(a) H(\tilde b)$. If $a$ is continuous, then the first factor is compact, and if $b$ is continuous, then $\tilde b$ is continuous and the second factor is compact. This proves 1 by @prop:fred-ideal. For 2, both factors are Hilbert-Schmidt operators by @prop:tplz-hankel-compact, because $\tilde b_k = b_{-k}$. With the basis $1, z, z^2, \dots$ the trace of @prop:fdet-trace is
$$ \sum_{j \ge 0} \sum_{k \ge 0} a_{j+k+1} \, \tilde b_{k+j+1} = \sum_{l \ge 1} l \, a_l \, b_{-l} . $$
:::

The condition in part 2 for $a$ and for $b$ is about one half of the coefficients each. The number in @eq:tplz-product-trace is the sum in the exponent of the strong limit theorem. In @sec:tplz-strong-szego it comes from there.

## The matrix of Hilbert

The Hilbert matrix has the entries $\frac{1}{j + k + 1}$, $j, k \ge 0$. N7 showed that it is bounded on $\ell^2$ with a norm of at most $\pi$ (@thm:bop-hilbert-inequality). It is a Hankel matrix, and a symbol gives a second proof.

::: example ex:tplz-hilbert (The matrix of Hilbert and its symbol)
We look for a bounded function $a$ with $a_k = \frac1k$ for $k \ge 1$. The first idea is $\sum_{k \ge 1} \frac{z^k}{k} = - \log(1 - z)$, but this function is not bounded near $z = 1$. A Hankel matrix does not use the coefficients with $k \le 0$. So we may choose them, and we take
$$ a(e^{i\theta}) = i(\pi - \theta) , \qquad 0 < \theta < 2\pi . $$
Integration by parts gives for $k \ne 0$
$$ a_k = \frac{i}{2\pi} \int_0^{2\pi} (\pi - \theta) e^{-ik\theta} \, d\theta = \frac{i}{2\pi} \cdot \frac{2\pi}{ik} = \frac1k , $$
and $a_0 = 0$. So $H(a)$ is the Hilbert matrix, and $\lVert H(a) \rVert \le \lVert a \rVert_\infty = \pi$. The symbol jumps at $z = 1$ from $-i\pi$ to $i\pi$.

The Hilbert matrix is not compact. Let $f_n = n^{-1/2} (1 + z + \dots + z^{n-1})$. This is a unit vector, and
$$ \langle f_n, H(a) f_n \rangle = \frac1n \sum_{j, k = 0}^{n-1} \frac{1}{j + k + 1} \ge \frac1n \cdot \frac{n^2}{2n} = \frac12 . $$
On the other hand, $\langle g, f_n \rangle \to 0$ for each polynomial $g$, and since the $f_n$ are unit vectors, this holds for each $g \in H^2$. So $f_n$ converges weakly to 0. If $H(a)$ were compact, then $\lVert H(a) f_n \rVert_2 \to 0$ by @prop:fred-weak-to-norm. This contradicts the lower bound $\frac12$.
:::

The norm is exactly $\pi$ (@exr:tplz-hilbert-norm). The finite corners approach it slowly. The largest singular value of the corner of size $n$ is 1.907 for $n = 20$, 2.274 for $n = 200$ and 2.501 for $n = 2000$. @fig:tplz-hankel compares the singular values with those for a smooth symbol.

::: figure fig:tplz-hankel {fig=n24-tplz-hankel width=0.8}
Singular values $s_1, \dots, s_9$ on a logarithmic scale. The lowest points belong to $H(a)$ for $a(z) = e^z$. The three other rows belong to the corners of the Hilbert matrix of the sizes $n = 20$, $200$ and $2000$, from below to above.
:::

For $a(z) = e^z$ the entries are $\frac{1}{(j+k+1)!}$, and the singular values decrease faster than any geometric sequence. For the Hilbert matrix each single singular value of the corners grows with $n$.

## The best symbol

Different functions with the same coefficients $a_1, a_2, \dots$ have the same Hankel operator. The operator norm is at most the maximum norm of each of them. Zeev Nehari proved that the best of these bounds is the norm. We state his theorem and the one of Philip Hartman on compactness without proofs. Proofs are in [@nehari1957], [@hartman1958] and [@bottchersilbermann2006, Chapter 2].

::: theorem thm:tplz-nehari (Nehari's theorem) {lean="none: the library has no Hankel operators, and the book states the theorem without a proof"}
Let $\alpha_1, \alpha_2, \dots$ be complex numbers. The matrix $(\alpha_{j+k+1})_{j, k \ge 0}$ gives a bounded operator on $H^2$ exactly when there is a function $b \in L^\infty(\mathbb{T})$ with $b_k = \alpha_k$ for all $k \ge 1$. In this case the norm of the operator is the least value of $\lVert b \rVert_\infty$ over all such $b$, and one $b$ attains it.
:::

::: theorem thm:tplz-hartman (Hartman's theorem) {lean="none: the library has no Hankel operators, and the book states the theorem without a proof"}
Let $a \in L^\infty(\mathbb{T})$. The operator $H(a)$ is compact exactly when there is a continuous function $b$ on $\mathbb{T}$ with $b_k = a_k$ for all $k \ge 1$.
:::

We call the first result **Nehari's theorem**. It says that the example has found the best symbol. Each bounded function $b$ with $b_k = \frac1k$ for all $k \ge 1$ has $\lVert b \rVert_\infty \ge \pi$, because the norm of the Hilbert matrix is $\pi$. The second result is the converse of part 1 of @prop:tplz-hankel-compact, in the best possible form. So no continuous function has the coefficients $\frac1k$ for $k \ge 1$.

::: pitfall pit:tplz-hankel-symbol (No unique symbol)
A Toeplitz operator determines its symbol, and $\lVert T(a) \rVert = \lVert a \rVert_\infty$. Neither statement holds for Hankel operators. The operator $H(a)$ is 0 for $a = z^{-1}$, and also for each constant $a$. Do not conclude from a large symbol that the Hankel operator is large, or from a symbol that is not continuous that $H(a)$ is not compact. If $\overline{a} \in H^\infty$, then $H(a) = 0$, also when $a$ is not continuous.
:::

::: check chk:tplz-hankel
1. Write down the matrix of $H(z^3)$. What are its rank and its Hilbert-Schmidt norm?
2. Let $a_k = 2^{-k}$ for $k \ge 1$. Compute $\lVert H(a) \rVert_{\mathrm{HS}}$ by @eq:tplz-hankel-hs. The matrix has rank 1. What does this say about $\lVert H(a) \rVert$?
3. Is $T(ab) - T(a) T(b)$ compact for $a = z + z^{-1}$ and each $b \in L^\infty(\mathbb{T})$?
:::
