---
title: Universal and strongly universal families
---

D12 Chapter 4 gave the first answer to the question of @sec:hash-opening. A family $\mathcal{H}$ of functions $U \to \{0, \dots, m - 1\}$ is universal if two fixed distinct keys collide with probability at most $\frac{1}{m}$, for $h$ drawn uniformly from $\mathcal{H}$ (@def:dst-universal-family). For a prime $p$, $U = \{0, \dots, p - 1\}$ and $2 \le m < p$, the functions
$$ h_{a,b}(x) = ((ax + b) \bmod p) \bmod m , \qquad 1 \le a \le p - 1,\ 0 \le b \le p - 1 , $$
form a universal family (@thm:dst-universal). With chaining and such a family, each operation costs $O(1 + \alpha)$ steps in expectation, for every set of keys (@thm:dst-chaining).

The cell $h(x)$ holds a list of pairs (key, value). The table must store each key, since several keys may share a cell and a lookup of $x$ compares $x$ with the keys in its list. The keys must first be mapped into $\{0, \dots, p - 1\}$ by an injective map. For example, a word of at most $6$ letters is a number in base $27$, less than $27^6 < 2^{31} - 1$, which is prime.

Some uses need more than few collisions: each value $h(x)$ uniform on the cells, and the values of two keys independent. This section studies such families, and polynomials that extend the property to $k$ keys.

::: definition def:hash-strongly-universal (Strongly universal family) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $U$ and $R$ be finite sets with $|U| \ge 2$ and $|R| = m$. A finite family $\mathcal{H}$ of functions $U \to R$ is **strongly universal** if for $h$ drawn uniformly from $\mathcal{H}$,
$$ \mathbb{P}\bigl(h(x) = c \text{ and } h(y) = d\bigr) = \frac{1}{m^2} \quad \text{for all } x \ne y \text{ in } U \text{ and all } c, d \in R . $$
More generally, for $k \ge 1$ the family is $k$-wise independent if $\mathbb{P}(h(x_1) = c_1, \dots, h(x_k) = c_k) = m^{-k}$ for all distinct $x_1, \dots, x_k$ in $U$ and all $c_1, \dots, c_k$ in $R$.
:::

Summing over $d$ shows that each $h(x)$ is uniform on $R$. So the family is strongly universal exactly when the values $h(x)$, for $x \in U$, are uniform on $R$ and pairwise independent in the sense of @def:drnd-k-wise. Summing over $c = d$ gives $\mathbb{P}(h(x) = h(y)) = m \cdot \frac{1}{m^2} = \frac{1}{m}$, so a strongly universal family is universal (@exr:hash-strong-weak). Wegman and Carter introduced this notion [@wegman1981]. The family of all functions $U \to R$ is strongly universal, and the next proposition gives a much smaller one.

::: proposition prop:hash-affine (The affine family) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $p$ be a prime, and let $\mathbb{F}_p = \{0, \dots, p - 1\}$ with addition and multiplication modulo $p$. For $a, b \in \mathbb{F}_p$ let $g_{a,b}(x) = ax + b$ in $\mathbb{F}_p$. Then the family $\{g_{a,b} : a, b \in \mathbb{F}_p\}$ of $p^2$ functions $\mathbb{F}_p \to \mathbb{F}_p$ is strongly universal.
:::

