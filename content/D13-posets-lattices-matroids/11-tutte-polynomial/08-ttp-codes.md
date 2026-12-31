---
title: Weights of codes
---

Codes that correct errors are the subject of D5. This section needs only a few words from there, and we describe them here in plain terms. The result is that the weights of a code are a value of $T$ of a matroid of vectors, and the weights of its dual code then follow from @prop:ttp-duality.

## Codes and their matroids

Let $p$ be a prime and $n \ge 0$. A *linear code* of length $n$ over $\mathbb{F}_p$ is a subspace $C$ of $\mathbb{F}_p^n$, and its elements are the *codewords*. The *weight* $\operatorname{wt}(c)$ of a vector $c$ is the number of its entries that are not $0$. The *weight enumerator* of $C$ is the polynomial
$$ W_C(z) = \sum_{c \in C} z^{\operatorname{wt}(c)} . $$
The *dual code* $C^{\perp}$ is the set of the vectors $v \in \mathbb{F}_p^n$ with $v \cdot c = 0$ for each $c \in C$, where $v \cdot c = \sum_i v_i c_i$. D5 uses these words in the same sense.

Let $C$ have dimension $r$, and let $N$ be a matrix with $r$ rows that form a basis of $C$. Its columns are indexed by $E = \{1, \dots, n\}$. The matroid of $C$ is $M(C) = M[N]$, the matroid of the columns of $N$ (@sec:mtd-independence). Another basis of $C$ gives the matrix $QN$ for an invertible matrix $Q$, and the columns of $QN$ have the same linear relations as those of $N$. So $M(C)$ depends only on $C$. Its rank is $r$. A coordinate $i$ with $c_i = 0$ for each $c \in C$ gives a zero column, that is, a loop. The zero code $C = \{0\}$ has $r = 0$, and each element of $M(C)$ is a loop.

