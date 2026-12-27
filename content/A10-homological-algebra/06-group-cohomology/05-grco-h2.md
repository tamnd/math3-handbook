---
title: The second group and extensions
---

## Factor sets

Let $A$ be a $G$-module. An **extension with abelian kernel** $A$ and quotient $G$ is a group $E$ with an exact sequence
$$ 1 \to A \to E \xrightarrow{\ \pi\ } G \to 1 $$ {#eq:grco-extension}
such that $xax^{-1} = \pi(x)a$ for all $x \in E$ and $a \in A$. So the action of $G$ on $A$ is given, and $E$ must induce it. As in @def:sdp-split we call $E$ an extension of $A$ by $G$. This is the usual order of the words for groups. In @sec:exto-extensions and in Chapter 7 the order is the other one: there the object after the word "by" is the kernel. Two extensions $E$ and $E'$ are *equivalent* when there is an isomorphism $E \to E'$ that is the identity on $A$ and on $G$.

Choose a *section*: an element $u(g) \in E$ with $\pi(u(g)) = g$ for each $g \in G$. Then $u(g)u(h)$ and $u(gh)$ have the same image in $G$. So
$$ u(g)u(h) = f(g, h) \, u(gh) $$ {#eq:grco-factor-set}
with $f(g, h) \in A$. The function $f\colon G \times G \to A$ is the **factor set** of the section. It measures how far $u$ is from a homomorphism.

::: theorem thm:grco-extensions (Extensions and the second cohomology group) {lean="none: Mathlib has the second cohomology group and group extensions separately, but not their bijection for a general module"}
Let $A$ be a $G$-module. Each factor set is a cocycle, and its class in $H^2(G, A)$ depends only on the extension. This gives a bijection from the equivalence classes of extensions of $A$ by $G$ with the given action to $H^2(G, A)$. The class is $0$ exactly when the extension splits.
:::

::: proof
*A factor set is a cocycle.* We compute $u(g)u(h)u(k)$ in two ways:
$$ (u(g)u(h))u(k) = f(g, h) \, f(gh, k) \, u(ghk) , \qquad u(g)(u(h)u(k)) = gf(h, k) \cdot f(g, hk) \, u(ghk) , $$
where $u(g)f(h, k) = gf(h, k) \cdot u(g)$. So $gf(h, k) - f(gh, k) + f(g, hk) - f(g, h) = 0$, which is $df = 0$ in @eq:grco-low. The two ways are the two sides of @fig:grco-cocycle.

*Another section.* It has the form $u'(g) = b(g)u(g)$ with $b\colon G \to A$. Then $u'(g)u'(h) = b(g) \cdot gb(h) \cdot f(g, h) \, u(gh)$. So its factor set is
$$ f'(g, h) = f(g, h) + gb(h) - b(gh) + b(g) , $$
that is, $f' = f + db$. As $b$ is arbitrary, the factor sets of $E$ form a full class in $H^2(G, A)$.

*Equal classes.* An equivalence $E \to E'$ carries a section to a section with the same factor set. Conversely, let $E$ and $E'$ have the same class. By the last step we may choose sections $u$ and $u'$ with the same factor set $f$. Each element of $E$ is $au(g)$ for one pair $(a, g)$, and
$$ au(g) \cdot bu(h) = (a + gb + f(g, h)) \, u(gh) . $$ {#eq:grco-product}
So $au(g) \mapsto au'(g)$ is an equivalence.

*Every class occurs.* Let $f$ be a cocycle, and let $c = f(1, 1)$. The constant cochain $b = -c$ has $(db)(g, h) = -gc$. So $f + db$ has the value $0$ at $(1, 1)$, and we may assume $f(1, 1) = 0$. Then $df(1, 1, k) = 0$ gives $f(1, k) = f(1, 1) = 0$, and $df(g, 1, 1) = 0$ gives $f(g, 1) = gf(1, 1) = 0$. So $f$ is normalized. Let $E_f$ be the set $A \times G$ with the product
$$ (a, g)(b, h) = (a + gb + f(g, h), \, gh) . $$
The first coordinate of $((a, g)(b, h))(c, k)$ is $a + gb + f(g, h) + ghc + f(gh, k)$. For the other order it is $a + gb + ghc + gf(h, k) + f(g, hk)$. They are equal, since $df = 0$. The identity is $(0, 1)$, because $f$ is normalized. The element $(-g^{-1}a - g^{-1}f(g, g^{-1}), \, g^{-1})$ is a right inverse of $(a, g)$. So $E_f$ is a group. The map $a \mapsto (a, 1)$ is a homomorphism, since $f(1, 1) = 0$. For $u(g) = (0, g)$ we have $u(g)(a, 1) = (ga, g) = (ga, 1)u(g)$ and $u(g)u(h) = (f(g, h), 1)u(gh)$. So $E_f$ is an extension with the given action and the factor set $f$.

*The class $0$.* It means that some section has the factor set $0$. This section is a homomorphism, and its image is a complement of $A$. Conversely, a complement gives such a section.
:::

::: figure fig:grco-cocycle {fig=a10-grco-cocycle width=0.95}
The cocycle condition on a tetrahedron with the edges $g$, $h$, $k$. Each triangle has the value of $f$ that compares its two short edges with the long one. Left: first $gh$, then $(gh)k$. Right: first $hk$, then $g(hk)$. Both pairs of triangles have the same boundary, so both sums are equal.
:::

A class counts extensions with their maps, and not groups. The three classes of $H^2(C_3, \mathbb{Z}/3) = \mathbb{Z}/3$ with the trivial action belong to $C_3 \times C_3$ and twice to $C_9$. The two extensions $C_9$ differ in the inclusion of $\mathbb{Z}/3$, by the sign.

## Cyclic quotients

For $G = C_n$ one element of $A$ is enough, as in the opening section.

::: proposition prop:grco-cyclic-extensions (Extensions with a cyclic quotient) {lean="none: the proof is long and is left to a later pass"}
Let $G = C_n = \langle s \rangle$, and let $A$ be a $G$-module. For $a \in A^G$ let
$$ c_a(s^i, s^j) = \begin{cases} a & \text{if } i + j \geq n , \\ 0 & \text{if } i + j < n , \end{cases} \qquad 0 \leq i, j < n . $$ {#eq:grco-carry}
Then $c_a$ is a cocycle, and $a \mapsto c_a$ induces an isomorphism $A^G/NA \cong H^2(G, A)$. The extension of $c_a$ is the one in which some $u$ over $s$ has $u^n = a$.
:::

::: proof
For an integer $i$ let $\bar\imath$ be its remainder modulo $n$. Then $nc_1(s^i, s^j) = \bar\imath + \bar\jmath - \overline{i+j}$ for the trivial module $\mathbb{Z}$. In the sum @eq:grco-low for $df(s^i, s^j, s^k)$ with $f = nc_1$ each of these terms cancels. So $dc_1 = 0$. Since $s$ fixes $a$, also $dc_a = 0$.

Let $E$ be an extension with a chosen $u$ over $s$. Then $u^n \in A$, and it commutes with $u$, so $u^n \in A^G$. The section $u(s^i) = u^i$ for $0 \leq i < n$ has the factor set $c_a$ with $a = u^n$. Another choice is $bu$ with $b \in A$, and $(bu)^n = b \cdot sb \cdots s^{n-1}b \cdot u^n = Nb + a$. So $a$ and $a'$ give equivalent extensions exactly when $a - a' \in NA$. Each class in $H^2(G, A)$ comes from an extension, so it is the class of some $c_a$. Finally, $c_{a + a'} = c_a + c_{a'}$.
:::

For $n = 10$ and the trivial module $A = \mathbb{Z}$, $c_1$ is the carry in the addition of two digits. Its extension is $0 \to \mathbb{Z} \xrightarrow{10} \mathbb{Z} \to \mathbb{Z}/10 \to 0$ with the digits as a section.

::: example ex:grco-s3 (The symmetric group of degree three)
Let $C_2$ act on $A = \mathbb{Z}/3$ by $-1$. Then $A^{C_2} = 0$, so $H^2(C_2, A) = 0$ and also $H^1(C_2, A) = A/2A = 0$. So there is one extension up to equivalence. It is $S_3$, it splits, and the three subgroups of order $2$ are conjugate.
:::

::: example ex:grco-q8 (A factor set for the quaternion group)
The center of $Q_8$ is $\{1, -1\}$, which we write as $\mathbb{F}_2$, and the quotient is $V = C_2 \times C_2$. The section $u(x, y) = i^xj^y$ for $x, y \in \{0, 1\}$ has
$$ i^xj^y \cdot i^{x'}j^{y'} = (-1)^{yx'} \, i^{x + x'} j^{y + y'} . $$
If $x = x' = 1$, then $i^{x + x'} = -1$, and the same holds for $j$. So the factor set is
$$ f\big((x, y), (x', y')\big) = xx' + yy' + yx' \pmod 2 . $$ {#eq:grco-q8}
The square of a lift of $v = (x, y)$ is $f(v, v) = x^2 + xy + y^2$. It is $1$ for each $v \neq 0$. So all six elements outside the center have order $4$.
:::

::: algorithm alg:grco-extension (The group of a factor set)
Input: a normalized cocycle $f$ on a finite group $G$ with values in a finite $G$-module $A$. Output: the multiplication table of $E_f$, and its order profile.

1. Number the pairs $(a, g)$, with $(0, 1)$ first.
2. Fill the table with $(a, g)(b, h) = (a + gb + f(g, h), gh)$.
3. Count the elements of each order.
:::

The table takes a few lines. The pair $(a, g)$ has the number $a + \lvert A \rvert g$, and `k` holds the addition of $A$ and the action.

```go file=examples/A10/grco/grco.go region=product
for x := range e {
    for y := range e {
        a, s, b, t := x%n, x/n, y%n, y/n
        c := k.Add[k.Add[a][k.Act[s][b]]][f(s, t)]
        e[x][y] = c + n*g[s][t]
    }
}
```

The order profile decides the isomorphism class of a group of order at most $15$ (@prop:cls-profiles-differ). So for these orders the algorithm names the group. For order $16$ it does not, even with the size of the center: $C_4 \rtimes C_4$ and $Q_8 \times C_2$ agree in both.

## When all extensions split

::: lemma lem:grco-average (Mean value over the group) {lean="none: the proof is long and is left to a later pass"}
Let $G$ be finite, $n \geq 1$, and let $f$ be a cocycle of degree $n$. Put $b(g_1, \dots, g_{n-1}) = \sum_{k \in G} f(g_1, \dots, g_{n-1}, k)$. Then $db = (-1)^n \lvert G \rvert f$.
:::

::: proof
Take the sum of $(df)(g_1, \dots, g_n, k) = 0$ over $k \in G$. The first $n$ terms of @eq:grco-cochain give the first $n$ terms of $(db)(g_1, \dots, g_n)$. The next term is $(-1)^n \sum_k f(g_1, \dots, g_{n-1}, g_nk) = (-1)^n b(g_1, \dots, g_{n-1})$, which is the last term of $db$. The final term gives $(-1)^{n+1} \lvert G \rvert f(g_1, \dots, g_n)$. So $db + (-1)^{n+1} \lvert G \rvert f = 0$.
:::

::: corollary cor:grco-annihilate (The order kills) {lean="none: the proof needs the restriction and corestriction maps in all degrees, which Mathlib does not have"}
Let $G$ be finite and $n \geq 1$. Then $\lvert G \rvert \cdot H^n(G, A) = 0$. If multiplication by $\lvert G \rvert$ is bijective on $A$, then $H^n(G, A) = 0$.
:::

::: proof
The first claim is the lemma. Under the second hypothesis, multiplication by $\lvert G \rvert$ is an isomorphism of the module $A$. So it is an isomorphism on $H^n(G, A)$, and it is $0$ there.
:::

::: theorem thm:grco-schur-zassenhaus (Schur-Zassenhaus theorem with abelian kernel)
Let $E$ be a finite group with an abelian normal subgroup $A$ whose order and index are coprime. Then $A$ has a complement in $E$, and all complements of $A$ are conjugate.
:::

::: proof
Let $G = E/A$. It acts on $A$ by conjugation, and $\lvert G \rvert$ is coprime to $\lvert A \rvert$. So multiplication by $\lvert G \rvert$ is bijective on $A$, and $H^2(G, A) = 0$ and $H^1(G, A) = 0$. By @thm:grco-extensions the extension splits, so $E \cong A \rtimes G$. By @thm:grco-complements all complements are conjugate.
:::

::: lean thm:grco-schur-zassenhaus
:::

A3 states without proof that there is a complement for every kernel, abelian or not (@thm:sdp-schur-zassenhaus). For an abelian kernel we now have a proof, and we also know that the complements are conjugate. Both parts come from one mean value. @exr:grco-coprime goes from the abelian case to all kernels for the complement, and to solvable kernels for the conjugacy.

::: check chk:grco-h2
1. Find $H^2(C_2, \mathbb{Z}/2)$ and its extensions.
2. Which class in $H^2(C_n, \mathbb{Z})$ has the infinite cyclic group as its extension?
3. Let $A = \mathbb{Z}/2$ and $G = C_3$. Why is there only one group $E$?
:::
