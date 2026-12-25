---
title: Roots of unity in a field
---

The rational numbers contain two roots of unity, $1$ and $-1$. The field $\mathbb{Q}(i)$ contains four. Kronecker's theorem describes the roots of unity in a number field $K$ as the integers of house $1$. The finiteness theorem then says that there are not many.

::: proposition prop:nfld-roots-of-unity (The roots of unity in a number field)
Let $K$ be a number field of degree $n$, and let $\mu_K$ be the set of all roots of unity in $K$.

1. $\mu_K$ is a finite cyclic group under multiplication. Its order $w_K$ is even.
2. If $K$ contains a primitive $m$-th root of unity, then $m$ divides $w_K$ and $\varphi(m)$ divides $n$. In particular, $\varphi(w_K)$ divides $n$.
3. If $K$ has a real embedding, then $\mu_K = \{1, -1\}$ and $w_K = 2$.
:::

::: proof
1. Products and inverses of roots of unity are roots of unity, so $\mu_K$ is a group. A root of unity is an algebraic integer, and its conjugates have absolute value $1$. By @thm:nfld-bounded with $B = 1$ the set $\mu_K$ is finite. A finite subgroup of the multiplicative group of a field is cyclic (A3, @prop:fab-field-cyclic). It contains $-1$, which has order $2$, so $w_K$ is even.
2. A primitive $m$-th root of unity is an element of order $m$ of $\mu_K$, so $m \mid w_K$. It generates a subfield of $K$ of degree $\varphi(m)$ over $\mathbb{Q}$ (A5, @thm:cycl-irreducible). The degree of a subfield divides $n$ by the tower law. A generator of $\mu_K$ is a primitive $w_K$-th root of unity, which gives the last claim.
3. A real embedding is injective, and it sends $\mu_K$ to real roots of unity. These are $1$ and $-1$.
:::

::: lean prop:nfld-roots-of-unity
:::

By part 3, a field of odd degree contains only $\pm 1$, and so does every totally real field. Part 2 bounds $w_K$, because $\varphi(m)$ tends to infinity with $m$ (@exr:nfld-roots-of-unity). Its converse fails: $\varphi(4) = 2$ divides the degree of $\mathbb{Q}(\sqrt 2)$, but this field has no root of unity of order $4$. @exr:nfld-roots-of-unity proves the finiteness in another way, with the bound $w_K \leq 2n^2$.

::: example ex:nfld-quadratic-units (Quadratic fields)
Let $K$ be a quadratic field, and let $m = w_K$. Then $\varphi(m)$ divides $2$ and $m$ is even. The even $m$ with $\varphi(m) \leq 2$ are $2$, $4$ and $6$. If $m = 4$, then $i \in K$ and $K = \mathbb{Q}(i)$. If $m = 6$, then $\zeta_6 = (1 + \sqrt{-3})/2$ is in $K$ and $K = \mathbb{Q}(\sqrt{-3})$. So
$$ w_K = \begin{cases} 4 & \text{for } K = \mathbb{Q}(i), \\ 6 & \text{for } K = \mathbb{Q}(\sqrt{-3}), \\ 2 & \text{for every other quadratic field.} \end{cases} $$ {#eq:nfld-w-quadratic}
:::

@fig:nfld-roots-of-unity shows three cases.

::: figure fig:nfld-roots-of-unity {fig=t2-nfld-roots-of-unity width=0.95}
The integers of $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-3})$ and $\mathbb{Q}(\sqrt{-2})$ near $0$, with the unit circle. The four, six and two integers on the circle are the roots of unity of these fields.
:::

In an imaginary quadratic field the two conjugates of $\alpha$ have the same absolute value. So the roots of unity are the integers on the unit circle, and a look at the lattice finds them.

::: example ex:nfld-cyclotomic-w (Cyclotomic fields)
Let $m \geq 1$ and $K = \mathbb{Q}(\zeta_m)$. Then $w_K = m$ if $m$ is even, and $w_K = 2m$ if $m$ is odd. To see it, let $M$ be this number. It is even, and $K$ contains a primitive $M$-th root of unity: $\zeta_m$ for even $m$, and $-\zeta_m$ for odd $m$. So $M \mid w_K$. Write $w_K = Mt$. By part 2 of the proposition $\varphi(Mt)$ divides $[K : \mathbb{Q}] = \varphi(m) = \varphi(M)$. For $t \geq 2$ and even $M$ we have $\varphi(Mt) > \varphi(M)$: a prime $p \mid t$ with $p \mid M$ gives a factor $p$, and an odd prime $p \nmid M$ gives a factor $p - 1 \geq 2$. So $t = 1$.
:::

So $\mathbb{Q}(\zeta_5)$ contains ten roots of unity, the powers of $-\zeta_5$. This also shows that $\mathbb{Q}(\zeta_m)$ and $\mathbb{Q}(\zeta_{m'})$ are different fields for different even $m$ and $m'$.

The roots of unity are the first invertible elements of $\mathcal{O}_K$ that we can describe completely. In $\mathbb{Z}[\sqrt 2]$ there are more: $1 + \sqrt 2$ has the inverse $\sqrt 2 - 1$, and its powers are all different. Chapter 7 describes all invertible elements, and there $\mu_K$ is the finite part of the answer.

We also have what the opening asked for. The integers of $\mathbb{Q}(\sqrt{-26})$ are the numbers $a + b\sqrt{-26}$, and their ring is a lattice with the invertible elements $\pm 1$. What fails for $y^2 + 26 = x^3$ is not the choice of the integers but unique factorization. The repair needs ideals, and before them a way to compute $\mathcal{O}_K$. This is the subject of Chapter 2.

::: check chk:nfld-roots-of-unity
1. Which orders can a root of unity have in a field of degree $4$?
2. How many roots of unity are in $\mathbb{Q}(\sqrt[4]{-2})$, a field of degree $4$ that contains $\sqrt{-2}$? Use that it contains neither $i$ nor $\sqrt{-3}$ nor $\zeta_5$.
3. Find $w_K$ for $K = \mathbb{Q}(\zeta_9)$.
:::
