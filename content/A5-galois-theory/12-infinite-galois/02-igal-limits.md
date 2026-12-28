---
title: Inverse limits and profinite groups
---

The profinite integers are built from the finite groups $\mathbb{Z}/n$ and the reduction maps between them. The same construction works for any family of groups joined by compatible maps. This section gives the general recipe and its first examples, the $p$-adic integers.

## Inverse systems

A directed set is a set $I$ with a partial order in which any two elements have an upper bound. The positive integers ordered by divisibility form one: $m$ and $n$ both divide $\operatorname{lcm}(m, n)$. The positive integers with the usual order form another.

::: definition def:igal-inverse-limit (Inverse limit)
Let $I$ be a directed set. An inverse system of groups over $I$ is a family of groups $G_i$, $i \in I$, with a homomorphism $\pi_{ij} \colon G_j \to G_i$ for each pair $i \leq j$. The maps must satisfy $\pi_{ii} = \mathrm{id}$ and $\pi_{ij}\pi_{jk} = \pi_{ik}$ for $i \leq j \leq k$. Its **inverse limit** is the subgroup
$$ \varprojlim G_i = \Big\{ (g_i)_{i \in I} \in \prod_{i \in I} G_i : \pi_{ij}(g_j) = g_i \text{ for all } i \leq j \Big\} $$
of the product. The map $\pi_i \colon \varprojlim G_i \to G_i$ takes the $i$-th entry.
:::

::: lean def:igal-inverse-limit
:::

The condition $\pi_{ij}(g_j) = g_i$ is closed under products and inverses, since each $\pi_{ij}$ is a homomorphism. So the inverse limit is a subgroup. An inverse system of rings, with ring homomorphisms, has an inverse limit that is a ring in the same way.

::: definition def:igal-profinite-group (Profinite group)
A **profinite group** is a group of the form $\varprojlim G_i$ for an inverse system of finite groups $G_i$, together with the kernels of the maps $\pi_i$.
:::

::: lean def:igal-profinite-group
:::

The kernels matter because they give the group its shape. Two elements are close when they agree in many $G_i$, that is when their quotient lies in a small kernel. @sec:igal-krull turns this into a topology.

Two examples are at hand. The groups $\mathbb{Z}/n$ with the reductions $\mathbb{Z}/n \to \mathbb{Z}/m$ for $m \mid n$ give $\widehat{\mathbb{Z}} = \varprojlim \mathbb{Z}/n$. These are rings, so $\widehat{\mathbb{Z}}$ is a ring. Every finite group $G$ is profinite: take $I = \{1\}$ and $G_1 = G$.

## The p-adic integers

Fix a prime $p$ and order the exponents $k \geq 1$ as usual. The rings $\mathbb{Z}/p^k$ with the reductions $\mathbb{Z}/p^{k+1} \to \mathbb{Z}/p^k$ give the ring $\mathbb{Z}_p = \varprojlim \mathbb{Z}/p^k$ of $p$-adic integers. An element is a sequence $(x_1, x_2, \dots)$ with $x_k \in \mathbb{Z}/p^k$ and $x_{k+1} \equiv x_k \pmod{p^k}$. In N3 the same ring is the closed unit ball of $\mathbb{Q}_p$, and the sequence is $(x \bmod p^k)_k$.

For $p = 2$ the choices form a binary tree (@fig:igal-tree). Each element of $\mathbb{Z}/2^k$ has two lifts to $\mathbb{Z}/2^{k+1}$, namely $x$ and $x + 2^k$. An element of $\mathbb{Z}_2$ is a path through the tree from the root.

::: figure fig:igal-tree {fig=a5-igal-tree width=0.95}
The inverse system $\mathbb{Z}/2 \leftarrow \mathbb{Z}/4 \leftarrow \mathbb{Z}/8 \leftarrow \mathbb{Z}/16$ as a tree. Each residue modulo $2^{k+1}$ is joined to its reduction modulo $2^k$. The path $1, 3, 7, 15, \dots$ is the 2-adic integer $-1$, and the path $1, 3, 3, 11, \dots$ is $1/3$.
:::

