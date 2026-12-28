---
title: Involutions
---

In 1954 Richard Brauer spoke at the International Congress of Mathematicians on groups of even order. He announced a theorem that he had found with his student Fowler, and it became the starting point of the classification [@solomon2001]. It says that one small subgroup controls the size of a whole simple group.

## Pairs of involutions

An *involution* is an element of order 2. The alternating group $A_5$ has 15 of them, the products such as $(1\ 2)(3\ 4)$. We take all $15 \cdot 15 = 225$ pairs $(u, v)$ of involutions and compute the products $uv$.

| order of $uv$ | 1 | 2 | 3 | 5 |
| --- | --- | --- | --- | --- |
| number of pairs | 15 | 30 | 60 | 120 |

In @fig:cfsg-involutions each pair is a cell.

::: figure fig:cfsg-involutions {fig=a15-cfsg-involutions width=0.7}
The pairs of involutions of $A_5$. The rows and the columns are the 15 involutions, in five blocks of three. Two involutions in the same block commute. The colour of a cell gives the order of the product: 1 on the diagonal, 2 in the rest of the diagonal blocks, 3 or 5 outside. Each row has one cell of order 1, two of order 2, four of order 3 and eight of order 5.
:::

The group $A_5$ has 15 elements of order 2, 20 of order 3 and 24 of order 5. So each involution is a product of two involutions in $30/15 = 2$ ways, each element of order 3 in $60/20 = 3$ ways, and each element of order 5 in $120/24 = 5$ ways. These numbers are small. The reason is a short computation. If $x = uv$ with involutions $u$ and $v$, then
$$
uxu^{-1} = u\,uv\,u = vu = x^{-1} .
$$ {#eq:cfsg-invert}
So $u$ inverts $x$. If we know $x$, there are not many choices for $u$, and then $v = ux$ is determined.

::: definition def:cfsg-centralizer (The centralizer of an involution) {lean="none: Subgroup.centralizer of one element"}
Let $u$ be an element of order 2 in a group $G$. The **centralizer of an involution** $u$ is the subgroup $C_G(u)$ of the elements that commute with $u$.
:::

The number of conjugates of $u$ is $|G|/|C_G(u)|$ (@prop:act-class-size). So a small centralizer means many involutions. If $G$ has $t$ involutions, then $t^2$ pairs must be shared by $|G|$ products. The proof makes this precise.

::: lemma lem:cfsg-pairs (Counting pairs) {lean="none: not in Mathlib"}
Let $G$ be a group with exactly $t \ge 1$ involutions. For $x \in G$ let $b(x)$ be the number of pairs $(u, v)$ of involutions with $uv = x$.

1. $b(1) = t$, and $b(x) \le |C_G(x)|$ for each $x \ne 1$.
2. If $x$ is an involution, then $b(x) \le |C_G(x)| - 2$.
3. Let $k$ be the number of conjugacy classes of elements $x \ne 1$ that are involutions or products of two involutions. Then $t(t + 1) \le k\,|G|$.
:::

::: proof
*Part 1.* If $uv = 1$, then $v = u^{-1} = u$. So $b(1) = t$. Let $x \ne 1$. If $b(x) = 0$, there is nothing to prove. Otherwise fix a pair $(u_0, v_0)$ with $u_0v_0 = x$. For each pair $(u, v)$ with $uv = x$ both $u$ and $u_0$ invert $x$ by @eq:cfsg-invert. So $u_0^{-1}u$ commutes with $x$, and $u \in u_0C_G(x)$. This coset has $|C_G(x)|$ elements, and $u$ determines $v = ux$. Hence $b(x) \le |C_G(x)|$.

*Part 2.* Let $x$ be an involution and $uv = x$. Then $u$ inverts $x$, and $x^{-1} = x$, so $u \in C_G(x)$. Also $u \ne 1$. If $u = x$, then $v = 1$, and this is no involution. So $u$ is one of the $|C_G(x)| - 2$ other elements of $C_G(x)$.

*Part 3.* There are $t^2$ pairs. Their products are $1$ or lie in the $k$ classes $K_1, \dots, K_k$ of the statement. The number $b(x)$ is the same for all $x$ in one class, since conjugation maps pairs to pairs. For $x \in K_i$ we have $|K_i|\,|C_G(x)| = |G|$. So the class $K_i$ takes at most $|G|$ pairs. If $K_i$ consists of involutions, it takes at most $|K_i|(|C_G(x)| - 2) = |G| - 2|K_i|$ pairs. The classes of involutions have $t$ elements together, and all of them are among the $K_i$. We add up:
$$
t^2 \le t + k\,|G| - 2t = k\,|G| - t .
$$
This is part 3.
:::

In $A_5$ the four classes are those of the involutions, of the elements of order 3, and the two classes of elements of order 5. There $t(t + 1) = 240 = 4 \cdot 60$, so the bound is exact.

## The theorem

::: theorem thm:cfsg-brauer-fowler (Brauer and Fowler) {lean="none: not in Mathlib"}
Let $G$ be a finite simple group of even order, let $u \in G$ be an involution, and let $m = |C_G(u)|$. Then $G$ has a proper subgroup of index less than $m^2$, and
$$
|G| \le (m^2 - 1)! .
$$ {#eq:cfsg-brauer-fowler}
:::

This is the **theorem of Brauer and Fowler** in its simplest form.

::: proof
The plan has three steps. The count of pairs shows that some class of $G$ is small. So some centralizer has a small index. Then $G$ acts on the cosets of this centralizer, and a simple group embeds in the symmetric group.

*The group of order 2.* Suppose first that $G$ is abelian. As $G$ is simple of even order, $|G| = 2$. Then $u$ is the only involution and $m = 2$. The trivial subgroup has index $2 < 4$, and $2 \le 3! = 6$. From now on $G$ is not abelian. Its center is a normal subgroup other than $G$, so the center is trivial.

*A small class.* Let $t$ be the number of involutions of $G$, and let $K_1, \dots, K_k$ be the classes of @lem:cfsg-pairs. As $u$ is an involution, $k \ge 1$. Let $d$ be the smallest of the numbers $|K_1|, \dots, |K_k|$. The classes are disjoint and do not contain $1$, so $kd \le |G| - 1 < |G|$. By the lemma
$$
t^2 < t(t + 1) \le k\,|G| < \frac{|G|^2}{d}, \qquad \text{so} \qquad d < \Bigl(\frac{|G|}{t}\Bigr)^{2} .
$$ {#eq:cfsg-small-class}
All conjugates of $u$ are involutions, so $t \ge |G|/m$. This gives $|G|/t \le m$ and $d < m^2$.

*A subgroup of small index.* Take $x$ in a class with $d$ elements. Then $C_G(x)$ has index $d$. As $x \ne 1$ is not in the center, $C_G(x)$ is a proper subgroup. This proves the first claim.

*The embedding.* The group $G$ acts on the $d$ cosets of $C_G(x)$. The kernel is a normal subgroup of $G$ inside $C_G(x)$ (@prop:act-coset-action), so it is not $G$. As $G$ is simple, the kernel is $1$. Hence $G$ is isomorphic to a subgroup of $S_d$. So $|G| \le d! \le (m^2 - 1)!$.
:::

The proof does not assume that all involutions are conjugate. If there are more classes of involutions, then $t$ is larger than $|G|/m$, and this only helps. It uses that $G$ is simple in two places: a noncentral element exists, and the kernel is trivial.

::: example ex:cfsg-bound-a5 (The bound for $A_5$)
The involution $u = (1\ 2)(3\ 4)$ of $A_5$ has 15 conjugates. So $m = 60/15 = 4$, and the centralizer is the group $V_4$ of order 4. The theorem gives $|G| \le 15! = 1307674368000$ for each simple group with such a centralizer. The true answer is 60: only $A_5$ has an involution whose centralizer has order 4, by the classification. The number $15!$ is useless as a bound, but it is a number. The proof gives more than the factorial shows. In $A_5$ the smallest of the four classes has $d = 12$ elements.
:::

::: example ex:cfsg-psl28 (The involutions of $\mathrm{PSL}_2(8)$)
In characteristic 2 we have $\mathrm{PSL}_2(8) = \mathrm{SL}_2(8)$, of order $504$. A matrix $A \ne 1$ with $A^2 = 1$ satisfies $(A - 1)^2 = 0$, so its trace is $1 + 1 = 0$. Conversely, trace 0 and determinant 1 give $A^2 = 1$ by the theorem of Cayley and Hamilton. So the involutions are the matrices
$$
\begin{pmatrix} a & b \\ c & a \end{pmatrix} \ne 1, \qquad a^2 + bc = 1 .
$$ {#eq:cfsg-involution-matrix}
For each of the 64 pairs $(b, c)$ there is exactly one $a$, since each element of $\mathbb{F}_8$ has exactly one square root. The pair $(0, 0)$ gives the identity. So there are $t = 63$ involutions. The matrix with $a = b = 1$ and $c = 0$ commutes exactly with the matrices of the form
$$
\begin{pmatrix} 1 & s \\ 0 & 1 \end{pmatrix}, \qquad s \in \mathbb{F}_8 .
$$ {#eq:cfsg-centralizer-eight}
So $m = 8$, and this involution has $504/8 = 63$ conjugates. All involutions are conjugate. Here is the count of the $63^2 = 3969$ pairs:

| order of $uv$ | 1 | 2 | 3 | 7 | 9 |
| --- | --- | --- | --- | --- | --- |
| number of pairs | 63 | 378 | 504 | 1512 | 1512 |

There are eight classes of elements other than 1, and $63 \cdot 64 = 4032 = 8 \cdot 504$. Again the bound of part 3 of @lem:cfsg-pairs is exact.
:::

`TestPairs` counts the pairs for both groups. The function is a double loop.

```go file=examples/A15/cfsg/pairs.go region=pairs
    for _, u := range us {
        for _, v := range us {
            count[perm.Mul(u, v).Order()]++
        }
    }
```

::: remark rem:cfsg-characters (The same count with characters) {lean="none: a remark"}
In A8 the number of solutions of $y^2 = 1$ in $G$ is written as a sum over the irreducible characters (@thm:fsi-square-roots). This gives $1 + t = \sum_\chi \nu(\chi)\chi(1)$ with $\nu(\chi) \in \{1, 0, -1\}$. By @cor:chor-sum-squares the squares $\chi(1)^2$ have the sum $|G|$, and the number of characters is the number $k(G)$ of all classes. The inequality of Cauchy and Schwarz gives $(1 + t)^2 \le k(G)\,|G|$. This is another way to a small class.
:::

## The plan that follows from it

::: corollary cor:cfsg-finitely-many (Finitely many groups for one centralizer) {lean="none: not in Mathlib"}
Let $H$ be a finite group. Up to isomorphism there are only finitely many finite simple groups $G$ that have an involution $u$ with $C_G(u) \cong H$.
:::

::: proof
Let $m = |H|$. Such a group $G$ has even order, because it contains $u$. By @thm:cfsg-brauer-fowler its order is at most $(m^2 - 1)!$. For each number $n$ there are only finitely many multiplication tables on a set of $n$ elements, so there are only finitely many groups of order $n$ up to isomorphism. Hence there are only finitely many groups $G$.
:::

So "find all simple groups with this centralizer" is a finite problem for each $H$. No one can search through all groups of order at most $15!$. But the corollary suggested a plan in two steps [@solomon2001].

1. Find all groups $H$ that can be the centralizer of an involution in a simple group.
2. For each such $H$, find all simple groups with this centralizer.

The second step can have more than one answer. Let $H = \mathrm{GL}_2(3)$, a group of order 48. The group $\mathrm{PSL}_3(3)$ has $5616/48 = 117$ involutions, all conjugate, with a centralizer isomorphic to $H$. The group $M_{11}$ has $7920/48 = 165$ involutions with the same property. The program tests both groups in `TestSameCentralizer`. In 1954 Brauer announced such a result: a characterization of the groups $\mathrm{PSL}_3(q)$ and of $M_{11}$ by the centralizer of an involution [@solomon2001].

The plan can work only if a nonabelian simple group has an involution at all. In other words, its order must be even. Miller and Burnside expected this around 1900 [@solomon2001]. It is the odd order theorem of Feit and Thompson, which Section 6.8 states without a proof.

::: check chk:cfsg-involutions
1. Which elements $u$ and $v$ of $A_5$ show that the product of two involutions can have order 5? Give a pair.
2. A simple group has an involution whose centralizer has order 8. Which bound on its order does @thm:cfsg-brauer-fowler give?
3. Where does the proof of @thm:cfsg-brauer-fowler use that $u$ is an involution, and not an element of order 3?
:::