::: proof
Fix $x \ne y$ in $\mathbb{F}_p$, and consider the map $\Phi(a, b) = (ax + b, ay + b)$ from $\mathbb{F}_p^2$ to $\mathbb{F}_p^2$. We show that $\Phi$ is injective. Let $\Phi(a, b) = \Phi(a', b')$. Subtracting the second coordinate from the first gives $ax - ay = a'x - a'y$, so $(a - a')(x - y) = 0$. Since $\mathbb{F}_p$ is a field (@def:field) and $x - y \ne 0$, we get $a = a'$, and then $b = b'$ from $ax + b = a'x + b'$.

An injective map of a finite set into itself is a bijection, so $\Phi$ is a bijection of $\mathbb{F}_p^2$. Hence for all $c, d \in \mathbb{F}_p$ exactly one pair $(a, b)$ has $g_{a,b}(x) = c$ and $g_{a,b}(y) = d$. It is $a = (c - d)(x - y)^{-1}$ and $b = c - ax$. For $(a, b)$ uniform on the $p^2$ pairs, this event has probability $1/p^2$.
:::

The slope $a = 0$ is allowed here. Without it, $g(x) \ne g(y)$ for all $x \ne y$, and the values of two keys are not independent.

What is lost when we reduce modulo $m < p$, as in $h_{a,b}$? Among the $p$ numbers $0, \dots, p - 1$, the residue $c$ modulo $m$ occurs $n_c$ times, where $n_c$ is $\lfloor p/m \rfloor$ or $\lceil p/m \rceil$. Let $(a, b)$ be uniform on $\mathbb{F}_p^2$. By the proof above, $(g_{a,b}(x), g_{a,b}(y))$ is uniform on $\mathbb{F}_p^2$, so
$$ \mathbb{P}\bigl(h(x) = c \text{ and } h(y) = d\bigr) = \frac{n_c n_d}{p^2} , \qquad \mathbb{P}\bigl(h(x) = c\bigr) = \frac{n_c}{p} . $$
For $2 \le m < p$ the prime $p$ is not a multiple of $m$, so the numbers $n_c$ are not all equal. Hence the reduced values are not even uniform, although each $n_c/p$ lies within $\frac{1}{p}$ of $\frac{1}{m}$. Collisions can also become more likely than $\frac{1}{m}$. With $a = 0$ allowed, $\mathbb{P}(h(x) = h(y)) = \sum_c n_c^2/p^2$, and for $p = 5$ and $m = 2$ this is $\frac{13}{25} > \frac{1}{2}$ (@exr:hash-zero-slope). With $1 \le a \le p - 1$ the collision probability is at most $\frac{1}{m}$ again, by @thm:dst-universal. So the reduction keeps universality, which is all that chaining and @sec:hash-fks need, and loses exact uniformity and independence.

Two keys are not always enough: @sec:hash-known names an analysis of linear probing that needs five keys at a time. For the field $\mathbb{F}_p$ the next proposition is @thm:drnd-polynomial-space of D4, with the same proof. Other finite fields matter in practice: the field with $2^w$ elements works on strings of $w$ bits.

::: proposition prop:hash-polynomial (Polynomials give k-wise independence) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $F$ be a [[finite-field>|finite field]] with $q$ elements, and let $1 \le k \le q$. For $c = (c_0, \dots, c_{k-1}) \in F^k$ let
$$ h_c(x) = c_0 + c_1 x + \dots + c_{k-1} x^{k-1} . $$
Then the family $\{h_c : c \in F^k\}$ of $q^k$ functions $F \to F$ is $k$-wise independent. Equivalently, for all distinct $x_1, \dots, x_k \in F$ and all $y_1, \dots, y_k \in F$, exactly one $c \in F^k$ has $h_c(x_i) = y_i$ for $i = 1, \dots, k$.
:::

::: proof
Fix distinct $x_1, \dots, x_k$, which exist since $k \le q$. Let $\Psi(c) = (h_c(x_1), \dots, h_c(x_k))$, a map from $F^k$ to $F^k$. Suppose that $\Psi(c) = \Psi(c')$ with $c \ne c'$. Then $h_c - h_{c'}$ is a nonzero polynomial of degree at most $k - 1$ with the $k$ roots $x_1, \dots, x_k$. A nonzero polynomial of degree $d$ over a field has at most $d$ roots, by division by $x - r$ for each root $r$, as in the proof of @thm:drnd-polynomial-space. This is a contradiction, so $\Psi$ is injective.

The set $F^k$ is finite, so $\Psi$ is a bijection. Hence each vector $(y_1, \dots, y_k)$ has exactly one preimage $c$, and for $c$ uniform on $F^k$,
$$ \mathbb{P}\bigl(h_c(x_1) = y_1, \dots, h_c(x_k) = y_k\bigr) = q^{-k} . $$
This is $k$-wise independence.
:::

For $k = 2$ the family is $\{c_0 + c_1 x\}$, the family of @prop:hash-affine. The family is not $(k + 1)$-wise independent when $k < q$: the values at $k$ points fix the polynomial, and so they fix the value at every other point (@exr:hash-not-three).

A uniformly random function $U \to \{0, \dots, m - 1\}$ costs $u\log_2 m$ random bits, and a polynomial of degree less than $k$ costs $k\lceil \log_2 p \rceil$ bits. For $u = p = 2^{31} - 1$, $m = 2^{20}$ and $k = 2$ these are about $4.3 \cdot 10^{10}$ and $62$. The small families give independence only for a few keys at a time, so each analysis must say how many keys it looks at together.

::: pitfall pit:hash-key-map (The keys must be mapped injectively)
The guarantees hold for distinct numbers $x \ne y$ in $\mathbb{F}_p$. Two keys mapped to the same number, for example $64$-bit keys reduced modulo $p = 2^{31} - 1$, collide under every function of the family. Choose $p$ larger than the number of possible keys.
:::

::: check chk:hash-families

1. For $p = 7$, which pair $(a, b)$ gives $g_{a,b}(1) = 2$ and $g_{a,b}(3) = 6$?
2. How many functions has the family of @prop:hash-polynomial for $q = 11$ and $k = 4$?
3. Why is the family $((ax + b) \bmod p) \bmod m$, with $a, b \in \mathbb{F}_p$, not strongly universal for $2 \le m < p$?
:::