::: example ex:igal-two-adic (Two 2-adic integers)
The integer $-1$ is the path $(1, 3, 7, 15, \dots)$, with $x_k = 2^k - 1$. The number $1/3$ is also a 2-adic integer. At each level, 3 is odd, so it has an inverse modulo $2^k$:
$$ \begin{aligned} 3 \cdot 1 &\equiv 1 \pmod 2, & 3 \cdot 3 &\equiv 1 \pmod 4 \text{ and} \pmod 8, \\ 3 \cdot 11 &\equiv 1 \pmod{16} \text{ and} \pmod{32}, & 3 \cdot 43 &\equiv 1 \pmod{64} . \end{aligned} $$
These inverses are compatible, since an inverse modulo $2^{k+1}$ reduces to an inverse modulo $2^k$. So $1/3 = (1, 3, 3, 11, 11, 43, \dots)$, and $3 \cdot (1/3) = 1$ in $\mathbb{Z}_2$. The integer 2 has no inverse, since $2x \equiv 1 \pmod 2$ has no solution.
:::

The same argument shows that $x \in \mathbb{Z}_p$ is a unit exactly when $x_1 \neq 0$. So the group of units is $\mathbb{Z}_p^\times = \varprojlim (\mathbb{Z}/p^k)^\times$, a profinite group. The function `Inverses` computes the levels of $1/a$.

```go file=examples/A5/profinite/profinite.go region=units
// Order returns the multiplicative order of a modulo m, for gcd(a, m) = 1.
func Order(a, m int) int {
    x := Mod(a, m)
    for k := 1; ; k++ {
        if x == 1%m {
            return k
        }
        x = x * Mod(a, m) % m
    }
}

// Inverses returns the inverses of a modulo p, p^2, ..., p^k. They form a
// compatible family, the p-adic integer 1/a.
func Inverses(a, p, k int) []int {
    var out []int
    q := 1
    for j := 1; j <= k; j++ {
        q *= p
        for x := 1; x < q; x++ {
            if Mod(a*x, q) == 1 {
                out = append(out, x)
                break
            }
        }
    }
    return out
}
```

## How large the limits are

A path through the tree of @fig:igal-tree is a sequence of binary digits $b_1, b_2, \dots$, with $x_k = b_1 + 2b_2 + \dots + 2^{k-1}b_k$. Every sequence of digits gives a path. So $\mathbb{Z}_2$ is in bijection with the set of all 0-1 sequences. By Cantor's diagonal argument (@thm:cantor-diagonal), $\mathbb{Z}_2$ is uncountable. The integers form the paths whose digits end in all zeros or all ones.

::: proposition prop:igal-zhat-product (The profinite integers as a product) {lean="none: the statement compares the profinite integers with a product of p-adic integers, which is left to a later pass"}
The map that sends $(a_n)_n \in \widehat{\mathbb{Z}}$ to the family $\big((a_{\ell^k})_{k \geq 1}\big)_{\ell}$, over all primes $\ell$, is an isomorphism of rings
$$ \widehat{\mathbb{Z}} \to \prod_{\ell \text{ prime}} \mathbb{Z}_\ell . $$
In particular $\widehat{\mathbb{Z}}$ is uncountable, while its subgroup $\mathbb{Z}$ is countable.
:::

::: proof
The map is a ring homomorphism, since the operations act level by level. It is one to one: if $a_{\ell^k} = 0$ for all prime powers, write $n = \ell_1^{k_1}\cdots\ell_r^{k_r}$. Compatibility gives $a_n \equiv 0$ modulo each $\ell_i^{k_i}$, so $a_n = 0$ by the Chinese remainder theorem (@cor:rcrt-f1).

It is onto. Given $x^{(\ell)} \in \mathbb{Z}_\ell$ for each $\ell$, let $a_n$ be the class with $a_n \equiv x^{(\ell)}_{k} \pmod{\ell^{k}}$ for each prime power $\ell^{k}$ that exactly divides $n$. If $m \mid n$, then $a_n \bmod m$ satisfies the conditions that define $a_m$. So the family is compatible, and it maps to the given one. The last claim follows from the uncountable factor $\mathbb{Z}_2$.
:::

Under this isomorphism the family $e$ of @ex:igal-not-power is $(0, 1, 1, 1, \dots)$: zero in $\mathbb{Z}_2$ and one in $\mathbb{Z}_\ell$ for each odd $\ell$. This explains $e^2 = e$, and it shows again that $e$ is not an integer. The Frobenius is $(1, 1, 1, \dots)$ in every factor.

::: check chk:igal-limits
1. Write the 3-adic integer $-1$ as a sequence $(x_1, x_2, x_3)$ of residues modulo $3, 9, 27$.
2. Find $1/5$ in $\mathbb{Z}_2$ to the level $2^4$.
3. Which element of $\mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_5 \times \cdots$ corresponds to the integer 6?
:::
