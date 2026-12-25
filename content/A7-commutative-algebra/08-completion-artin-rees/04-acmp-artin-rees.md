---
title: The Artin-Rees lemma
---

Let $N \subseteq M$. The topology that $N$ inherits from $M$ is given by the submodules $N \cap I^nM$. Is it the $I$-adic topology of $N$? Always $I^nN \subseteq N \cap I^nM$, so we ask for an inclusion in the other direction, with a shift of the index. The proof puts all the powers of $I$ into one ring.

## The Rees algebra

::: definition def:acmp-rees-algebra (Rees algebra)
The **Rees algebra** of the ideal $I$ is the subring
$$ A[It] = \Big\{ \sum_{n} a_n t^n : a_n \in I^n \Big\} = A \oplus It \oplus I^2t^2 \oplus \cdots $$
of the polynomial ring $A[t]$.
:::

::: lean def:acmp-rees-algebra
:::

It is closed under products, since $I^m I^n \subseteq I^{m+n}$. The variable $t$ records the power of $I$ (@fig:acmp-rees). The element $6t$ of $\mathbb{Z}[(2)t]$ lies in degree $1$, and $6 = 6t^0$ is another element, in degree $0$. The element $t$ is not in $\mathbb{Z}[(2)t]$, since $1 \notin (2)$.

::: figure fig:acmp-rees {fig=a7-acmp-rees width=0.7}
The Rees algebra of $I = (2)$ in $\mathbb{Z}$ as a column of graded pieces $I^nt^n$. Row $n$ marks the coefficients in $I^n$ among the integers from $-8$ to $8$. The product with $2t$ goes from each row to the next.
:::

::: proposition prop:acmp-rees-noetherian (Rees algebras are Noetherian)
If $A$ is a Noetherian ring and $I$ is an ideal of $A$, then $A[It]$ is a Noetherian ring.
:::

::: proof
Let $I = (a_1, \dots, a_s)$. Each element of $I^n$ is a sum of terms $a\, a_{i_1} \cdots a_{i_n}$ with $a \in A$. So $A[It]$ is generated as an $A$-algebra by $a_1t, \dots, a_st$, and the map $A[x_1, \dots, x_s] \to A[It]$ with $x_i \mapsto a_it$ is onto. By A4, @cor:noeth-polynomials, the ring $A[x_1, \dots, x_s]$ and its quotients are Noetherian.
:::

::: lean prop:acmp-rees-noetherian
:::

For an $I$-filtration $(M_n)$ of $M$, let $M^* = \bigoplus_{n \ge 0} M_nt^n$ be the group of the finite sums $\sum m_nt^n$ with $m_n \in M_n$. It is a module over $A[It]$ by $(at^i)(mt^n) = (am)\,t^{i+n}$, since $I^iM_n \subseteq M_{i+n}$.

::: lemma lem:acmp-stable-finite (Stable means finitely generated)
Let $A$ be a Noetherian ring, $M$ a finitely generated $A$-module and $(M_n)$ an $I$-filtration of $M$. Then $(M_n)$ is stable exactly when $M^*$ is a finitely generated $A[It]$-module.
:::

::: proof
Each $M_n$ is a finitely generated $A$-module, by A4, @prop:noeth-fg-module. If $IM_n = M_{n+1}$ for all $n \ge c$, then $M_{n+c}t^{n+c} = (I^nt^n)(M_ct^c)$. So finite generating sets of $M_0, M_1t, \dots, M_ct^c$ together generate $M^*$.

Conversely, let $M^*$ be finitely generated. The homogeneous parts of the generators form a finite generating set too, so there is a $c$ for which $M_0, \dots, M_ct^c$ generate $M^*$. For $n \ge c$, compare the terms of degree $n + 1$:
$$ M_{n+1} = \sum_{j=0}^{c} I^{n+1-j}M_j = I \sum_{j=0}^{c} I^{n-j}M_j \subseteq IM_n . $$
So $M_{n+1} = IM_n$.
:::

