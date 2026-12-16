---
title: Two theorems, one proof
---

A3 proved the structure theorem for finitely generated abelian groups (@thm:fab-structure), and A2 proved the rational and Jordan forms. Chapter 9 proved one theorem over every principal ideal domain. Over $\mathbb{Z}$ it is the theorem of A3, and over $F[x]$, applied to $V_T$, it is the theorem of A2. So each notion on one side has a partner on the other.

| Abelian groups, over $\mathbb{Z}$ | Operators, over $F[x]$ |
| --- | --- |
| an integer $n > 0$ | a monic polynomial $f$ |
| a prime $p$ | a monic irreducible polynomial $q$ |
| a finite abelian group $G$ | the module $V_T$ of an operator |
| the cyclic group $\mathbb{Z}/n$ | $F[x]/(f)$, with $x$ acting by the companion matrix $C(f)$ |
| the order $\lvert G \rvert$ | the characteristic polynomial $\chi_T$ |
| the exponent of $G$ | the minimal polynomial $m_T$ |
| the order of an element | the minimal polynomial $m_{T,v}$ of a vector |
| $G$ is cyclic: the exponent is the order | $T$ is cyclic: $m_T = \chi_T$ |
| the $p$-part of $G$ | the primary component $\ker q(T)^k$ for large $k$ |
| $\mathbb{Z}/p^k$ | $C(q^k)$, or $J_k(\lambda)$ when $q = x - \lambda$ |
| the invariant factors of $G$ | the similarity invariants of $T$ |
| the elementary divisors of $G$ | the elementary divisors of $T$ |
| groups of order $p^n$ | nilpotent $n \times n$ matrices, with $q = x$ |

The rows come from one proof each. The order of $G = \bigoplus \mathbb{Z}/(d_i)$ is $d_1 \cdots d_t$, and $\chi_T = d_1 \cdots d_s$ by @thm:canf-cayley-hamilton. The exponent of $G$ is $d_t$ (@prop:fab-exponent-element), and $m_T = d_s$. Both statements are @prop:snf-annihilator. The primary components of A2 (@thm:minp-primary-decomposition) are the $p$-parts, since both are the summands for one irreducible element in @prop:snf-crt-split. @fig:canf-dictionary sets the two columns side by side.

::: figure fig:canf-dictionary {fig=a4-canf-dictionary width=0.95}
The dictionary between finite abelian groups and operators. Left: the notions for $\mathbb{Z}$. Right: their partners for $F[x]$. The middle column names the result of Chapter 9 that proves both sides of the row.
:::

The last row gives a count. An abelian group of order $p^n$ is a direct sum of groups $\mathbb{Z}/p^{e_i}$ with $e_1 \geq e_2 \geq \dots$ and $\sum e_i = n$. A nilpotent $n \times n$ matrix has $\chi = x^n$, and its elementary divisors are the powers $x^{e_i}$ with $\sum e_i = n$. On both sides the classes correspond to the partitions of $n$.

::: example ex:canf-dictionary (Order p to the fourth, size four)
The partitions of $4$ are $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ and $1 + 1 + 1 + 1$. So there are $5$ abelian groups of order $p^4$ up to isomorphism (@prop:fab-count-p-power):
$$ \mathbb{Z}/p^4, \quad \mathbb{Z}/p^3 \oplus \mathbb{Z}/p, \quad \mathbb{Z}/p^2 \oplus \mathbb{Z}/p^2, \quad \mathbb{Z}/p^2 \oplus (\mathbb{Z}/p)^2, \quad (\mathbb{Z}/p)^4 . $$
There are $5$ nilpotent $4 \times 4$ matrices up to similarity, over each field:
$$ J_4(0), \quad J_3(0) \oplus J_1(0), \quad J_2(0) \oplus J_2(0), \quad J_2(0) \oplus J_1(0)^{\oplus 2}, \quad 0 . $$
The partition $2 + 2$ gives $\mathbb{Z}/p^2 \oplus \mathbb{Z}/p^2$ and the matrix $N_1$ of @ex:canf-similar-pair. The partition $2 + 1 + 1$ gives $N_2$. The count of elements killed by $p$ in the group, $p^{\,\text{number of parts}}$, matches the dimension of the kernel of the matrix, the number of parts.
:::

The dictionary has limits. The ring $\mathbb{Z}/p$ is a field with $p$ elements, but $F[x]/(q)$ is a field of dimension $\deg q$ over $F$, and it is infinite when $F$ is. So the order of a group is a number, while its partner is a polynomial whose degree is a dimension. The units of $\mathbb{Z}$ are $\pm 1$, while the units of $F[x]$ are all the nonzero constants. Each is the reason for a choice: positive generators on one side, monic ones on the other.

::: pitfall
The dictionary matches modules, not their elements one by one. The group $\mathbb{Z}/4$ has $4$ elements, and its partner $F[x]/(x^2)$ for $F = \mathbb{Q}$ has infinitely many. What corresponds is the pattern of submodules and the invariants of the structure theorem.
:::

::: check chk:canf-dictionary
1. Which operator corresponds to the group $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, with $p = 2$ and $q = x$?
2. Translate the fact "a finite abelian group with an element of order equal to the exponent" into the language of operators.
3. How many abelian groups of order $p^3$ are there, and how many nilpotent $3 \times 3$ matrices up to similarity?
:::
