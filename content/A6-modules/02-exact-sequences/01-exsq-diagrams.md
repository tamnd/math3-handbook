---
title: Exact sequences and diagrams
---

## Exact sequences of modules

Let $R$ be a ring, not necessarily commutative. A sequence of homomorphisms of left $R$-modules
$$ \cdots \to M_{i-1} \xrightarrow{\ f_{i-1}\ } M_i \xrightarrow{\ f_i\ } M_{i+1} \to \cdots $$
is exact at $M_i$ when $\operatorname{im} f_{i-1} = \ker f_i$, and [[exact-sequence|exact]] when it is exact at each inner term. This is the definition of A2 (@def:quo-exact-sequence) and of A4, Chapter 8, and it uses only kernels and images, so it holds word for word over any ring. Exactness at $M_i$ has two halves: $f_i f_{i-1} = 0$ says that the image lies in the kernel, and the other half says that every element killed by $f_i$ comes from $M_{i-1}$.

::: example ex:exsq-two (Multiplication by two)
The sequence $0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}/2 \to 0$, with $\pi$ the reduction modulo $2$, is exact. At the first $\mathbb{Z}$: multiplication by $2$ is one to one. At the second $\mathbb{Z}$: the image of the first map is $2\mathbb{Z}$, the even numbers, and these are the numbers that reduce to $0$. At $\mathbb{Z}/2$: $\pi$ is onto. @fig:exsq-sequence follows the elements.
:::

::: figure fig:exsq-sequence {fig=a6-exsq-sequence width=0.85}
The sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ on the integers from $-2$ to $2$ and from $-4$ to $4$. Each $n$ goes down to $2n$, and each $m$ goes to $m$ modulo $2$. The coloured even numbers are the image of the first map and the kernel of the second.
:::

## Kernels and cokernels

The kernel of $f: M \to N$ measures how far $f$ is from one to one. The cokernel measures how far it is from onto: $\operatorname{coker} f = N / \operatorname{im} f$. Both are left $R$-modules, and the sequence
$$ 0 \to \ker f \to M \xrightarrow{\ f\ } N \to \operatorname{coker} f \to 0 $$ {#eq:exsq-four-term}
is exact, with the inclusion on the left and the quotient map on the right. So $f$ is an isomorphism exactly when its kernel and its cokernel are both zero.

For a linear map $A: V \to V$ of a vector space of finite dimension, @eq:exsq-four-term reads $0 \to \ker A \to V \to V \to \operatorname{coker} A \to 0$. Cut it at the image: $0 \to \ker A \to V \to \operatorname{im} A \to 0$ and $0 \to \operatorname{im} A \to V \to \operatorname{coker} A \to 0$ are short exact. By A2 (@cor:quo-alternating-sum), $\dim V = \dim \ker A + \dim \operatorname{im} A$ and $\dim V = \dim \operatorname{im} A + \dim \operatorname{coker} A$. So $\dim \ker A = \dim \operatorname{coker} A$. The same cut works for any exact sequence $0 \to V_1 \to \cdots \to V_n \to 0$ of spaces of finite dimension, and gives $\sum_i (-1)^i \dim V_i = 0$ (@exr:exsq-alternating).

## Commutative diagrams

A diagram of modules has modules at its corners and homomorphisms on its arrows. Following arrows one after the other gives a path, and each path gives a composite map.

::: definition def:exsq-commutative-diagram (Commutative diagram)
A diagram of modules and homomorphisms is a *commutative diagram* when any two paths with the same start and the same end give the same composite.
:::

::: lean def:exsq-commutative-diagram
:::

For a square with $f: A \to B$, $g: C \to D$ on the top and the bottom and $a: A \to C$, $b: B \to D$ on the sides, the condition is $bf = ga$. A map of short exact sequences is a commutative diagram
$$ \begin{array}{ccccccccc} 0 & \to & A & \xrightarrow{f} & B & \xrightarrow{g} & C & \to & 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c & & \\ 0 & \to & A' & \xrightarrow{f'} & B' & \xrightarrow{g'} & C' & \to & 0 \end{array} $$ {#eq:exsq-ses-map}
with exact rows. It says $bf = f'a$ and $cg = g'b$.

::: example ex:exsq-multiplication (Multiplication by an element of the center)
Let $z$ be in the center of $R$ (A4, @def:rng-center). For a left module $M$, multiplication by $z$ is a homomorphism $\mu_z: M \to M$, since $z(rm) = r(zm)$. For any homomorphism $f: M \to N$, $f(zm) = zf(m)$, so $f\mu_z = \mu_z f$. So multiplication by $z$ on each term of a short exact sequence gives a map of short exact sequences. For $R = \mathbb{Z}$ and the sequence $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$, multiplication by $n$ gives the diagram of @sec:exsq-snake. Over $M_2(k)$, multiplication by a matrix that is not a scalar is not a homomorphism of the columns, since it does not commute with all of $M_2(k)$.
:::

## Diagrams in a category {#sec:exsq-diagrams-link link=F6}

F6 defines a [[commutative-diagram|commutative diagram]] in any category (@def:cat-commutative-diagram), with objects at the corners and morphisms on the arrows. The left $R$-modules and their homomorphisms form a category, and @def:exsq-commutative-diagram is the case of this category. The rest of the chapter needs only the definition above.

::: check chk:exsq-diagrams
1. Is $0 \to \mathbb{Z}/2 \xrightarrow{f} \mathbb{Z}/4 \xrightarrow{g} \mathbb{Z}/4$ exact, with $f(x) = 2x$ and $g(x) = 2x$?
2. Find the kernel and the cokernel of multiplication by $6$ on $\mathbb{Z}/9$.
3. A square has $f = g = 2$ on $\mathbb{Z}$ and $a = 3$. Which map $b: \mathbb{Z} \to \mathbb{Z}$ makes it commute?
:::