::: lean lem:acmp-stable-finite
:::

## The lemma

::: theorem thm:acmp-artin-rees (Artin-Rees lemma)
Let $A$ be a Noetherian ring, $I$ an ideal, $M$ a finitely generated $A$-module and $N \subseteq M$ a submodule. Then the filtration $(N \cap I^nM)$ of $N$ is a stable $I$-filtration. So there is a $c \ge 0$ with
$$ N \cap I^nM = I^{n-c}(N \cap I^cM) \qquad \text{for all } n \ge c , $$ {#eq:acmp-artin-rees}
and in particular
$$ I^nN \subseteq N \cap I^nM \subseteq I^{n-c}N \qquad \text{for all } n \ge c . $$ {#eq:acmp-sandwich}
:::

::: proof
The filtration $(I^nM)$ is stable, so $M^* = \bigoplus I^nM\,t^n$ is a finitely generated $A[It]$-module by @lem:acmp-stable-finite. Put $N^* = \bigoplus (N \cap I^nM)\,t^n$. It is closed under $A[It]$, since $I^i(N \cap I^nM) \subseteq N \cap I^{i+n}M$. So it is a submodule of $M^*$. By @prop:acmp-rees-noetherian the ring $A[It]$ is Noetherian, so $N^*$ is finitely generated (A4, @prop:noeth-fg-module). By @lem:acmp-stable-finite, now for the finitely generated module $N$, the filtration $(N \cap I^nM)$ is stable. This is @eq:acmp-artin-rees, and @eq:acmp-sandwich follows since $N \cap I^cM \subseteq N$.
:::

::: lean thm:acmp-artin-rees
:::

This statement is the **Artin-Rees lemma**. By @eq:acmp-sandwich the topology that $N$ inherits from $M$ is the $I$-adic topology of $N$. We call the least $c$ in @eq:acmp-artin-rees the shift.

::: example ex:acmp-artin-rees (The shift for a principal ideal)
Let $M = A = \mathbb{Z}$, $I = (2)$ and $N = (12)$. Then $N \cap I^n = (12)$ for $n \le 2$, and $N \cap I^n = (3 \cdot 2^n) = I^{n-2}N$ for $n \ge 2$. The shift is $c = 2$, the exponent of $2$ in $12$ (@fig:acmp-artin-rees). Now let $A = k[x_1, \dots, x_m]$, $I = (x_1, \dots, x_m)$ and $N = (f)$, where $f \neq 0$ has lowest terms of degree $d$. The lowest terms of a product $gf$ are the product of the lowest terms, since $A$ is a domain. So $gf \in I^n$ exactly when $g \in I^{n-d}$, for $n \ge d$, and $N \cap I^n = I^{n-d}N$. The shift is the order of $f$ at the origin.
:::

::: figure fig:acmp-artin-rees {fig=a7-acmp-artin-rees width=0.8}
Two filtrations of $N = (12)$ in $\mathbb{Z}$ for $I = (2)$. The left column shows the induced filtration $N \cap I^n$, and the right column the filtration $I^nN$. From $n = 2$ on, each entry on the left equals the entry two steps higher on the right.
:::

Both hypotheses are needed. Take $M = \mathbb{Q}$ over $\mathbb{Z}$, $I = (2)$ and $N = \mathbb{Z}$. Then $I^nM = \mathbb{Q}$, so $N \cap I^nM = \mathbb{Z}$ for all $n$, and this filtration is not stable. Here $M$ is not finitely generated. A ring that is not Noetherian appears in @ex:acmp-roots-of-x.

::: check chk:acmp-artin-rees
1. Find the shift $c$ for $N = (40)$ in $\mathbb{Z}$ with $I = (2)$, and with $I = (5)$.
2. Let $N = (y^2 - x^3)$ in $A = k[x, y]$ and $I = (x, y)$. Write $N \cap I^5$ as a power of $I$ times $N$.
3. Which elements of $k[x][t]$ lie in the Rees algebra of $I = (x)$? Write it as a polynomial ring.
:::
