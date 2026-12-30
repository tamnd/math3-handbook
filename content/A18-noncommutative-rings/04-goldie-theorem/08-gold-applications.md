---
title: Applications
---

Three consequences follow from the theorem: torsion modules over Goldie rings, prime factor rings of Noetherian rings inside matrix rings, and a second proof that Noetherian domains are Ore.

## Torsion

::: proposition prop:gold-torsion (The torsion submodule) {lean="none: Mathlib has no Goldie rings"}
Let $R$ be a semiprime left Goldie ring, $C$ the set of its regular elements, and $M$ a left $R$-module. Then
$$ T(M) = \{ m \in M : cm = 0 \text{ for some } c \in C \} $$
is a submodule of $M$.
:::

::: proof
If $R = 0$, then $M = 0$ and there is nothing to prove. Let $R \neq 0$. By @thm:gold-goldie, $C$ satisfies the left Ore condition. We have $0 \in T(M)$, and $-m \in T(M)$ when $m \in T(M)$. Let $m, m' \in T(M)$ with $cm = 0$ and $c'm' = 0$, where $c, c' \in C$. The Ore condition gives $s' \in C$ and $r' \in R$ with $s' c = r' c'$. The element $d = s'c$ is regular, and $dm = s'cm = 0$ and $dm' = r'c'm' = 0$. So $d(m + m') = 0$. Next let $r \in R$. The Ore condition gives $s'' \in C$ and $r'' \in R$ with $s'' r = r'' c$. Then $s''(rm) = r''cm = 0$, so $rm \in T(M)$.
:::

The proof uses only the left Ore condition. Over $\mathbb{Z}$, $T(M)$ is the usual torsion subgroup. In $R$ only $0$ is killed by a regular element, so $T(R) = 0$.

## Prime factor rings of Noetherian rings

Let $R$ be left Noetherian, and let $P$ be a prime ideal. The ring $R/P$ is prime by the last sentence of @prop:prsr-elements, and it is left Noetherian, since its left ideals come from left ideals of $R$ that contain $P$. By @prop:gold-goldie-rings[3] it is left Goldie. By @prop:gold-rank[2],
$$ R/P \subseteq Q(R/P) \cong M_n(D) , \qquad n = \operatorname{u.dim} R/P , $$
for a division ring $D$. So every prime factor ring of a left Noetherian ring is a subring of a matrix ring over a division ring. For $R = M_2(\mathbb{Z})$, the prime $0$ gives $M_2(\mathbb{Q})$, and the prime $M_2(p\mathbb{Z})$ gives $R/P = M_2(\mathbb{F}_p)$, its own ring of fractions.

## Noetherian domains again

Let $R$ be a left Noetherian domain. It is left Goldie by @prop:gold-goldie-rings[3], and it is prime, since $aRb = 0$ gives $ab = 0$. Its regular elements are its nonzero elements. So @thm:gold-goldie makes $R \setminus \{0\}$ a left denominator set, and $R$ is a left Ore domain. This is a second proof of @prop:oreq-noetherian-domain. The proof in Chapter 2 is the uniform dimension in disguise: if $Ra \cap Rb = 0$, it builds an infinite direct sum $Ra \oplus Rab \oplus Rab^2 \oplus \cdots$.

::: check chk:gold-applications

1. Let $R = M_2(\mathbb{Z})$ and $M = M_2(\mathbb{Z}/2)$. Find $T(M)$.
2. For the prime $P = M_2(3\mathbb{Z})$ of $M_2(\mathbb{Z})$, find $n$ and $D$.
3. Why is $T(M)$ a submodule over any ring in which the regular elements form a left denominator set?
:::