::: theorem thm:ttp-codes (Greene's theorem) {lean="none: Mathlib has linear codes only as subspaces and no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $C$ be a linear code of length $n$ and dimension $r$ over $\mathbb{F}_p$. Then
$$ W_C(z) = (1 - z)^{r} \, z^{n - r} \, T \Bigl( M(C); \frac{1 + (p - 1) z}{1 - z}, \frac{1}{z} \Bigr) . $$
:::

::: proof
Each codeword is $c = uN$ for exactly one $u \in \mathbb{F}_p^r$, since the rows of $N$ form a basis. Let $a_i$ be the column $i$ of $N$. Then $c_i = u \cdot a_i$. Let $S \subseteq E$ and let $r(S)$ be its rank in $M(C)$. The codewords with $c_i = 0$ for each $i \in S$ correspond to the vectors $u$ orthogonal to the span of the $a_i$ with $i \in S$. This span has dimension $r(S)$, so there are $p^{r - r(S)}$ such codewords.

Let $Z(c)$ be the set of the coordinates where $c$ is $0$. By the binomial theorem,
$$ \sum_{S \subseteq Z(c)} (1 - z)^{\lvert S \rvert} z^{n - \lvert S \rvert} = z^{n - \lvert Z(c) \rvert} \bigl( (1 - z) + z \bigr)^{\lvert Z(c) \rvert} = z^{\operatorname{wt}(c)} . $$
Sum over $c \in C$ and change the order of the sums:
$$ W_C(z) = \sum_{S \subseteq E} p^{r - r(S)} (1 - z)^{\lvert S \rvert} z^{n - \lvert S \rvert} . $$
On the right side of the theorem, $x - 1 = pz/(1 - z)$ and $y - 1 = (1 - z)/z$. So the term of $S$ is
$$ (1 - z)^{r} z^{n - r} \Bigl( \frac{pz}{1 - z} \Bigr)^{r - r(S)} \Bigl( \frac{1 - z}{z} \Bigr)^{\lvert S \rvert - r(S)} = p^{r - r(S)} (1 - z)^{\lvert S \rvert} z^{n - \lvert S \rvert} . $$
The two sums agree term by term, as rational functions in $z$. The right side of the theorem is in fact a polynomial in $z$, since the left side is one.
:::

The point of $T$ lies on the hyperbola $(x - 1)(y - 1) = p$. The checks of the special cases are short. The zero code has $T = y^n$, and the theorem gives $z^n z^{-n} = 1$, the weight of the one codeword $0$. A zero column is a loop, which gives the factor $y = 1/z$ to $T$, and it adds $1$ to $n - r$. So it changes nothing, as it must. Johnsen, Roksvold and Verdure state that Greene first proved this relation, for codes over each finite field $\mathbb{F}_q$ with $q$ in place of $p$ [@greene1976; @johnsenroksvoldverdure2016]. Our proof works there too.

## The MacWilliams identity

::: corollary cor:ttp-macwilliams (MacWilliams identity) {lean="none: Mathlib has no weight enumerators; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $C$ be a linear code of length $n$ and dimension $r$ over $\mathbb{F}_p$. Then
$$ W_{C^{\perp}}(z) = \frac{(1 + (p - 1) z)^{n}}{p^{r}} \, W_C \Bigl( \frac{1 - z}{1 + (p - 1) z} \Bigr) . $$
:::

::: proof
A vector $v$ lies in $C^{\perp}$ exactly when $N v^{\mathsf{T}} = 0$. So $C^{\perp}$ is the null space of $N$, of dimension $n - r$, and by part 1 of @prop:mdm-representable-dual, $M(C^{\perp}) = M(C)^{*}$. By @thm:ttp-codes and @prop:ttp-duality,
$$ W_{C^{\perp}}(z) = (1 - z)^{n - r} z^{r} \, T \Bigl( M(C); \frac{1}{z}, \frac{1 + (p - 1) z}{1 - z} \Bigr) . $$
Put $w = (1 - z)/(1 + (p - 1) z)$. Then $1 - w = pz/(1 + (p - 1) z)$ and $1 + (p - 1) w = p/(1 + (p - 1) z)$. So $(1 + (p - 1) w)/(1 - w) = 1/z$, and $1/w = (1 + (p - 1) z)/(1 - z)$. By @thm:ttp-codes at $w$,
$$ W_C(w) = (1 - w)^{r} w^{n - r} \, T \Bigl( M(C); \frac{1}{z}, \frac{1 + (p - 1) z}{1 - z} \Bigr) = \frac{p^{r} z^{r} (1 - z)^{n - r}}{(1 + (p - 1) z)^{n}} \, T(\dots) , $$
with the same arguments of $T$. Compare the two lines: they give the identity for all but finitely many real $z$. Both sides of the identity are polynomials in $z$, since $(1 + (p - 1) z)^{n} \, W_C(w) = \sum_{c \in C} (1 - z)^{\operatorname{wt}(c)} (1 + (p - 1) z)^{n - \operatorname{wt}(c)}$. So it holds for all $z$.
:::

MacWilliams proved the identity in 1963 by other means [@macwilliams1963]. Here is an example over $\mathbb{F}_2$. Let $N$ be the $3 \times 7$ matrix whose columns are the seven vectors of $\mathbb{F}_2^3$ that are not $0$, so $M(C)$ is the Fano matroid. Each codeword $uN$ with $u \neq 0$ has the entry $1$ in the four columns $a$ with $u \cdot a = 1$. So $W_C(z) = 1 + 7z^4$. The corollary with $p = 2$, $n = 7$ and $r = 3$ gives
$$ W_{C^{\perp}}(z) = \tfrac{1}{8} \bigl( (1 + z)^7 + 7 (1 - z)^4 (1 + z)^3 \bigr) = 1 + 7z^3 + 7z^4 + z^7 . $$
The code $C^{\perp}$ is the Hamming code of length $7$, which D5 studies. The program of @sec:ttp-recursion checks @thm:ttp-codes and @cor:ttp-macwilliams for random codes over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$, and these two weight enumerators.

::: check chk:ttp-codes

1. Let $C = \mathbb{F}_p^n$. Find $M(C)$ and check @thm:ttp-codes.
2. The repetition code of length $3$ over $\mathbb{F}_2$ is $\{000, 111\}$. Find $M(C)$, its polynomial $T$, and check @thm:ttp-codes.
3. Use @cor:ttp-macwilliams to find the weight enumerator of the dual of the repetition code of length $3$, and list its codewords.
:::
