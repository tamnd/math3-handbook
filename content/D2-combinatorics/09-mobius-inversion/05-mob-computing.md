---
title: Computing Möbius functions
---

The recursion finds $\mu$ on any finite poset, but a formula is better. For the divisor lattice the product theorem gives the classical Möbius function of number theory. For the subspace lattice and the partition lattice we count maps in two ways and then invert. The partition lattice gives the connected graphs of Chapter 8 once more.

## Divisors

::: theorem thm:mob-divisor (The Möbius function of divisors) {lean="none: needs the divisibility order as a locally finite poset type"}
Order the positive integers by divisibility, and let $a \mid b$. Then $\mu(a, b) = \mu(b/a)$, where $\mu(m) = (-1)^r$ when $m$ is a product of $r$ different primes, and $\mu(m) = 0$ when the square of a prime divides $m$.
:::

::: proof
The map $d \mapsto d/a$ is an isomorphism of the interval $[a, b]$ onto $[1, b/a]$, which is the divisor lattice of $m = b/a$. So $\mu(a, b) = \mu(1, m)$. Write $m = p_1^{e_1} \cdots p_r^{e_r}$. By @ex:mob-divisors-product, $D_m$ is the product of the chains $C_{e_i}$, and $1$ and $m$ are the vectors $(0, \dots, 0)$ and $(e_1, \dots, e_r)$. By @thm:mob-product, $\mu(1, m)$ is the product of the numbers $\mu_{C_{e_i}}(0, e_i)$. Each of them is $-1$ when $e_i = 1$ and $0$ when $e_i \ge 2$.
:::

