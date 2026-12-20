---
title: Exact sequences
---

## Exact sequences of modules

A2, Chapter 2 defines [[exact-sequence|exact sequences]] of vector spaces (@def:quo-exact-sequence). The definition uses only kernels and images, so it works for modules. A sequence of homomorphisms
$$ \cdots \to M_{i-1} \xrightarrow{\ f_{i-1}\ } M_i \xrightarrow{\ f_i\ } M_{i+1} \to \cdots $$
is exact at $M_i$ when $\operatorname{im} f_{i-1} = \ker f_i$, and exact when it is exact at each inner module. A [[short-exact-sequence|short exact sequence]] is an exact sequence
$$ 0 \to N \xrightarrow{\ f\ } M \xrightarrow{\ g\ } P \to 0 . $$
Exactness at $N$ says that $f$ is injective, exactness at $P$ that $g$ is onto, and exactness at $M$ that $\operatorname{im} f = \ker g$. So $N$ is a copy of a submodule of $M$, and $P \cong M/f(N)$ by the first isomorphism theorem.

::: example ex:modh-exact (Short exact sequences)
1. For a submodule $N$ of $M$, the inclusion and the quotient map give $0 \to N \to M \to M/N \to 0$.
2. For a homomorphism $\varphi: M \to N$, the sequence $0 \to \ker\varphi \to M \to N \to \operatorname{coker}\varphi \to 0$ is exact.
3. For $n \geq 1$, the sequence $0 \to \mathbb{Z} \xrightarrow{\ n\ } \mathbb{Z} \to \mathbb{Z}/n \to 0$ is exact, where the first map is multiplication by $n$ and the second is reduction modulo $n$. @fig:modh-exact draws it for $n = 3$.
4. The sequence $0 \to \mathbb{Z}/2 \xrightarrow{\ f\ } \mathbb{Z}/4 \xrightarrow{\ g\ } \mathbb{Z}/2 \to 0$ with $f(x) = 2x$ and $g(x) = x$ modulo $2$ is exact.
5. For two modules, $0 \to N \xrightarrow{\ \iota_1\ } N \oplus P \xrightarrow{\ p_2\ } P \to 0$ is exact.
:::

::: figure fig:modh-exact {fig=a4-modh-exact width=0.85}
The short exact sequence $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/3 \to 0$. Top: the integers. Middle: their images under multiplication by $3$, the multiples of $3$, among the integers. Bottom: the three classes modulo $3$. The image of the first map is the class of $0$, the kernel of the second map.
:::

## Split sequences

Examples 3 and 5 look alike: in each, the middle module is built from the two ends. In Example 5 it is their direct sum. In Example 3 it is not: $\mathbb{Z}$ is not isomorphic to $\mathbb{Z} \oplus \mathbb{Z}/n$ for $n \geq 2$, since $\mathbb{Z}$ has no nonzero element $a$ with $na = 0$.

::: definition def:modh-split (Split exact sequence)
A short exact sequence $0 \to N \xrightarrow{f} M \xrightarrow{g} P \to 0$ is a **split exact sequence**, or *splits*, when there is a homomorphism $s: P \to M$ with $g s = \mathrm{id}_P$.
:::

::: lean def:modh-split
:::

::: theorem thm:modh-split (The splitting lemma)
For a short exact sequence $0 \to N \xrightarrow{f} M \xrightarrow{g} P \to 0$ of $R$-modules, the following are equivalent.

1. There is a homomorphism $s: P \to M$ with $gs = \mathrm{id}_P$.
2. There is a homomorphism $r: M \to N$ with $rf = \mathrm{id}_N$.
3. There is an isomorphism $h: N \oplus P \to M$ with $h(n, 0) = f(n)$ and $g(h(n, p)) = p$ for all $n \in N$, $p \in P$.
:::

::: proof
3 implies 1 and 2. Put $s(p) = h(0, p)$, so that $gs(p) = p$. Put $r = p_1 h^{-1}$, where $p_1(n, p) = n$. Then $rf(n) = p_1 h^{-1} h(n, 0) = n$.

