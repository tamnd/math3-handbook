---
title: Subadditive sequences
---

The logarithm of the norm of a product of matrices is at most the sum of the logarithms of the norms. Many quantities along an orbit are of this kind, and they have averages too.

## Fekete's lemma

::: definition def:bkh-subadditive (Subadditive sequence)
A **subadditive sequence** of numbers is a sequence $a_1, a_2, \dots$ in $[-\infty, \infty)$ with $a_{m+n} \le a_m + a_n$ for all $m, n \ge 1$. A subadditive sequence of functions over a system is a sequence of measurable functions $g_1, g_2, \dots : X \to [-\infty, \infty)$ with
$$ g_{m+n} \le g_m + g_n \circ T^m \quad \text{almost everywhere, for all } m, n \ge 1 . $$ {#eq:bkh-subadditive}
:::

If $g_n = S_n f$, then @eq:bkh-subadditive holds with equality by @eq:bkh-cocycle.

::: lemma lem:bkh-fekete (Fekete's lemma)
If $(a_n)$ is subadditive, then $\frac{a_n}{n}$ tends to $\inf_{k \ge 1} \frac{a_k}{k}$, which is a number or $-\infty$.
:::

::: proof
Let $k \ge 1$. Write $n = qk + r$ with $1 \le r \le k$. Then $a_n \le q a_k + a_r$. Suppose first that all $a_r$ are finite. For $n \to \infty$ we have $\frac qn \to \frac1k$, and $a_r$ takes only $k$ values. So $\limsup_n \frac{a_n}{n} \le \frac{a_k}{k}$ for each $k$, and hence $\limsup_n \frac{a_n}{n} \le \inf_k \frac{a_k}{k} \le \liminf_n \frac{a_n}{n}$. If $a_j = -\infty$ for some $j$, then $a_n \le a_j + a_{n-j} = -\infty$ for all $n > j$, and both sides are $-\infty$.
:::

## Kingman's theorem

::: theorem thm:bkh-kingman (Subadditive ergodic theorem)
Let $(g_n)$ be a subadditive sequence of functions over a system, and let $g_1^+ = \max(g_1, 0)$ be integrable. Then there is a function $g : X \to [-\infty, \infty)$ with $g \circ T = g$ and $g^+ \in L^1(\mu)$ such that
$$ \frac{g_n}{n} \to g \quad \text{almost everywhere} , \qquad \int g \, d\mu = \lim_{n \to \infty} \frac1n \int g_n \, d\mu = \inf_{n \ge 1} \frac1n \int g_n \, d\mu . $$ {#eq:bkh-kingman}
The common value $\gamma$ in @eq:bkh-kingman can be $-\infty$. If $\gamma > -\infty$, then $\frac{g_n}{n} \to g$ in $L^1$ as well. If the system is ergodic, then $g = \gamma$ almost everywhere.
:::

This is Kingman's **subadditive ergodic theorem**. The proof follows Steele [@steele1989]. The idea is to cut a long orbit into pieces on which $g_l$ is almost as small as its lower limit allows.

::: proof
*Reduction to $g_n \le 0$.* By @eq:bkh-subadditive $g_n \le S_n g_1 \le S_n g_1^+$. So $g_n^+$ is integrable, and the numbers $a_n = \int g_n \, d\mu$ in $[-\infty, \infty)$ are subadditive. By @lem:bkh-fekete $\frac{a_n}{n} \to \gamma = \inf_n \frac{a_n}{n}$. Put $g_n' = g_n - S_n g_1^+$. This sequence is subadditive, and $g_n' \le 0$ almost everywhere. A change on a null set gives $g_n' \le 0$ everywhere. By @thm:bkh-birkhoff $\frac1n S_n g_1^+$ converges almost everywhere and in $L^1$ to an integrable invariant function with the integral $\int g_1^+ \, d\mu$. So the theorem for $(g_n')$ gives the theorem for $(g_n)$. From now on let $g_n \le 0$ for all $n$.

*The lower limit is invariant.* Let $g = \liminf_n \frac{g_n}{n} \in [-\infty, 0]$. From $g_{n+1} \le g_1 + g_n \circ T$ we get $g \le g \circ T$ almost everywhere, since $g_1 \le 0$. For each rational $r$ the set $\{ g > r \}$ is contained in $T^{-1} \{ g > r \}$ up to a null set. Both have the same measure, so they agree up to a null set, and $g \circ T = g$ almost everywhere. As in the proof of @lem:bkh-invariant we can change $g$ on a null set such that $g \circ T = g$ everywhere.

*The upper limit.* Fix $\varepsilon > 0$ and $K > 0$, and let $\bar g = \max(g, -K)$. For $L \ge 1$ let
$$ B = B_L = \big\{ x : g_l(x) > l \, (\bar g(x) + \varepsilon) \ \text{ for } 1 \le l \le L \big\} . $$
The sets $B_L$ decrease in $L$. Their intersection is a null set, since $\bar g + \varepsilon > \liminf_l \frac{g_l}{l}$ almost everywhere.

The points $x$ for which some $T^kx$ violates one of the inequalities @eq:bkh-subadditive form a null set. For $x$ outside it and $n > L$ we cut $\{0, 1, \dots, n - 1\}$ into blocks, from the left to the right. Suppose that all numbers less than $k$ are used. If $k \le n - L$ and $T^kx \notin B$, there is an $l \le L$ with $g_l(T^kx) \le l \, (\bar g(x) + \varepsilon)$, since $\bar g(T^kx) = \bar g(x)$. We take the block $\{k, \dots, k + l - 1\}$ and call it good. In all other cases we take the single number $k$. By @eq:bkh-subadditive $g_n(x)$ is at most the sum of the values $g_l(T^kx)$ over the blocks. The single numbers contribute $g_1(T^kx) \le 0$. Let $q$ be the total length of the good blocks. Then
$$ g_n(x) \le q \, (\bar g(x) + \varepsilon) \le q \, \bar g(x) + n \varepsilon , \qquad q \ge n - L - S_n 1_B(x) , $$
because each single number is greater than $n - L$ or is a time with $T^kx \in B$. Since $-K \le \bar g \le 0$, we get
$$ g_n(x) \le \big( n - L - S_n 1_B(x) \big) \, \bar g(x) + n \varepsilon \le n \, \bar g(x) + K L + K \, S_n 1_B(x) + n \varepsilon . $$
Divide by $n$. By @thm:bkh-birkhoff, for almost every $x$,
$$ \limsup_{n \to \infty} \frac{g_n(x)}{n} \le \bar g(x) + K \, \mathbb{E}[1_{B_L} \mid \mathcal{I}](x) + \varepsilon . $$
For $L \to \infty$ the conditional expectations decrease, and their integrals $\mu(B_L)$ tend to $0$. So they tend to $0$ almost everywhere. Then let $\varepsilon \to 0$ and $K \to \infty$ through sequences. This gives $\limsup_n \frac{g_n}{n} \le g$ almost everywhere, and the limit exists.

*The integral.* Fatou's lemma for the functions $-\frac{g_n}{n} \ge 0$ gives $\int g \, d\mu \ge \gamma$. For the other direction fix $m$ and $K > 0$, and let $u = \max(g_m, -K)$. This $u$ is bounded, and $g_{nm} \le \sum_{j=0}^{n-1} u \circ T^{jm}$. The map $T^m$ keeps $\mu$. By @thm:bkh-birkhoff for $T^m$ the averages $\frac1n \sum_{j<n} u \circ T^{jm}$ converge almost everywhere to a function with the integral $\int u \, d\mu$. So $m \int g \, d\mu \le \int \max(g_m, -K) \, d\mu$. Let $K \to \infty$. By monotone convergence $m \int g \, d\mu \le a_m$ for each $m$, so $\int g \, d\mu \le \gamma$.

*Convergence in $L^1$.* Let $\gamma > -\infty$. Put $u_n = -\frac{g_n}{n} \ge 0$ and $u = -g$. Then $u_n \to u$ almost everywhere and $\int u_n \, d\mu \to \int u \, d\mu < \infty$. We have
$$ \int \lvert u_n - u \rvert \, d\mu = \int (u_n - u) \, d\mu + 2 \int (u - u_n)^+ \, d\mu , $$
where both terms are finite. The second one tends to $0$ by dominated convergence, since $0 \le (u - u_n)^+ \le u$.

*The ergodic case.* In an ergodic system the invariant function $g$ is constant almost everywhere. The constant is $\int g \, d\mu = \gamma$, also for $\gamma = -\infty$.
:::

If $g_1$ is integrable and $g_n = S_n g_1$, the theorem is @thm:bkh-birkhoff again.

## Products of random matrices

Let $M : X \to \mathbb{R}^{d \times d}$ be measurable. Along the orbit of $x$ we multiply the matrices, each new one from the left:
$$ M^{(n)}(x) = M(T^{n-1}x) \cdots M(Tx) \, M(x) . $$ {#eq:bkh-product}
Let $\lVert \cdot \rVert$ be the operator norm, $\log 0 = -\infty$ and $\log^+ t = \max(\log t, 0)$.

::: corollary cor:bkh-furstenberg-kesten (Growth of products of matrices)
Let $\log^+ \lVert M \rVert$ be integrable. Then the limit
$$ \lambda(x) = \lim_{n \to \infty} \frac1n \log \lVert M^{(n)}(x) \rVert \in [-\infty, \infty) $$ {#eq:bkh-exponent}
exists for almost every $x$, and $\lambda \circ T = \lambda$ almost everywhere. If the system is ergodic, $\lambda$ is constant almost everywhere, and
$$ \lambda = \inf_{n \ge 1} \frac1n \int \log \lVert M^{(n)} \rVert \, d\mu . $$ {#eq:bkh-exponent-inf}
:::

::: proof
Let $g_n = \log \lVert M^{(n)} \rVert$. By @eq:bkh-product $M^{(m+n)}(x) = M^{(n)}(T^m x) \, M^{(m)}(x)$. The operator norm of a product is at most the product of the norms, so @eq:bkh-subadditive holds. The function $g_1^+ = \log^+ \lVert M \rVert$ is integrable. Apply @thm:bkh-kingman.
:::

The constant $\lambda$ of an ergodic system is the **top Lyapunov exponent** of the product. Another norm changes $\log \lVert M^{(n)} \rVert$ by at most a constant, so $\lambda$ is the same for each norm. In a system that is not ergodic $\lambda(x)$ can depend on $x$, as in @ex:bkh-two-parts. Furstenberg and Kesten proved the theorem in 1960 [@furstenbergkesten1960], before Kingman's theorem was known [@kingman1968]. For independent matrices with one law the system is the shift of @cor:bkh-strong-law with matrices in the place of numbers, and it is ergodic.

::: example ex:bkh-fibonacci (Random Fibonacci numbers)
Let $x_{n+1} = x_n \pm x_{n-1}$ with a fair coin toss for each sign. Then
$$ \begin{pmatrix} x_{n+1} \\ x_n \end{pmatrix} = \begin{pmatrix} 1 & \pm 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} x_n \\ x_{n-1} \end{pmatrix} . $$
All matrices $M^{(n)}$ have determinant $\pm 1$, so $\lVert M^{(n)} \rVert \ge 1$ and $\lambda \ge 0$. By @eq:bkh-exponent-inf each $n$ gives an upper bound for $\lambda$, a mean over $2^n$ products. The bounds for $n = 1, 5, 10, 20$ are $0.4812$, $0.2380$, $0.1880$ and $0.1587$. Viswanath [@viswanath2000] computed $e^\lambda = 1.13198824\ldots$ with a bound for all errors. So $\lambda = 0.1239755\ldots$, and the bounds approach it slowly. @fig:bkh-kingman shows five random products.
:::

::: figure fig:bkh-kingman {fig=n16-bkh-kingman width=0.95}
The numbers $\frac1n \log \lVert M^{(n)} \rVert$ for five random products of the matrices in @ex:bkh-fibonacci, with $n$ on a logarithmic scale. The dashed line is $\lambda = 0.12397\ldots$.
:::

How do the vectors $M^{(n)}(x) v$ grow for one fixed $v$? This is the question of Oseledets' theorem, which finds all the exponents of the product. The planned volume N42 on smooth ergodic theory proves it.

::: check chk:bkh-kingman
1. Let $a_n = \sqrt n$. Is the sequence subadditive? What is the limit of $\frac{a_n}{n}$?
2. Give a system and a subadditive sequence with $g_1 = 0$ and $\frac{g_n}{n} \to -\infty$ almost everywhere.
3. Let all $M(x)$ be the same matrix $A$. What is $\lambda$?
:::
