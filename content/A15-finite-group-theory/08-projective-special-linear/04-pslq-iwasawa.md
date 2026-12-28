---
title: "Iwasawa's lemma and simplicity"
---

A normal subgroup of a primitive group is transitive, or it fixes all points. That is a strong restriction, but $S_4$ is primitive and not simple. Iwasawa found in 1941 which extra information gives simplicity: an abelian normal subgroup in the stabilizer of a point, with enough conjugates [@iwasawa1941]. We call the general statement behind his proof **Iwasawa's lemma**.

::: lemma lem:pslq-iwasawa (Iwasawa's lemma) {lean="none: Mathlib has MulAction.IwasawaStructure, and the tie is not made yet"}
Let $G$ be a group that acts primitively on a set $X$, with the kernel $K = \{g \in G : gy = y \text{ for all } y \in X\}$. Let $x \in X$, and let $A$ be a normal subgroup of the stabilizer $G_x$. Suppose that

1. $A$ is abelian,
2. the conjugates $gAg^{-1}$ with $g \in G$ generate $G$, and
3. $G$ is perfect.

Then each normal subgroup $N$ of $G$ satisfies $N \le K$ or $N = G$. If $G \ne K$, then $G/K$ is a nonabelian simple group.
:::

::: proof
Let $N$ be a normal subgroup with $N \not\le K$. The image of $N$ in $G/K$ is a normal subgroup other than 1 of a primitive permutation group. By @thm:prim-normal-transitive it is transitive on $X$. So $G = NG_x$ by @lem:prim-transitive.

We show that $NA$ contains all conjugates of $A$. Write $g = nh$ with $n \in N$ and $h \in G_x$. As $A$ is normal in $G_x$, we have $gAg^{-1} = nAn^{-1}$. Each element $nan^{-1} = (nan^{-1}a^{-1})a$ lies in $NA$, because $N$ is normal. By condition 2 this gives $G = NA$. Then $G/N = NA/N$ is a quotient of $A$, and it is abelian by condition 1. So $G' \le N$, and by condition 3 $N = G$.

A normal subgroup of $G/K$ other than 1 is the image of a normal subgroup $N \ge K$ of $G$ with $N \ne K$, so $N = G$. Hence $G/K$ is simple if it is not 1. A quotient of a perfect group is perfect, and a perfect group other than 1 is not abelian.
:::

The lemma is a machine: three conditions that we can compute, and a statement about all normal subgroups comes out. It is made for groups like $\mathrm{SL}_n(q)$. The point is a point of the projective space, and $A$ consists of the transvections with this center.

::: theorem thm:pslq-simple (Simplicity) {lean="none: Mathlib has rank two over fields with at least four elements"}
Let $n \ge 3$, or let $n = 2$ and $q \ge 4$.

1. A normal subgroup of $\mathrm{SL}_n(q)$ consists of scalar matrices, or it is $\mathrm{SL}_n(q)$.
2. The group $\mathrm{PSL}_n(q)$ is a nonabelian simple group.
:::

::: proof
We apply @lem:pslq-iwasawa to $G = \mathrm{SL}_n(q)$ and the set $X$ of points. The action is 2-transitive by @lem:pslq-points, and $|X| \ge 3$, so it is primitive by @prop:prim-two-transitive. By the same lemma its kernel $K$ is the group of the scalar matrices with determinant 1, and $G/K = \mathrm{PSL}_n(q)$.

Let $x = \langle a \rangle$, and let
$$
A_x = \{t_{a,f} : f \text{ a linear form with } f(a) = 0\} .
$$ {#eq:pslq-root-group}
This is the group of the transvections with the center $x$, together with 1. It does not depend on the choice of $a$ on the line $x$, because $t_{ca,f} = t_{a,cf}$.

1. The group $A_x$ is abelian by @eq:pslq-rules.
2. By the second rule in @eq:pslq-rules $gA_xg^{-1} = A_{gx}$ for $g \in G$. So $A_x$ is normal in $G_x$. As $G$ is transitive on $X$, the conjugates of $A_x$ are the groups $A_y$ for all points $y$. They contain all transvections, and by @thm:pslq-generate they generate $G$.
3. The group $G$ is perfect by @thm:pslq-perfect. Here we need the assumption on $n$ and $q$.
:::

@fig:pslq-iwasawa shows the subgroups $A_x$ in the smallest case.

::: figure fig:pslq-iwasawa {fig=a15-pslq-iwasawa width=0.95}
The conditions of the lemma for $\mathrm{PSL}_2(4)$ on the five points $0, 1, \omega, \omega^2, \infty$. Each row is one of the groups $A_x$: it fixes the point $x$, and its three elements other than 1 exchange the other four points in pairs. The five groups are conjugate, and together they generate the group of order 60.
:::

::: example ex:pslq-class-sums (A second proof for 168 elements)
For one small group the conjugacy classes give a proof too. We take $\mathrm{GL}_3(2)$ and use the facts from @ex:pslq-gl3.

- The 21 elements of order 2 are the transvections. They form one class by @thm:pslq-perfect.
- An element of order 4 is determined by a basis $v, Nv, N^2v$, and any basis occurs. An element of the group sends any basis to any other one. So the 42 elements form one class.
- An element $g$ of order 3 has a basis $l, e, ge$ with $gl = l$ and $g(ge) = e + ge$. So its matrix in this basis is always the same, and the 56 elements form one class.
- An element of order 7 commutes only with its powers. So its class has $168/7 = 24$ elements, and there are two such classes.

A normal subgroup is a union of classes, and one of them is $\{1\}$. So its order is 1 plus a sum of some of the numbers $21, 24, 24, 42, 56$. A divisor of 168 other than 168 is at most 84. Up to 84 we can get only the orders $1, 22, 25, 43, 46, 49, 57, 64, 67, 70, 78, 81$, and only 1 divides 168. So the group is simple. Iwasawa's lemma gives this for infinitely many groups at once, and we do not need to know the classes.
:::

Look again at the two exceptions. The group $\mathrm{SL}_2(2) \cong S_3$ is primitive on three points, $A_x$ has order 2, and the three transpositions generate the group. For $\mathrm{SL}_2(3)$ the conditions 1 and 2 hold in the same way. Only condition 3 fails, and both groups have a normal subgroup that is not scalar.

So we have infinitely many simple groups that are not alternating or cyclic of prime order. For let $p \ge 7$ be prime. If $\mathrm{PSL}_2(p) \cong A_n$, then $p$ divides $n!$, so $n \ge p$. But $p!/2$ is larger than $p(p^2 - 1)/2$. By @ex:pslq-small-orders the five numbers in bold in @eq:tnsf-survivors are orders of simple groups: $60$, $168$, $360$, $504$ and $660$ are the orders of $\mathrm{PSL}_2(q)$ for $q = 5, 7, 9, 8, 11$. The number $5616$, which is too large for that list, belongs to $\mathrm{PSL}_3(3)$, the first of these groups with $n = 3$ and $q > 2$.

::: check chk:pslq-iwasawa
1. The group $S_4$ acts primitively on four points. Which abelian normal subgroups $A \ne 1$ has the stabilizer of a point? Which conditions of the lemma fail?
2. How many elements has the group $A_x$ for $\mathrm{SL}_3(3)$?
3. Find all normal subgroups of $\mathrm{SL}_2(5)$ and of $\mathrm{SL}_3(4)$.
:::
