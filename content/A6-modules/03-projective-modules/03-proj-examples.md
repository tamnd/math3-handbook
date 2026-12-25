---
title: Projective modules that are not free
---

## Summands of the ring

Let $e$ be an idempotent of $R$. Then $1 - e$ is idempotent too, and every $r \in R$ is $re + r(1 - e)$. If $re = s(1 - e)$, then multiplying on the right by $e$ gives $re = re^2 = s(1 - e)e = 0$. So
$$ R = Re \oplus R(1 - e) $$ {#eq:proj-ring-split}
as left $R$-modules, and $Re$ and $R(1 - e)$ are projective by @thm:proj-equivalent. They are free only in special cases. A product of two rings has the idempotents $(1, 0)$ and $(0, 1)$, and the Chinese remainder theorem (@thm:rcrt-crt) makes $\mathbb{Z}/6$ such a product.

::: proposition prop:proj-crt-summands (Summands of Z/6)
As modules over $R = \mathbb{Z}/6$, the submodules $3R = \{0, 3\} \cong \mathbb{Z}/2$ and $4R = \{0, 2, 4\} \cong \mathbb{Z}/3$ are projective and not free, and $R = 3R \oplus 4R$.
:::

::: proof
In $R$, $3^2 = 9 = 3$, $4^2 = 16 = 4$, $3 + 4 = 1$ and $3 \cdot 4 = 0$. So $3$ is an idempotent and $4 = 1 - 3$, and @eq:proj-ring-split gives $R = 3R \oplus 4R$, with both summands projective. A free $R$-module of rank $n$ has $6^n$ elements, and $3R$ and $4R$ have $2$ and $3$. So they are not free.
:::

::: lean prop:proj-crt-summands
:::

@fig:proj-crt shows the two idempotents. The same holds for every product $R = R_1 \times R_2$ of two nonzero rings: the left ideal $R_1 \times 0$ is projective, and it is not free when $R_1$ and $R_2$ are finite, by counting elements as above.

::: figure fig:proj-crt {fig=a6-proj-crt width=0.9}
The map $n \mapsto (n \bmod 2, n \bmod 3)$ identifies $\mathbb{Z}/6$ with $\mathbb{Z}/2 \times \mathbb{Z}/3$. The idempotents $e = 3$ and $1 - e = 4$ go to $(1, 0)$ and $(0, 1)$, with $3 + 4 = 1$ and $3 \cdot 4 = 0$. So $\mathbb{Z}/6 = 3\,\mathbb{Z}/6 \oplus 4\,\mathbb{Z}/6$, and the two summands are projective $\mathbb{Z}/6$-modules that are not free.
:::

## The columns of a matrix ring

Let $S = M_n(k)$ with $k$ a field and $n \geq 2$, and let $e_{ii}$ be the matrix units on the diagonal. They are idempotents with $e_{11} + \cdots + e_{nn} = 1$ and $e_{ii}e_{jj} = 0$ for $i \neq j$. For a matrix $a$, the product $ae_{jj}$ keeps column $j$ of $a$ and makes the other columns $0$.

::: proposition prop:proj-columns (The columns of a matrix ring) {lean="none: the proof needs a rank count for modules over a matrix ring, a long argument that is not in Lean yet"}
The left $S$-module $V = k^n$ of columns is projective and not free over $S = M_n(k)$, and $S \cong V^n$.
:::

::: proof
Every matrix is the sum of its columns, $a = ae_{11} + \cdots + ae_{nn}$, and the sum is direct, since $ae_{jj}$ is $0$ outside column $j$. So $S = Se_{11} \oplus \cdots \oplus Se_{nn}$ as left $S$-modules. The module $Se_{jj}$ is the set of matrices that are $0$ outside column $j$, and $ae_{jj} \mapsto ae_j$, which sends the matrix to its column $j$, is an isomorphism $Se_{jj} \to V$ of left $S$-modules, since $b(ae_{jj})e_j = b(ae_j)$. So $S \cong V^n$, and $V$ is a direct summand of the free module $S$. It is projective by @thm:proj-equivalent. A free $S$-module of rank $m$ has dimension $mn^2$ over $k$, and $V$ has dimension $n$, which is not a multiple of $n^2$. So $V$ is not free.
:::

@fig:proj-columns draws the case $n = 2$. Chapter 10 proves that every module over $M_n(k)$ is a direct sum of copies of $V$. Chapter 14 shows that $M_n(k)$-modules and $k$-modules behave in the same way, with $V$ in the place of $k$; freeness is one of the few things that this exchange loses.

::: figure fig:proj-columns {fig=a6-proj-columns width=0.9}
Each matrix is the sum of its two columns, $A = Ae_{11} + Ae_{22}$. So $M_2(k) = M_2(k)e_{11} \oplus M_2(k)e_{22}$ as left modules. Each summand is the module $k^2$ of column vectors, which is projective but not free over $M_2(k)$.
:::

## Over a principal ideal domain

::: theorem thm:proj-pid-free (Projective modules over a principal ideal domain)
Let $R$ be a principal ideal domain. Every finitely generated projective $R$-module is free.
:::

::: proof
Let $P$ be finitely generated and projective. By @thm:proj-equivalent, $P$ is a direct summand of some $R^n$, so it is a submodule of $R^n$. A submodule of $R^n$ over a principal ideal domain is free (@thm:snf-submodule-free).
:::

::: lean thm:proj-pid-free
:::

So over $\mathbb{Z}$, over $k[x]$ and over a field, the finitely generated projective modules are the free ones, and a module such as $\mathbb{Z}/n$ with $n \geq 2$ is not projective. The theorem holds without the condition "finitely generated", since a submodule of any free module over a principal ideal domain is free, but A4 proved the finite case only. The examples above show that the theorem can fail when $R$ has idempotents other than $0$ and $1$, for instance in a product of rings or in a matrix ring. The next section shows that it also fails for a domain that is not a principal ideal domain.

::: check chk:proj-examples
1. List the idempotents of $\mathbb{Z}/10$, and write $\mathbb{Z}/10$ as a sum of two projective modules that are not free.
2. Over $S = M_3(k)$, find the dimension over $k$ of $Se_{11} \oplus Se_{22}$. Is it free?
3. Is $\mathbb{Q}$ a projective $\mathbb{Q}[x]$-module, with $x$ acting as $0$?
:::
