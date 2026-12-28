---
title: Small groups that are isomorphic
---

The groups $\mathrm{PSL}_n(q)$ and the alternating groups are two infinite lists of simple groups. At the beginning of the lists some groups coincide. In such a case one group acts in two natural ways, and an unexpected action is often useful.

::: theorem thm:pslq-isomorphisms (Four alternating and symmetric groups) {lean="none: not in Mathlib"}
$$
\mathrm{PSL}_2(2) \cong S_3, \qquad \mathrm{PSL}_2(3) \cong A_4, \qquad \mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5) \cong A_5, \qquad \mathrm{PSL}_2(9) \cong A_6 .
$$ {#eq:pslq-isomorphisms}
:::

::: proof
*q = 2 and q = 3.* The group $\mathrm{PSL}_2(2)$ has order 6 and acts faithfully on 3 points, so it is $S_3$. The group $\mathrm{PSL}_2(3)$ has order 12 and acts faithfully on 4 points, so it is a subgroup of index 2 of $S_4$. The quotient has order 2, so each element of order 3 lies in the subgroup. It is $A_4$, because the 3-cycles generate $A_4$.

*q = 4 and q = 5.* Both groups have order 60, and they are simple by @thm:pslq-simple. By @thm:tnsf-below-168 they are isomorphic to $A_5$. For $q = 4$ we can see the five letters: they are the points of the projective line (@prop:prim-pgl2).

*q = 9.* We look for ten things on which $A_6$ acts. Take the six letters $a_0, a_1, a_2, b_0, b_1, b_2$. A *bisection* is a partition of the letters into two sets of three. There are $\binom{6}{3}/2 = 10$ bisections. We name them with the points of the projective line over $\mathbb{F}_9 = \{r + si\}$, as in @ex:pslq-nine. Let $\infty$ be the bisection $\{a_0, a_1, a_2\}, \{b_0, b_1, b_2\}$, and let $r + si$ be the one that comes from $\infty$ if we exchange $a_r$ and $b_s$. Now consider three even permutations.

1. The 3-cycle $(a_0\, a_1\, a_2)$ fixes $\infty$ and sends $r + si$ to $(r + 1) + si$. So it acts as $x \mapsto x + 1$.
2. In the same way $(b_0\, b_1\, b_2)$ acts as $x \mapsto x + i$.
3. The permutation $(a_0\, b_0)(a_1\, a_2)$ exchanges $\infty$ and $0$, $1$ and $2$, $1 + i$ and $1 + 2i$, $2 + i$ and $2 + 2i$. It fixes $i$ and $2i$. This is the map $x \mapsto -1/x$.

For example, $1 + i$ is the bisection $\{b_1, a_0, a_2\}, \{a_1, b_0, b_2\}$. The third permutation sends it to $\{b_1, b_0, a_1\}, \{a_2, a_0, b_2\}$. This is $1 + 2i$, and indeed $-1/(1 + i) = (1 - i)\cdot(-1/2) = 1 - i = 1 + 2i$.

The first two maps give all translations $x \mapsto x + b$, the images of the matrices $u_{12}(b)$. If we conjugate them with $x \mapsto -1/x$, we get the images of the matrices $u_{21}(c)$. By @thm:pslq-generate the three maps generate $\mathrm{PSL}_2(9)$. So the homomorphism from $A_6$ to the permutations of the ten bisections has an image that contains $\mathrm{PSL}_2(9)$. Both groups have 360 elements. Hence the homomorphism is an isomorphism from $A_6$ onto $\mathrm{PSL}_2(9)$.
:::

## The simple group of order 168

In Section 8.1 we asked whether $\mathrm{GL}_3(2)$ and $\mathrm{PSL}_2(7)$ are isomorphic. For $q = 2$ all determinants and all nonzero scalars are 1, so $\mathrm{GL}_3(2) = \mathrm{PSL}_3(2)$. Both groups are simple by @thm:pslq-simple. So the next theorem answers the question.

::: theorem thm:pslq-168 (The simple group of order 168) {lean="none: not in Mathlib"}
Each simple group of order 168 is isomorphic to $\mathrm{PSL}_2(7)$. In particular $\mathrm{GL}_3(2) \cong \mathrm{PSL}_2(7)$.
:::

::: proof
*Plan of the proof.* Let $G$ be a simple group of order $168 = 2^3 \cdot 3 \cdot 7$. It acts on its eight Sylow 7-subgroups. We give these eight things the names $\infty, 0, 1, \dots, 6$ such that an element of order 7 is $x \mapsto x + 1$. Then we find an element of $G$ that acts as $x \mapsto -1/x$. The two maps generate $\mathrm{PSL}_2(7)$.

*Step 1: eight points.* The number of Sylow 7-subgroups is $1$ modulo 7 and divides 24 (@thm:syl-third). It is not 1, because $G$ is simple. So it is 8. The group $G$ permutes them by conjugation, transitively by @thm:syl-second. The kernel of this action is a normal subgroup other than $G$, so it is 1. Hence we may see $G$ as a subgroup of $S_8$. The group $G \cap A_8$ is normal in $G$, and its index is at most 2. So $G \le A_8$.

*Step 2: the stabilizer of a point.* Let $P = \langle u \rangle$ be a Sylow 7-subgroup, and call it $\infty$ as a point. Its stabilizer is $N_G(P)$, of order $168/8 = 21$. As $u \ne 1$ has order 7, it moves the other seven points in one cycle. Choose one of them as $0$, and call $u^x(0)$ the point $x$, for $x \in \mathbb{F}_7$. Then $u(x) = x + 1$. For $k \in N_G(P)$ we have $kuk^{-1} = u^a$ with some $a \ne 0$. So $k(x + 1) = k(x) + a$, and $k(x) = ax + b$ with $b = k(0)$. The elements with $a = 1$ are the 7 elements of $P$. So the numbers $a$ that occur form a subgroup of order $21/7 = 3$ in $\mathbb{F}_7^\times$. This is $Q = \{1, 2, 4\}$, and
$$
G_\infty = \{x \mapsto ax + b : a \in Q,\ b \in \mathbb{F}_7\} .
$$

*Step 3: an involution.* The group $G_\infty$ is transitive on the points other than $\infty$. So $G$ is 2-transitive, and some $g \in G$ exchanges $0$ and $\infty$. The stabilizer $G_{0,\infty}$ is $H = \langle h \rangle$ with $h(x) = 2x$, and $g^2 \in H$. So $t = g^3$ exchanges $0$ and $\infty$, and $t^2 = (g^2)^3 = 1$. As $t$ preserves $\{0, \infty\}$, it normalizes $H$.

We claim $tht^{-1} = h^{-1}$. The group $H$ is a Sylow 3-subgroup of $G$. It fixes $0$ and $\infty$ and no other point, so $N_G(H)$ preserves $\{0, \infty\}$, and $N_G(H) = H \cup tH$ has order 6. If the claim is false, then $t$ commutes with $h$, and $H$ lies in the center of $N_G(H)$. Then by Burnside's theorem (@thm:tnsf-burnside) $G$ has a normal subgroup of index 3. This is not possible in a simple group of order 168.

*Step 4: the involution is* $x \mapsto -1/x$. From $th = h^{-1}t$ we get $t(2x) = t(x)/2$, and so
$$
t(a) = t(1)/a, \qquad t(-a) = t(-1)/a \qquad (a \in Q) .
$$ {#eq:pslq-involution}
For each $j$ the element $h^jt$ also exchanges $0$ and $\infty$, and $(h^jt)^2 = h^jh^{-j}t^2 = 1$. It sends $1$ to $2^jt(1)$. So we may replace $t$ by some $h^jt$ and assume $t(1) = 1$ or $t(1) = -1$, because each element of $\mathbb{F}_7^\times$ is in $Q$ or in $-Q$.

Suppose that $t(1) = 1$. By @eq:pslq-involution $t$ fixes 1 and exchanges 2 and 4. It maps $-Q$ to itself, so $t(-1) = -c$ with $c \in Q$, and $t(-a) = -c/a$. This fixes $-a$ exactly if $a^2 = c$, which has one solution $a \in Q$. So $t$ also exchanges two elements of $-Q$. Together with $0$ and $\infty$ these are three transpositions, so $t$ is odd. This contradicts $G \le A_8$.

So $t(1) = -1$, and $t(a) = -1/a$ for $a \in Q$. Since $t^2 = 1$, we also have $t(-1/a) = a$. The elements $-1/a$ with $a \in Q$ are all elements of $-Q$. So $t(x) = -1/x$ for all $x$.

*Step 5: the end.* As in the proof for $q = 9$ above, $x \mapsto x + 1$ and $x \mapsto -1/x$ generate $\mathrm{PSL}_2(7)$. So $\mathrm{PSL}_2(7) \le G$, and both groups have 168 elements.
:::

::: example ex:pslq-matrices (The isomorphism with matrices)
Take the field $\mathbb{F}_8 = \mathbb{F}_2[\theta]$ with $\theta^3 = \theta + 1$ as the space $\mathbb{F}_2^3$, with the basis $1, \theta, \theta^2$. Let $A$ be the multiplication by $\theta$, let $B$ be the map $v \mapsto v^2$, and let $C$ exchange $\theta$ and $\theta^2$ and fix 1:
$$
A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} .
$$
Then $B(\theta v) = \theta^2v^2$, so $BAB^{-1} = A^2$. This is the relation between $x \mapsto 2x$ and $x \mapsto x + 1$. There is an isomorphism $\mathrm{PSL}_2(7) \to \mathrm{GL}_3(2)$ with
$$
(x \mapsto x + 1) \mapsto A, \qquad (x \mapsto 2x) \mapsto B, \qquad (x \mapsto -1/x) \mapsto C .
$$
A program of this chapter found $C$. It tried all involutions of $\mathrm{GL}_3(2)$ in the place of $C$, and only this one gives a homomorphism. For this $C$ the three pairs of a map and its matrix generate a group of only 168 elements, and so they define an isomorphism.
:::

## Two groups of order 20160

For the order 168 there is one simple group. Is a simple group always determined by its order? The first counterexample has the order $20160 = 8!/2$.

::: proposition prop:pslq-20160 (Two simple groups of the same order) {lean="none: not in Mathlib"}
The simple groups $A_8$, $\mathrm{PSL}_4(2)$ and $\mathrm{PSL}_3(4)$ have $20160$ elements. All involutions of $\mathrm{PSL}_3(4)$ are conjugate, but $A_8$ and $\mathrm{PSL}_4(2)$ have more than one class of involutions. So $\mathrm{PSL}_3(4)$ is isomorphic to neither of them.
:::

::: proof
The groups are simple by @thm:alt-an-simple and @thm:pslq-simple, and the orders come from @thm:pslq-orders.

An involution of $\mathrm{PSL}_3(4)$ comes from a matrix $g \in \mathrm{SL}_3(4)$ that is not scalar, with $g^2 = \lambda 1$. Then $\lambda^3 = \det(g^2) = 1$, so $\lambda 1 \in \mathrm{SL}_3(4)$. The matrix $\lambda g$ gives the same involution, and $(\lambda g)^2 = \lambda^31 = 1$. So we may assume $g^2 = 1$. In characteristic 2 this means $(g - 1)^2 = 0$. So the image of $g - 1$ lies in the kernel, and as $n = 3$, the image has dimension 1. Hence $g$ is a transvection. All transvections are conjugate by @thm:pslq-perfect.

In $A_8$ the involutions $(1\,2)(3\,4)$ and $(1\,2)(3\,4)(5\,6)(7\,8)$ have different cycle types. In $\mathrm{PSL}_4(2) = \mathrm{SL}_4(2)$ the matrices $g = 1 + E_{12}$ and $g = 1 + E_{13} + E_{24}$ are involutions, and $g - 1$ has the ranks 1 and 2. Conjugate matrices $g$ give the same rank.
:::

The groups $A_8$ and $\mathrm{PSL}_4(2)$ are isomorphic. Chapter 9 proves this, and Dickson gives an isomorphism [@dickson1901, § 268]. There are no more coincidences. Take two different groups $\mathrm{PSL}_n(q)$ that are simple, or one of them and an alternating group. Schreier and van der Waerden proved that they are isomorphic only in the cases that we have met here [@schreierwaerden1928]. @fig:pslq-isomorphisms shows the small cases.

::: figure fig:pslq-isomorphisms {fig=a15-pslq-isomorphisms width=0.95}
The groups $\mathrm{PSL}_2(q)$ for $q \le 13$, $\mathrm{PSL}_3(q)$ for $q \le 4$ and $\mathrm{PSL}_4(2)$ with their orders, and some alternating and symmetric groups. A line joins isomorphic groups. A dashed line with a cross joins two groups with the same order that are not isomorphic. The names of groups that are not simple are grey.
:::

::: check chk:pslq-isomorphisms
1. The group $\mathrm{PSL}_2(9)$ acts on six letters. Which order has the stabilizer of a letter, and to which group is it isomorphic?
2. Where does the proof of @thm:pslq-168 use that $G$ is simple? Find four places.
3. Why is $1 + E_{13} + E_{24}$ in $\mathrm{SL}_4(2)$ no transvection?
:::
