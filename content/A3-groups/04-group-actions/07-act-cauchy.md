---
title: Cauchy's theorem
---

Lagrange's theorem says that the order of an element divides $|G|$. The converse fails: $A_4$ has order 12 and no element of order 6, since its elements have orders 1, 2 and 3. But it holds for primes. If a prime $p$ divides $|G|$, then $G$ has an element of order $p$. The proof below makes $\mathbb{Z}/p$ act on a set built from $G$ and counts fixed points modulo $p$.

## The proof by turning tuples

Let $X$ be the set of $p$-tuples $(a_1, \dots, a_p)$ of elements of $G$ with $a_1 a_2 \cdots a_p = e$. You may choose $a_1, \dots, a_{p-1}$ freely, and then $a_p = (a_1 \cdots a_{p-1})^{-1}$ is forced, so $|X| = |G|^{p - 1}$.

Turning a tuple keeps it in $X$. If $a_1 a_2 \cdots a_p = e$, then
$$ a_2 \cdots a_p a_1 = a_1^{-1} (a_1 a_2 \cdots a_p) a_1 = a_1^{-1} e a_1 = e . $$
So $\mathbb{Z}/p$ acts on $X$, with $1$ turning $(a_1, a_2, \dots, a_p)$ to $(a_2, \dots, a_p, a_1)$ (@fig:act-cauchy-tuples).

::: figure fig:act-cauchy-tuples {fig=a3-act-cauchy-tuples width=0.85}
A tuple with product $e$, on the slots of a pentagon, and its turn, which also has product $e$. The group $\mathbb{Z}/5$ acts on such tuples. A tuple is fixed by the turn exactly when all its entries are equal.
:::

::: theorem thm:act-cauchy (Cauchy's theorem)
Let $G$ be a finite group and $p$ a prime that divides $|G|$. Then $G$ has an element of order $p$.
:::

::: proof
Let $\mathbb{Z}/p$ act on $X$ by turning, as above. It is a $p$-group, so by @prop:act-fixed-points-mod-p,
$$ |X^{\mathbb{Z}/p}| \equiv |X| = |G|^{p - 1} \equiv 0 \pmod p , $$
since $p$ divides $|G|$ and $p - 1 \geq 1$. A tuple is fixed by the turn exactly when $a_1 = a_2 = \dots = a_p$, so the fixed points are the tuples $(a, \dots, a)$ with $a^p = e$. The tuple $(e, \dots, e)$ is one of them. Since their number is a multiple of $p$, there are at least $p - 1 \geq 1$ others, and each gives an element $a \neq e$ with $a^p = e$. Its order divides $p$ and is not 1, so it is $p$.
:::

::: lean thm:act-cauchy
:::

::: example ex:act-cauchy-s3 (The count in S3)
Let $G = S_3$, of order 6.

1. For $p = 3$: $|X| = 6^2 = 36$. The fixed tuples are $(a, a, a)$ with $a^3 = e$: the identity and the two 3-cycles, so 3 of them. And $36 \equiv 3 \equiv 0 \pmod 3$. The other 33 tuples fall into 11 orbits of size 3.
2. For $p = 2$: $|X| = 6$, the pairs $(a, a^{-1})$. The fixed pairs are $(a, a)$ with $a^2 = e$: the identity and the three transpositions, so 4 of them. The other 2 pairs, $(r, r^2)$ and $(r^2, r)$, form one orbit.
3. For $p = 5$, which does not divide 6: $|X| = 6^4 = 1296 \equiv 1 \pmod 5$, and the only fixed tuple is $(e, \dots, e)$, as the program for @fig:act-cauchy-tuples checks.
:::

The count shows more. The number of elements of order $p$ is the number of fixed tuples minus 1, so it is congruent to $-1$ modulo $p$. In $S_3$ there are $2 \equiv -1 \pmod 3$ elements of order 3 and $3 \equiv -1 \pmod 2$ elements of order 2. @exr:act-cauchy-count asks for the proof.

## Consequences

::: corollary cor:act-p-group-orders (p-groups by element orders)
A finite group $G$ is a $p$-group exactly when the order of every element is a power of $p$.
:::

::: proof
If $|G| = p^k$, then the order of every element divides $p^k$ by @cor:cos-order-divides, so it is a power of $p$. Conversely, if a prime $q \neq p$ divided $|G|$, then by @thm:act-cauchy there would be an element of order $q$, which is not a power of $p$.
:::

::: lean cor:act-p-group-orders
:::

Cauchy's theorem gives cyclic subgroups of order $p$. Chapter 5 goes much further. When $p^k$ is the largest power of $p$ that divides $|G|$, the Sylow theorems give subgroups of order $p^k$. They count these subgroups with the same tool, fixed points of a $p$-group modulo $p$.

[Augustin-Louis Cauchy]{.idx} proved the theorem in 1845. The proof here, with tuples and a turn, is due to [James McKay]{.idx} [@mckay1959].

::: check chk:act-cauchy
1. Does a group of order 35 have an element of order 7? Of order 35?
2. In the proof for $p = 2$, what are the orbits of size 2, in words?
3. How many elements of order 2 can a group of order 10 have, by the count modulo 2?
:::