1 implies 3. Put $h(n, p) = f(n) + s(p)$. It is a homomorphism, $h(n, 0) = f(n)$, and $g h(n, p) = gf(n) + gs(p) = 0 + p = p$, since $gf = 0$. It is injective: if $f(n) + s(p) = 0$, apply $g$ to get $p = 0$, and then $f(n) = 0$ gives $n = 0$. It is onto: for $m \in M$ put $p = g(m)$. Then $g(m - s(p)) = p - p = 0$, so $m - s(p) = f(n)$ for some $n$, by exactness at $M$, and $m = h(n, p)$.

That 2 implies 3 is @exr:modh-splitting-lemma. It builds $h^{-1}(m) = (r(m), g(m))$.
:::

::: lean thm:modh-split
:::

So a short exact sequence splits exactly when the middle module is the direct sum of the two ends, in a way that fits the maps. Then $f(N)$ is a direct summand of $M$, with complement $s(P)$.

::: example ex:modh-split (Sequences that split and sequences that do not)
1. Over a field every short exact sequence splits (A2, @prop:quo-split): a basis of $P$ lifts to $M$, and the lift defines $s$.
2. The sequence $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ does not split for $n \geq 2$. A map $s: \mathbb{Z}/n \to \mathbb{Z}$ is zero, since $\mathbb{Z}$ has no nonzero element killed by $n$. So $gs = 0 \neq \mathrm{id}$.
3. The sequence $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ of @ex:modh-exact does not split. A map $s$ with $gs = \mathrm{id}$ would send $1$ to an element $y$ of order $2$ with $g(y) = 1$. But $2$ is the only element of order $2$ in $\mathbb{Z}/4$, and $g(2) = 0$. Its neighbour $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ splits. @fig:modh-split draws the two side by side.
:::

::: figure fig:modh-split {fig=a4-modh-split width=0.85}
Two short exact sequences with the same ends $\mathbb{Z}/2$. Left: the middle module $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ has an element of order $2$ over each element of the right end, and the dashed arrow picks one, a splitting. Right: in $\mathbb{Z}/4$ the elements over $1$ are $1$ and $3$, both of order $4$, so no homomorphism picks one of them.
:::

The universal property of free modules gives a large class of sequences that split.

::: proposition prop:modh-free-splits (Sequences that end in a free module split)
If $P$ is free, then every short exact sequence $0 \to N \to M \xrightarrow{g} P \to 0$ splits, and $M \cong N \oplus P$.
:::

::: proof
Let $(e_i)$ be a basis of $P$. Since $g$ is onto, choose $m_i \in M$ with $g(m_i) = e_i$. By @thm:modh-free-universal there is a homomorphism $s: P \to M$ with $s(e_i) = m_i$. Then $gs$ and $\mathrm{id}_P$ agree on the basis, so $gs = \mathrm{id}_P$ by the uniqueness in the same theorem.
:::

::: lean prop:modh-free-splits
:::

For example, let $\varphi: M \to \mathbb{Z}^k$ be an onto homomorphism of abelian groups. Then $M \cong \ker\varphi \oplus \mathbb{Z}^k$. Chapter 9 uses this to split off the free part of a module over a principal ideal domain.

::: check chk:modh-exact
1. Is $0 \to \mathbb{Z}/3 \xrightarrow{f} \mathbb{Z}/9 \xrightarrow{g} \mathbb{Z}/3 \to 0$, with $f(x) = 3x$ and $g(x) = x$ modulo $3$, exact? Does it split?
2. Is $0 \to \mathbb{Z}/2 \xrightarrow{f} \mathbb{Z}/6 \xrightarrow{g} \mathbb{Z}/3 \to 0$, with $f(x) = 3x$ and $g(x) = x$ modulo $3$, exact? Does it split?
3. Let $\varphi: \mathbb{Z}^3 \to \mathbb{Z}$, $\varphi(a, b, c) = a + b + c$. Find a splitting $s$, and a basis of $\ker\varphi$.
:::
