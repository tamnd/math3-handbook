---
title: The Mathieu groups
---

The two shuffles of Section 1.1 gave a 5-transitive group on 12 points, and a computer found its order. Now we build this group and four others by hand. We start with a 2-transitive group and add one point after another. Each new point makes the group one step more transitive.

## One new point

We know such a step already.

::: example ex:cfsg-projective-line (From the line to the projective line)
Let $G$ be the group of the maps $y \mapsto ay + b$ with $a \ne 0$ on the field $\mathbb{F}_q$. It is sharply 2-transitive. Add a point $\infty$ that $G$ fixes. Let $h$ be the map $y \mapsto 1/y$, which exchanges $0$ and $\infty$. It has three properties.

- $h^2 = 1$.
- $h$ normalizes the stabilizer of $0$ in $G$, because it changes the map $y \mapsto ay$ into $y \mapsto a^{-1}y$.
- Let $g \in G$ be the map $y \mapsto 1 - y$. Then $gh$ is the map $y \mapsto 1 - 1/y$, and $(gh)^3 = 1$.

By @prop:prim-pgl2 the group $\langle G, h \rangle$ is the sharply 3-transitive group $\mathrm{PGL}_2(q)$, and the stabilizer of $\infty$ in it is $G$ again.
:::

In general, start with a permutation group $G$ on $X$ and with a symbol $\infty$ that is not in $X$. We regard $G$ as a group of permutations of $X \cup \{\infty\}$ that fix $\infty$.

::: definition def:cfsg-transitive-extension (Transitive extension) {lean="none: not in Mathlib"}
A **transitive extension** of $G$ is a transitive permutation group $G^{+}$ on $X \cup \{\infty\}$ in which the stabilizer of $\infty$ is $G$.
:::

By the orbit-stabilizer theorem $|G^{+}| = (|X| + 1)\,|G|$. Most groups have no transitive extension, and @exr:cfsg-agl-no-extension has an example. If we add a permutation $h$ that moves $\infty$, the group $\langle G, h \rangle$ is transitive. The danger is that it is too large, so that more elements than those of $G$ fix $\infty$. The three properties from the example exclude this.

::: lemma lem:cfsg-extension (One more point) {lean="none: the tie to MulAction.IsMultiplyPretransitive is not made yet"}
Let $G$ be a $k$-transitive permutation group on a finite set $X$, with $k \ge 2$, and let $\infty \notin X$. Let $h$ be a permutation of $X \cup \{\infty\}$ with $h(\infty) = x \in X$. Suppose that:

1. $h^2 \in G$;
2. $hG_xh^{-1} = G_x$;
3. there is a $g \in G$ with $gx \ne x$ and $(gh)^3 \in G$.

Then $G^{+} = \langle G, h \rangle$ is a transitive extension of $G$. As a set, $G^{+} = G \cup GhG$. The group $G^{+}$ is $(k+1)$-transitive on $X \cup \{\infty\}$, and it is sharply $(k+1)$-transitive if $G$ is sharply $k$-transitive.
:::

::: proof
The plan is this. We show that the set $D = G \cup GhG$ is closed under multiplication. Then $D$ is the whole group, and we can read off which elements of $D$ fix $\infty$.

*The set $D$ is closed if $hGh \subseteq D$.* Since $GG = G$, we have $GD = D = DG$. Hence a product of two elements of $D$ lies in $D$, except perhaps when both are in $GhG$. Such a product has the form $b\,hah\,c$ with $a, b, c \in G$. It lies in $D$ if $hah$ does.

*Two kinds of elements of $G$.* Let $a \in G$. Since $k \ge 2$, the group $G_x$ is transitive on $X \setminus \{x\}$ by @lem:prim-one-point-more. Suppose that $ax \ne x$. Then there is a $b \in G_x$ with $b(gx) = ax$. So $c = (bg)^{-1}a$ fixes $x$, and $a = bgc$ with $b, c \in G_x$. Hence each element of $G$ is in $G_x$ or in $G_x\,g\,G_x$.