The function $\mu(m)$ is the [Möbius function of number theory]{.idx}. A. F. Möbius used its values in 1832 to invert power series [@mobius1832]. With @thm:mob-inversion-below on the divisors of $n$, the theorem gives the classical [Möbius inversion formula]{.idx}:
$$ g(n) = \sum_{d \mid n} f(d) \text{ for all } n \ge 1 \quad \text{if and only if} \quad f(n) = \sum_{d \mid n} \mu(n/d) \, g(d) \text{ for all } n \ge 1 . $$ {#eq:mob-classical}
The sum $\sum_{d \mid n} \mu(d)$ is the sum of $\mu(1, d)$ over the interval $[1, n]$, which is 0 for $n > 1$ by @eq:mob-recursion. You can also see this from the formula: the squarefree divisors of $n$ are the products of subsets of its $r$ prime factors, and $\sum_k \binom{r}{k} (-1)^k = 0$ for $r \ge 1$.

::: proposition prop:mob-totient-sum (Euler's function)
For each $n \ge 1$, $\sum_{d \mid n} \varphi(d) = n$. Hence
$$ \varphi(n) = \sum_{d \mid n} \mu(d) \, \frac{n}{d} = n \prod_{p \mid n} \Bigl( 1 - \frac{1}{p} \Bigr) , $$
where the product runs over the primes that divide $n$.
:::

::: proof
Sort the numbers $k \in [n]$ by $d = n/\gcd(k, n)$, a divisor of $n$. Write $k = (n/d) j$. Then $\gcd(k, n) = n/d$ exactly when $1 \le j \le d$ and $\gcd(j, d) = 1$. So $\varphi(d)$ numbers $k$ have this value of $d$, and the sum of $\varphi(d)$ over $d \mid n$ is $n$.

By @eq:mob-classical with $f = \varphi$ and $g(n) = n$, $\varphi(n) = \sum_{d \mid n} \mu(n/d) \, d$, which is the first formula after the change $d \mapsto n/d$. Only the squarefree $d$ count, and $\mu(d)/d$ is the product of the numbers $-1/p$ over the primes $p \mid d$. So the sum of $\mu(d)/d$ over the squarefree divisors expands the product $\prod_{p \mid n} (1 - 1/p)$.
:::

::: lean prop:mob-totient-sum
:::

## Subspaces

In $L_n(p)$, an interval $[U, W]$ with $\dim W - \dim U = k$ is isomorphic to $L_k(p)$. To see this, take a basis of $U$ and extend it to a basis of $W$. The $k$ new vectors span a subspace $Y$ with $U \cap Y = \{\mathbf{0}\}$ and $U + Y = W$. The map $Z \mapsto Z \cap Y$ sends $[U, W]$ to the subspaces of $Y$, and $X \mapsto U + X$ goes back. Both keep the order, and $U + (Z \cap Y) = Z$ for each $Z \supseteq U$, since a vector $z \in Z$ is $u + y$ with $u \in U$, $y \in Y$, and then $y = z - u \in Z$. So $\mu(U, W)$ depends only on $k$, and we compute $\mu(\{\mathbf{0}\}, \mathbb{F}_p^k)$.

::: theorem thm:mob-subspace (The Möbius function of subspaces) {lean="none: needs the subspace lattice and Gaussian binomials, long"}
Let $U \subseteq W$ be subspaces of $\mathbb{F}_p^n$ with $\dim W - \dim U = k$. Then
$$ \mu(U, W) = (-1)^k p^{\binom{k}{2}} . $$
:::

::: proof
Let $V = \mathbb{F}_p^k$, and let $X = \mathbb{F}_p^m$ for some $m \ge k$. For a subspace $W$ of $V$, let $g(W)$ be the number of linear maps $V \to X$ that send each vector of $W$ to $\mathbf{0}$, and $f(W)$ the number whose kernel is exactly $W$. Then $g(W) = \sum_{Z \supseteq W} f(Z)$. A linear map that kills $W$ is fixed by its values on the $k - \dim W$ new vectors of a basis of $V$ that extends one of $W$, so $g(W) = p^{m (k - \dim W)}$. A map with the kernel $\{\mathbf{0}\}$ sends a basis to independent vectors, so $f(\{\mathbf{0}\}) = (p^m - 1)(p^m - p) \cdots (p^m - p^{k-1})$, by @eq:qan-independent.

By @thm:mob-inversion-above at $\{\mathbf{0}\}$, with $x = p^m$ and $a_j$ the sum of $\mu(\{\mathbf{0}\}, W)$ over the $W$ of dimension $j$,
$$ \prod_{i=0}^{k-1} (x - p^i) = \sum_{j=0}^{k} a_j \, x^{k - j} . $$
The q-binomial theorem @eq:qan-q-binomial at $q = p$, with $-1/x$ in place of $x$ and multiplied by $x^k$, writes the left side as $\sum_j (-1)^j p^{\binom{j}{2}} \binom{k}{j}_p x^{k-j}$. Both sides are polynomials in $x$ of degree $k$, and they agree at the infinitely many values $x = p^m$ with $m \ge k$. So their coefficients agree, and $a_j = (-1)^j p^{\binom{j}{2}} \binom{k}{j}_p$. For $j = k$ there is one subspace $W = V$, and $\mu(\{\mathbf{0}\}, V) = a_k = (-1)^k p^{\binom{k}{2}}$.
:::

For $p = 2$ and $k = 3$ the values $\mu(\{\mathbf{0}\}, W)$ on @fig:mob-subspace are $1$, $-1$ on the 7 lines, $2$ on the 7 planes and $-8$ at the top. The sum is $1 - 7 + 14 - 8 = 0$, as it must be.

## Set partitions

The same idea works on $\Pi_n$, with all maps in place of the linear ones. A map $h : [n] \to [x]$ has a kernel: the set partition of $[n]$ whose blocks are the nonempty sets $h^{-1}(c)$.

::: theorem thm:mob-partition-lattice (The Möbius function of $\Pi_n$) {lean="none: rests on prop:mob-partition-intervals"}
In $\Pi_n$, $\mu(\hat{0}, \hat{1}) = (-1)^{n-1} (n - 1)!$. More generally, let $\sigma \le \tau$, and let the blocks of $\tau$ contain $c_1, \dots, c_m$ blocks of $\sigma$. Then
$$ \mu(\sigma, \tau) = \prod_{j=1}^{m} (-1)^{c_j - 1} (c_j - 1)! . $$ {#eq:mob-partition-mu}
:::

::: proof
Let $x \ge 1$ be an integer. For $\pi \in \Pi_n$ let $g(\pi)$ be the number of maps $h : [n] \to [x]$ that are constant on each block of $\pi$, and $f(\pi)$ the number whose kernel is exactly $\pi$. A map is constant on the blocks of $\pi$ exactly when its kernel is coarser than $\pi$, so $g(\pi) = \sum_{\tau \ge \pi} f(\tau)$. Let $\lvert \tau \rvert$ be the number of blocks of $\tau$. A map constant on the blocks of $\tau$ is a choice of a value for each block, so $g(\tau) = x^{\lvert \tau \rvert}$. A map with the kernel $\hat{0}$ is injective, so $f(\hat{0}) = x^{\underline{n}}$. By @thm:mob-inversion-above at $\hat{0}$,
$$ x^{\underline{n}} = \sum_{\tau \in \Pi_n} \mu(\hat{0}, \tau) \, x^{\lvert \tau \rvert} . $$ {#eq:mob-falling}
Both sides are polynomials in $x$ that agree at each positive integer, so they are equal. Only $\tau = \hat{1}$ has one block, so $\mu(\hat{0}, \hat{1})$ is the coefficient of $x$ in $x (x - 1) \cdots (x - n + 1)$. This coefficient is $(-1)(-2) \cdots (-(n - 1)) = (-1)^{n-1} (n - 1)!$.

For the general formula, @prop:mob-partition-intervals gives $[\sigma, \tau] \cong \Pi_{c_1} \times \dots \times \Pi_{c_m}$. Apply @thm:mob-product and the first part to each factor.
:::

The values in @fig:mob-opening follow: $\mu(\hat{0}, \tau)$ is $-1$ for a pair, $2$ for a block of three, $1$ for two pairs and $-6$ at the top. Group the terms of @eq:mob-falling by the number $k$ of blocks of $\tau$, and compare with the formula $x^{\underline{n}} = \sum_k (-1)^{n-k} c(n, k) \, x^k$ of D1. The sum of $\mu(\hat{0}, \tau)$ over the $\tau$ with $k$ blocks is $(-1)^{n-k} c(n, k)$, a signed [[stirling-first-kind|Stirling number of the first kind]].

## Connected graphs

A graph on $[n]$ has a partition of the vertices into its connected components. For a set partition $\sigma$ of $[n]$, let $a(\sigma)$ be the number of graphs with no edge between two blocks of $\sigma$, and $c(\sigma)$ the number whose components are exactly the blocks of $\sigma$. A graph has no edge between the blocks of $\sigma$ exactly when its partition into components refines $\sigma$. So
$$ a(\sigma) = \sum_{\tau \le \sigma} c(\tau) , \qquad a(\sigma) = \prod_{B \in \sigma} 2^{\binom{\lvert B \rvert}{2}} , $$
since the edges inside the blocks are free.

::: proposition prop:mob-connected-graphs (Connected graphs by inversion) {lean="none: rests on the partition lattice"}
The number of connected graphs on $[n]$ is
$$ c_n = \sum_{\tau \in \Pi_n} (-1)^{\lvert \tau \rvert - 1} (\lvert \tau \rvert - 1)! \prod_{B \in \tau} 2^{\binom{\lvert B \rvert}{2}} . $$ {#eq:mob-connected}
:::

::: proof
The connected graphs are the graphs with $c(\hat{1})$. By @thm:mob-inversion-below at $\hat{1}$, $c(\hat{1}) = \sum_\tau a(\tau) \, \mu(\tau, \hat{1})$. The interval $[\tau, \hat{1}]$ is $\Pi_{\lvert \tau \rvert}$ by @prop:mob-partition-intervals, so $\mu(\tau, \hat{1}) = (-1)^{\lvert \tau \rvert - 1} (\lvert \tau \rvert - 1)!$ by @thm:mob-partition-lattice.
:::

For $n = 4$, the partition $\hat{1}$ gives $64$. The 4 partitions of type $3 + 1$ and the 3 of type $2 + 2$ give $-(4 \cdot 8 + 3 \cdot 4) = -44$. The 6 partitions with one pair give $2 \cdot 6 \cdot 2 = 24$, and $\hat{0}$ gives $-6$. So $c_4 = 64 - 44 + 24 - 6 = 38$, as in @fig:lbl-opening. `ConnectedByInversion` in `examples/D2/poset` runs @eq:mob-connected up to $n = 6$.

The sum @eq:mob-connected is the exponential formula of Chapter 8, read from a different side. Let $G(x) = \sum_n 2^{\binom{n}{2}} x^n/n!$. The partitions of $[n]$ into $k$ blocks of sizes $b_1, \dots, b_k$ in a given order number $\binom{n}{b_1, \dots, b_k}$, and each partition into $k$ blocks has $k!$ orders. So the terms of @eq:mob-connected with $k$ blocks add up to $n!$ times the coefficient of $x^n$ in
$$ \frac{(-1)^{k-1} (k - 1)!}{k!} \bigl( G(x) - 1 \bigr)^k = \frac{(-1)^{k-1}}{k} \bigl( G(x) - 1 \bigr)^k . $$
The sum over $k$ is $\log G(x)$, which is @thm:lbl-connected-graphs. The same argument works for any class whose objects are sets of connected parts.

::: check chk:mob-computing
1. Compute $\mu(4, 360)$ and $\mu(3, 105)$ in the divisor order.
2. Find $\mu(U, W)$ in $L_5(3)$ when $\dim U = 1$ and $\dim W = 4$.
3. Use @eq:mob-partition-mu to find $\mu(\sigma, \hat{1})$ and $\mu(\hat{0}, \sigma)$ in $\Pi_6$ for $\sigma = \{1, 2\} \{3\} \{4, 5, 6\}$.
:::