*First case: $a \in G_x$.* Then $hah = (hah^{-1})h^2$. The first factor is in $G$ by the second property, and $h^2$ is in $G$ by the first one. So $hah \in G$.

*Second case: $a = bgc$ with $b, c \in G_x$.* Write
$$
hah = (hbh^{-1})\,(hgh)\,(h^{-1}ch) .
$$ {#eq:cfsg-hah}
The second property puts the first and the last factor in $G_x$. For the middle factor use $d = (gh)^3 \in G$. From $gh\,gh\,gh = d$ we get
$$
hgh = g^{-1}\,d\,h^{-1}g^{-1}, \qquad h^{-1} = h\,h^{-2} \in hG .
$$ {#eq:cfsg-braid}
So $hgh \in GhG$, and $hah \in GhG \subseteq D$.

*The group.* Now $D$ is a nonempty finite set of permutations that is closed under multiplication. So it is a group. It contains $G$ and $h$, and it lies in $\langle G, h \rangle$. Therefore $G^{+} = D$.

*The stabilizer of $\infty$.* Let $u = ahb$ be an element of $GhG$ with $a, b \in G$. As $b$ fixes $\infty$, we have $u(\infty) = a(h(\infty)) = ax \in X$. So no element of $GhG$ fixes $\infty$, and the stabilizer of $\infty$ in $G^{+}$ is exactly $G$.

*Transitivity.* The group $G$ is transitive on $X$, and $h$ sends $\infty$ to a point of $X$. So $G^{+}$ is transitive. By part 1 of @lem:prim-one-point-more, with one point in $Y$, it is $(k+1)$-transitive. Suppose that $G$ is sharply $k$-transitive, and let $n = |X|$. Then $|G| = n(n-1)\cdots(n-k+1)$, and $|G^{+}| = (n+1)|G|$. So $G^{+}$ is sharply $(k+1)$-transitive by part 2 of the same lemma.
:::

@fig:cfsg-extension shows the two permutations $h$ and $g$ of the points and the two parts of $G^{+}$.

::: figure fig:cfsg-extension {fig=a15-cfsg-extension width=0.95}
The lemma on one more point. (a) The permutation $h$ exchanges the new point $\infty$ with a point $x$, and $g$ moves $x$ inside $X$. (b) The elements of $G^{+}$, sorted by the image of $\infty$. Those that fix $\infty$ are the elements of $G$. All other boxes together are the double coset $GhG$, with one box $ahG$ for each point $ax$ of $X$. All boxes have the same size $|G|$.
:::

In all steps below $h$ exchanges $\infty$ and $x$. Then $gh$ sends $\infty$ to $gx$. We always find $g$ such that $\infty$, $gx$ and $x$ form a cycle of length 3 of $gh$, and $(gh)^3 = 1$.

## From nine points to twelve

Let $z$ be an element of the field $\mathbb{F}_9$ with $z^2 = 1 - z$. Its powers are
$$
z^0, \dots, z^7 = 1,\ z,\ 1 - z,\ -1 - z,\ -1,\ -z,\ z - 1,\ z + 1 .
$$ {#eq:cfsg-powers}
So the nonzero elements are the powers of $z$, and $z^4 = -1$. The squares are the even powers. The map $y \mapsto y^3$ respects sums and products. Let
$$
a(y) = z^2y, \qquad b(y) = z\,y^3 .
$$ {#eq:cfsg-quaternion}
We compute $a^2(y) = -y$, $b^2(y) = z(zy^3)^3 = z^4y^9 = -y$ and $ba(y) = z^7y^3 = a^{-1}b(y)$. So $Q = \langle a, b \rangle$ is a [[quaternion-group|quaternion group]] of order 8. It consists of the four maps $y \mapsto cy$ where $c$ is a nonzero square, and the four maps $y \mapsto cy^3$ where $c$ is not a square. These eight maps send $1$ to the eight different elements $c$. So $Q$ is regular on the nonzero elements.

Let $M_9$ be the group of the maps $y \mapsto q(y) + t$ with $q \in Q$ and $t \in \mathbb{F}_9$. It is the second group with 72 elements in Section 6.1. It is transitive on nine points, and the stabilizer $Q$ of $0$ is regular on the others. So $M_9$ is sharply 2-transitive.

We add three points $\infty_1, \infty_2, \infty_3$. For the second step we need the map
$$
L(y) = z^2y + z\,y^3 .
$$ {#eq:cfsg-map-l}
It fixes $0$ and respects sums. On the powers of $z$ it acts as the permutation $(1\ 2)(3\ 7)(5\ 6)$ of the exponents, and it fixes $1$ and $-1$.

::: example ex:cfsg-small-chain (Ten, eleven and twelve points)
Each $h_i$ exchanges two points and acts on the other points by a formula.

| step | $h_i$ exchanges | $h_i$ on the other points | new group |
| --- | --- | --- | --- |
| 1 | $0$ and $\infty_1$ | $y \mapsto 1/y$ | $M_{10} = \langle M_9, h_1 \rangle$ |
| 2 | $\infty_1$ and $\infty_2$ | $y \mapsto L(y)$ | $M_{11} = \langle M_{10}, h_2 \rangle$ |
| 3 | $\infty_2$ and $\infty_3$ | $y \mapsto y^3$, and $\infty_1$ is fixed | $M_{12} = \langle M_{11}, h_3 \rangle$ |

We test the three properties of @lem:cfsg-extension for each step.

*Step 1: $G = M_9$ and $x = 0$.* As $1/(1/y) = y$, we have $h_1^2 = 1$. The conjugate by $h_1$ of $y \mapsto cy$ is $y \mapsto c^{-1}y$, and that of $y \mapsto cy^3$ is $y \mapsto c^{-1}y^3$. As $c$ and $c^{-1}$ are both squares or both not, $h_1$ normalizes $Q$. Let $j = z^2$, so $j^2 = -1$, and let $g(y) = y + j$. Then $gh_1$ sends $\infty_1$ to $j$, $j$ to $j^{-1} + j = 0$, and $0$ to $\infty_1$. For each other $y$ the images are
$$
y \ \mapsto\ \frac{jy + 1}{y} \ \mapsto\ \frac{y}{jy + 1} + j = \frac{j}{jy + 1} \ \mapsto\ \frac{jy + 1}{j} + j = y .
$$ {#eq:cfsg-step-one}
So $(gh_1)^3 = 1$.

*Step 2: $G = M_{10}$ and $x = \infty_1$, so $G_x = M_9$.* The rule of $L$ on the exponents shows $L^2 = 1$, so $h_2^2 = 1$. Since $L$ respects sums, it changes the translation by $t$ into the translation by $L(t)$. Next,
$$
La(y) = z^4y + z^7y^3 = z(z^2y + zy^3)^3 = bL(y) .
$$ {#eq:cfsg-lab}
Hence $LaL^{-1} = b$ and $LbL^{-1} = a$, and $h_2$ normalizes $M_9$. Take $g = h_1$, which moves $\infty_1$. The product $h_1h_2$ sends $\infty_2$ to $0$, $0$ to $\infty_1$, and $\infty_1$ to $\infty_2$. On the exponents $h_1$ is $k \mapsto -k$ modulo 8. So $h_1h_2$ is $(1\ 6\ 3)(2\ 7\ 5)$ there, and it fixes $0$ and $4$. Therefore $(h_1h_2)^3 = 1$.

*Step 3: $G = M_{11}$ and $x = \infty_2$, so $G_x = M_{10}$.* Since $y^9 = y$, we have $h_3^2 = 1$. The conjugate by $h_3$ of the translation by $t$ is the translation by $t^3$. The conjugates of $a$ and $b$ are $y \mapsto z^6y$ and $y \mapsto z^3y^3$, and both are in $Q$. Finally $h_3$ commutes with $h_1$, because $(1/y)^3 = 1/y^3$. So $h_3$ normalizes $M_{10}$. Take $g = h_2$. The product $h_2h_3$ sends $\infty_3$ to $\infty_1$, $\infty_1$ to $\infty_2$, and $\infty_2$ to $\infty_3$. On the exponents $h_3$ is $k \mapsto 3k$ modulo 8, and $h_2h_3$ is $(1\ 7\ 6)(2\ 5\ 3)$. Therefore $(h_2h_3)^3 = 1$.

The lemma gives a sharply 3-transitive group $M_{10}$ of order 720 on ten points. Then it gives $M_{11}$ and $M_{12}$.
:::

You can check each line of this example with a pencil. `TestExtensions` tests the three properties for all six steps of this section. These lines build the three permutations. Inside `onNine` stands the rule for the exponents, and `exchange` lets two points change places.

```go file=examples/A15/cfsg/mathieu.go region=small
    h1 := exchange(onNine(func(k int) int { return -k }), 0, Inf1)
    h2 := exchange(onNine(func(k int) int { return [8]int{0, 2, 1, 7, 4, 6, 5, 3}[k] }), Inf1, Inf2)
    h3 := exchange(onNine(func(k int) int { return 3 * k }), Inf2, Inf3)
```

## From 21 points to 24

The second chain starts with a larger group. Let $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ with $\alpha^2 = \alpha + 1$. Here $2 = 0$, so signs do not matter. The $(64 - 1)/3 = 21$ lines through the origin of $\mathbb{F}_4^3$ are the points $[u, v, w]$. The group $\mathrm{PSL}_3(4)$ acts on them. It is 2-transitive by @lem:pslq-points, and it has 20160 elements by @thm:pslq-orders. Let $p = [1, 0, 0]$, and define three maps of the 21 points:
$$
f_1 = [u^2 + vw,\ v^2,\ w^2], \qquad f_2 = [u^2,\ v^2,\ \alpha w^2], \qquad f_3 = [u^2,\ v^2,\ w^2] .
$$ {#eq:cfsg-plane-maps}
All three are well defined, since a factor $\lambda$ of $(u, v, w)$ becomes the factor $\lambda^2$. All three fix $p$. As $u^4 = u$ and $\alpha^3 = 1$, each of them has the square $1$. For $f_1$ this is $(u^2 + vw)^2 + v^2w^2 = u^4 = u$.

::: example ex:cfsg-large-chain (22, 23 and 24 points)
Again $\infty_1, \infty_2, \infty_3$ are new points, and each $h_i$ exchanges two points.

| step | $h_i$ exchanges | $h_i$ on the other points | new group |
| --- | --- | --- | --- |
| 1 | $p$ and $\infty_1$ | $f_1$ | $M_{22} = \langle \mathrm{PSL}_3(4), h_1 \rangle$ |
| 2 | $\infty_1$ and $\infty_2$ | $f_2$ | $M_{23} = \langle M_{22}, h_2 \rangle$ |
| 3 | $\infty_2$ and $\infty_3$ | $f_3$, and $\infty_1$ is fixed | $M_{24} = \langle M_{23}, h_3 \rangle$ |

In each step $h_i^2 = 1$, because $f_i^2 = 1$. For a matrix $B$ let $B^{(2)}$ be the matrix of the squares of its entries. Squaring respects sums and products in $\mathbb{F}_4$, so $\det B^{(2)} = (\det B)^2$.

*Step 1: $G = \mathrm{PSL}_3(4)$ and $x = p$.* An element of $G_p$ comes from a matrix
$$
A = \begin{pmatrix} a & r \\ 0 & B \end{pmatrix}, \qquad a \det B = 1 ,
$$ {#eq:cfsg-block}
with $r = (r_1, r_2)$ and a $2 \times 2$ matrix $B = (b_{ij})$. Write a point as $[u, n]$ with $n = (v, w)$. First, $Af_1$ sends it to $[a u^2 + a vw + r_1v^2 + r_2w^2,\ Bn^{(2)}]$, where $n^{(2)} = (v^2, w^2)$. Now apply $f_1$. The last two coordinates are squared and become $B^{(2)}n$. The first coordinate becomes the square of the old first one plus the product of the two entries of $Bn^{(2)}$:
$$
a^2u + a^2v^2w^2 + r_1^2v + r_2^2w + b_{11}b_{21}v + (b_{11}b_{22} + b_{12}b_{21})v^2w^2 + b_{12}b_{22}w .
$$ {#eq:cfsg-first-coordinate}
The bracket is $\det B = a^{-1} = a^2$. So the two terms with $v^2w^2$ cancel, and the result is linear in $u, v, w$. Its matrix has the blocks $a^2$ and $B^{(2)}$, so its determinant is $a^2(\det B)^2 = 1$. Hence $f_1Af_1$ is in $G_p$, and $h_1$ normalizes $G_p$.

Take $g = [v, u, w]$, whose matrix has the determinant $-1 = 1$. It moves $p$. The product $gh_1$ sends $\infty_1$ to $[0, 1, 0]$, this point to $p$, and $p$ to $\infty_1$. The other points with $w = 0$ are $[1, v, 0]$ with $v \ne 0$, and $gf_1$ sends them to $[v^2, 1, 0] = [1, v, 0]$, since $v^3 = 1$. For points $[u, v, 1]$ we look at the pairs $(u, v)$:
$$
(u, v) \ \mapsto\ (v^2,\ u^2 + v) \ \mapsto\ (u + v^2,\ u^2) \ \mapsto\ (u, v) .
$$ {#eq:cfsg-pairs-cycle}
So $(gh_1)^3 = 1$.

*Step 2: $G = M_{22}$ and $x = \infty_1$, so $G_x = \mathrm{PSL}_3(4)$.* Let $D$ be the diagonal matrix with entries $1, 1, \alpha$. Then $f_2Af_2 = DA^{(2)}D^{-1}$ has the determinant $(\det A)^2 = 1$. So $h_2$ normalizes $G_x$. Take $g = h_1$. The product $h_1h_2$ sends $\infty_2$ to $p$, $p$ to $\infty_1$, and $\infty_1$ to $\infty_2$. On the other points it is
$$
f_1f_2 = [u + \alpha v^2w^2,\ v,\ \alpha^2w] .
$$ {#eq:cfsg-f1f2}
The product $v^2w^2$ gets the factor $\alpha^4 = \alpha$ in each application. So three applications add $(\alpha + \alpha^2 + \alpha^3)v^2w^2 = 0$ to $u$, and they multiply $w$ by $\alpha^6 = 1$. Hence $(h_1h_2)^3 = 1$.

*Step 3: $G = M_{23}$ and $x = \infty_2$, so $G_x = M_{22}$.* The conjugate $f_3Af_3 = A^{(2)}$ has the determinant 1, and $f_3f_1 = f_1f_3$. So $h_3$ normalizes $\mathrm{PSL}_3(4)$ and commutes with $h_1$. Hence it normalizes $M_{22}$. Take $g = h_2$. The product $h_2h_3$ sends $\infty_3$ to $\infty_1$, $\infty_1$ to $\infty_2$, and $\infty_2$ to $\infty_3$. On the plane it is $f_2f_3 = [u, v, \alpha w]$, whose cube is $1$. Hence $(h_2h_3)^3 = 1$.
:::

@fig:cfsg-mathieu puts the six steps together.

::: figure fig:cfsg-mathieu {fig=a15-cfsg-mathieu width=0.95}
The two chains. Each box shows a group, its number of points and its order. An arrow adds one point, and the number at the arrow is the new number of points. This is also the factor by which the order grows. The simple groups are shaded. The groups $M_9$ and $M_{10}$ are not simple.
:::

## The five groups are simple

The groups $M_{11}$, $M_{12}$, $M_{22}$, $M_{23}$ and $M_{24}$ are the **Mathieu groups**.

::: theorem thm:cfsg-mathieu (The Mathieu groups) {lean="none: the groups are not in Mathlib"}
The Mathieu groups have the orders, the transitivity and the point stabilizers of this table, and all five are simple.

| group | points | order | transitivity | stabilizer of one point |
| --- | --- | --- | --- | --- |
| $M_{11}$ | 11 | 7920 | sharply 4-transitive | $M_{10}$, of order 720 |
| $M_{12}$ | 12 | 95040 | sharply 5-transitive | $M_{11}$ |
| $M_{22}$ | 22 | 443520 | 3-transitive | $\mathrm{PSL}_3(4)$ |
| $M_{23}$ | 23 | 10200960 | 4-transitive | $M_{22}$ |
| $M_{24}$ | 24 | 244823040 | 5-transitive | $M_{23}$ |

In $M_{11}$ the stabilizer of two points is $M_9$, a semidirect product of $(\mathbb{Z}/3)^2$ with a quaternion group of order 8.
:::

::: proof
The plan has two parts. The table follows from the two chains. For the simplicity, a simple point stabilizer helps in four cases, and for $M_{11}$ we count elements of order 11.

*The table.* @ex:cfsg-small-chain and @ex:cfsg-large-chain verify the hypotheses of @lem:cfsg-extension for all six steps. The first chain starts with a sharply 2-transitive group of order 72. So the orders are $72 \cdot 10 = 720$, then $720 \cdot 11 = 7920$ and $7920 \cdot 12 = 95040$. The second chain starts with a 2-transitive group of order 20160. So the orders are $20160 \cdot 22 = 443520$, then $443520 \cdot 23 = 10200960$ and $10200960 \cdot 24 = 244823040$. The transitivity and the stabilizers are also given by the lemma. In $M_{10}$ the stabilizer of a point is $M_9$, whose translations form a normal subgroup $(\mathbb{Z}/3)^2$ with the complement $Q$.

*The group $M_{11}$.* Let $G = M_{11}$, and let $N \ne 1$ be a normal subgroup. The group $G$ is 2-transitive, so it is primitive (@prop:prim-two-transitive), and $N$ is transitive on the 11 points (@thm:prim-normal-transitive). Hence 11 divides $|N|$. Let $P$ be a Sylow 11-subgroup of $N$. As $7920 = 11 \cdot 720$ and 11 does not divide 720, $P$ has order 11, and it is also a Sylow subgroup of $G$.

A generator of $P$ is a cycle of length 11. So $P$ is transitive, and its centralizer in $\operatorname{Sym}(11)$ is semiregular by @thm:prim-centralizer. A semiregular group on 11 points has at most 11 elements, so $C_G(P) = P$. Therefore $N_G(P)/P$ is isomorphic to a subgroup of $\operatorname{Aut}(P)$, which is cyclic of order 10. So $|N_G(P)| = 11d$ with a divisor $d$ of 10. The number of Sylow 11-subgroups of $G$ is $720/d$, and it is $\equiv 1$ modulo 11 (@thm:syl-third). Since $720 = 65 \cdot 11 + 5$, this means $d \equiv 5$ modulo 11. So $d = 5$ and $|N_G(P)| = 55$.

By the Frattini argument (@prop:syl-frattini) $G = N\,N_G(P)$. So $|G : N| = |N_G(P) : N_G(P) \cap N|$. As $P \subseteq N$, this index divides $55/11 = 5$. Suppose that it is 5. Then $|N| = 1584$ and $N_N(P) = P$. So $N$ has $1584/11 = 144$ Sylow 11-subgroups. Two different ones meet only in 1, so $N$ has $144 \cdot 10 = 1440$ elements of order 11. This leaves 144 other elements. Let $y$ be one of the 11 points. The stabilizer $N_y$ has $1584/11 = 144$ elements, and none of them has order 11, because a cycle of length 11 fixes no point. Hence $N_y$ is the set of the 144 other elements. This holds for each point $y$. So an element of $N_y$ fixes all points, and $N_y = 1$, a contradiction. Hence $|G : N| = 1$, and $M_{11}$ is simple.

*The other four groups.* Let $G$ be one of $M_{12}$, $M_{22}$, $M_{23}$ and $M_{24}$. It is 2-transitive, so it is primitive. Suppose that $G$ has a regular normal subgroup $R$. By part 1 of @thm:prim-regular-normal the number of points $|R|$ is a power of a prime. For 12, 22 and 24 this is false. For 23 use part 3: $M_{23}$ is 4-transitive, so the number of points would be 4. Hence there is no regular normal subgroup. By @prop:prim-simple-stabilizer the group $G$ is simple if its point stabilizer is simple. For $M_{12}$ the stabilizer is $M_{11}$, which is simple by the first part. For $M_{22}$ it is $\mathrm{PSL}_3(4)$, which is simple by @thm:pslq-simple. For $M_{23}$ and $M_{24}$ it is the group before.
:::

::: example ex:cfsg-orbit-lengths (Orders as products)
Fix one point after another, and multiply the lengths of the orbits (@prop:alt-chain-order). For the first chain we get $7920 = 11 \cdot 10 \cdot 9 \cdot 8$ and $95040 = 12 \cdot 7920$, and then only the identity is left. For the second chain the plane remains after the new points are fixed. Two points of the plane are fixed next, with orbits of length 21 and 20. What remains has $20160/420 = 48$ elements. It is transitive on the 16 points outside the line through the two points. After one of these is fixed, a group of order 3 is left. It moves the other three points of the line in a cycle. So we get
$$
443520 = 22 \cdot 21 \cdot 20 \cdot 16 \cdot 3, \quad 10200960 = 23 \cdot 443520, \quad 244823040 = 24 \cdot 23 \cdot 443520 .
$$ {#eq:cfsg-orders-large}
So an element of $M_{24}$ is determined by the images of seven suitable points.
:::

The group $M_{10}$ is not simple. The maps $y \mapsto (ay + b)/(cy + d)$ whose determinant $ad - bc$ is a square form a subgroup $\mathrm{PSL}_2(9)$ of index 2 in it. It contains the translations, $a$, and $h_1$, whose determinant $-1 = z^4$ is a square. The other 360 elements have the orders 4 and 8. So $M_{10}$ is the group $A_6{\cdot}2$ of @ex:cfsg-atlas.

## The shuffles again

::: example ex:cfsg-shuffles (The two shuffles generate $M_{12}$)
Give the cards of Section 1.1 new names. The cards $0, 1, \dots, 11$ get the names
$$
\infty_3,\ 0,\ z^6,\ z^5,\ z,\ \infty_1,\ 1,\ z^3,\ \infty_2,\ z^4,\ z^7,\ z^2
$$ {#eq:cfsg-card-names}
in this order. Then both shuffles $r$ and $s$ are elements of our group $M_{12}$. A program found the names, and `TestShuffles` checks that both permutations lie in the group. The shuffles generate a group of order 95040, as Section 1.1 showed. So they generate $M_{12}$.
:::

Mathieu found these groups when he looked for functions of several letters that take few values under permutations. In 1861 he constructed the group on 12 letters and announced one on 24 letters. The construction of the larger one followed in 1873 [@mathieu1861; @mathieu1873; @hiss2003]. Our way, one point at a time, goes back to Witt [@witt1938a], and Chapter 9 of Rotman's book takes it too [@rotman1995].

The groups also preserve patterns. In a set of 24 people one can form 759 clubs of 8 members such that any five different people are together in exactly one club. The group of all permutations of the people that send clubs to clubs is $M_{24}$ [@hiss2003]. For $M_{12}$ there are 132 blocks of six points, and @exr:cfsg-blocks finds them. Such systems belong to the volume on combinatorics.

::: check chk:cfsg-mathieu
1. Where does the proof of @lem:cfsg-extension use that $G$ is 2-transitive?
2. How many elements of $M_{12}$ fix two given different points?
3. Why does the argument for $M_{23}$ not also prove that $M_{11}$ is simple?
:::
