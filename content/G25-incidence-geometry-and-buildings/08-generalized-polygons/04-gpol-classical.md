---
title: Quadrangles from polar spaces
---

Chapter 7 gave six families of finite polar spaces. In rank $2$ each of them is a weak generalized quadrangle, by @cor:gpol-rank-two. In this section we find their orders. Then we prove that two of the families are dual to each other over every field, and that the quadrangle of order $(2, 2)$ is unique. The section ends with a quadrangle of order $(2, 4)$.

## Six families

We use the cases (a), (b) and (c) of @sec:shlt-forms and the numbers $e$ of @sec:shlt-counts. We name the polar spaces of rank $2$ by the projective space $\mathbf{P}(V)$ that contains them.

- $Q^{+}(3, q)$ is the hyperbolic quadric on $\mathbb{F}_q^4$, with $e = 0$.
- $W(3, q)$ is the polar space of an alternating form on $\mathbb{F}_q^4$, with $e = 1$.
- $Q(4, q)$ is the parabolic quadric on $\mathbb{F}_q^5$, with $e = 1$.
- $Q^{-}(5, q)$ is the elliptic quadric on $\mathbb{F}_q^6$, with $e = 2$.
- $H(3, q^2)$ is the polar space of a Hermitian form on $\mathbb{F}_{q^2}^4$, with $e = \frac{1}{2}$.
- $H(4, q^2)$ is the polar space of a Hermitian form on $\mathbb{F}_{q^2}^5$, with $e = \frac{3}{2}$.

Take care with the Hermitian families. In @sec:shlt-counts the field of a Hermitian form is $\mathbb{F}_q$ with $q = s^2$. In this chapter we write this field as $\mathbb{F}_{q^2}$, so that $q$ is the size of the subfield of the elements that $\sigma$ fixes. The same names are used for every field $F$ in place of $\mathbb{F}_q$. For example $W(3, F)$ is the polar space of an alternating form on $F^4$. By @thm:form-symplectic-basis all nondegenerate alternating forms on $F^4$ have the same matrix in a suitable basis, so $W(3, F)$ does not depend on the choice of the form.

::: proposition prop:gpol-classical (The classical quadrangles) {lean="none: this library has not stated it yet"}
Each of the six polar spaces above is a weak generalized quadrangle with an order $(s, t)$:

1. $Q^{+}(3, q)$ has the order $(q, 1)$;
2. $W(3, q)$ has the order $(q, q)$;
3. $Q(4, q)$ has the order $(q, q)$;
4. $Q^{-}(5, q)$ has the order $(q, q^2)$;
5. $H(3, q^2)$ has the order $(q^2, q)$;
6. $H(4, q^2)$ has the order $(q^2, q^3)$.

All of them except $Q^{+}(3, q)$ are generalized quadrangles.
:::

::: proof
Let $F$ be the field of the form, with $k$ elements. So $k = q$ in the first four cases and $k = q^2$ in the last two. The rank is $2$, so by @cor:gpol-rank-two the polar space is a weak generalized quadrangle.

Each line is the set of the points of a subspace of dimension $2$. Such a subspace has $(k^2 - 1)/(k - 1) = k + 1$ points. So each line has $k + 1$ points, and $s = k$.

Now let $p = \langle x \rangle$ be a point. Take $y$, $P = \langle x, y \rangle$ and $W = P^\perp$ as in @lem:shlt-split, so that $x^\perp = \langle x \rangle \oplus W$. We show that $\langle w \rangle \mapsto \langle x, w \rangle$ is a bijection from the singular points of $W$ onto the lines through $p$.

- Let $\langle w \rangle$ be a singular point of $W$. Then $x$ and $w$ are singular, $B(x, w) = 0$, and $w \notin \langle x \rangle$ since $x \notin W$. So $\langle x, w \rangle$ is a totally singular subspace of dimension $2$, by the fact before @thm:shlt-forms. It is a line through $p$.
- Let $U$ be a totally singular subspace of dimension $2$ with $x \in U$. Each $u \in U$ has $B(x, u) = 0$, so $U \subseteq x^\perp$. Take $u \in U \setminus \langle x \rangle$, and write $u = \alpha x + w$ with $w \in W$. Then $w = u - \alpha x$ lies in $U$, so it is singular, and $w \ne 0$. So $U = \langle x, w \rangle$, and $U \cap W = \langle w \rangle$, since $U \cap W$ has dimension at most $1$: it does not contain $x$.

So the point $\langle w \rangle$ is determined by the line $U$, and the map is a bijection. By parts 2 and 3 of @lem:shlt-split, the form on $W$ is of the same kind as on $V$, with the rank $1$. The space $W$ has the same $d$ and the same $c$ as $V$, as in the proof of @thm:shlt-counts, so it has the same number $e$. By @thm:shlt-counts with $n = 1$, the space $W$ has
$$ \frac{(k - 1)(k^{e} + 1)}{k - 1} = k^{e} + 1 $$
singular points. So each point lies on $k^{e} + 1$ lines, and $t = k^{e}$.

In the first four cases $k = q$ and $e = 0, 1, 1, 2$, so $t = 1, q, q, q^2$. In the Hermitian cases $k = q^2$, and $k^{1/2}$ is the number $q$ with $q^2 = k$, as in @sec:shlt-counts. So $e = \frac{1}{2}$ gives $t = q$, and $e = \frac{3}{2}$ gives $t = q^3$. Always $s = k \ge 2$, and $t \ge 2$ except for $e = 0$. So the last five are thick.
:::

The first family is the grid of @ex:shlt-grid, with $q + 1$ rows and $q + 1$ columns. So it is not thick, as we saw in @sec:gpol-definition. Its dual has the order $(1, q)$, and it is not in the list. @prop:gpol-counts gives $(1 + s)(1 + st)$ points and $(1 + t)(1 + st)$ lines. This agrees with @thm:shlt-counts for $n = 2$: there the number of points is $(k^2 - 1)(k^{1 + e} + 1)/(k - 1) = (k + 1)(k \cdot k^{e} + 1)$. Here are the numbers for $q = 2$ and $q = 3$.

| quadrangle | $(s, t)$ | points | lines | $q = 2$ | $q = 3$ |
| --- | --- | --- | --- | --- | --- |
| $Q^{+}(3, q)$ | $(q, 1)$ | $(q + 1)^2$ | $2(q + 1)$ | $9, 6$ | $16, 8$ |
| $W(3, q)$ | $(q, q)$ | $(q + 1)(q^2 + 1)$ | $(q + 1)(q^2 + 1)$ | $15, 15$ | $40, 40$ |
| $Q(4, q)$ | $(q, q)$ | $(q + 1)(q^2 + 1)$ | $(q + 1)(q^2 + 1)$ | $15, 15$ | $40, 40$ |
| $Q^{-}(5, q)$ | $(q, q^2)$ | $(q + 1)(q^3 + 1)$ | $(q^2 + 1)(q^3 + 1)$ | $27, 45$ | $112, 280$ |
| $H(3, q^2)$ | $(q^2, q)$ | $(q^2 + 1)(q^3 + 1)$ | $(q + 1)(q^3 + 1)$ | $45, 27$ | $280, 112$ |
| $H(4, q^2)$ | $(q^2, q^3)$ | $(q^2 + 1)(q^5 + 1)$ | $(q^3 + 1)(q^5 + 1)$ | $165, 297$ | $2440, 6832$ |

The last two columns give the points first and then the lines. The program of this chapter builds all these quadrangles, except $H(4, 9)$, with the function `Polar` below. It tests the definition with the function `Weak` of @sec:gpol-order, and it finds these orders and numbers.

```go file=examples/G25/polygon/polygon.go region=polar
```

The table has pairs with dual orders. The quadrangles $Q^{-}(5, q)$ and $H(3, q^2)$ have the orders $(q, q^2)$ and $(q^2, q)$. In fact they are dual to each other. @sec:shlt-counts noted this for $q = 2$, and Cameron gives an outline of the proof for every suitable pair of fields [@cameronpps, Theorem 8.4]. We do not prove it. The two families of order $(q, q)$ are dual to each other too, and this we now prove.

## The symplectic quadrangle and its dual

Let $F$ be a field, and let $E = F^4$. On $E$ we use the alternating form
$$ B(x, y) = x_1 y_2 - x_2 y_1 + x_3 y_4 - x_4 y_3. $$
It is nondegenerate: $B(x, e_2) = x_1$, $B(x, e_1) = -x_2$, $B(x, e_4) = x_3$ and $B(x, e_3) = -x_4$. So its polar space is $W(3, F)$. Each vector is singular, so the points of $W(3, F)$ are all the points of $\mathbf{P}^3(F)$. The lines of $W(3, F)$ are the lines $\langle u, v \rangle$ of $\mathbf{P}^3(F)$ with $B(u, v) = 0$. We call them the totally isotropic lines.

On $F^5$, with the coordinates $x_0, \dots, x_4$, we use the quadratic form
$$ Q(x) = x_0^2 + x_1 x_2 + x_3 x_4. $$
Its bilinear form is $B_Q(x, y) = 2 x_0 y_0 + x_1 y_2 + x_2 y_1 + x_3 y_4 + x_4 y_3$. If $B_Q(x, y) = 0$ for all $y$, then $x_1 = x_2 = x_3 = x_4 = 0$ and $2 x_0 = 0$. If the characteristic is not $2$, then $x = 0$. If it is $2$, then $x = x_0 e_0$, and $Q(x) = x_0^2 \ne 0$ for $x \ne 0$. So the condition of case (c) holds. We apply @lem:shlt-split to $e_1$ and $e_2$, and then to $e_3$ and $e_4$. What is left is $\langle e_0 \rangle$ with the form $x_0^2$, which has no singular vector other than $0$. So by part 3 of @lem:shlt-split the rank is $2$. We write $Q(4, F)$ for this polar space.

::: theorem thm:gpol-dual (The symplectic and the parabolic quadrangle are dual) {lean="none: this library has not stated it yet"}
Let $F$ be a field. For a totally isotropic line $L = \langle u, v \rangle$ let $x_{ij} = u_i v_j - u_j v_i$, and let
$$ \varphi(L) = \langle (x_{12}, \ x_{13}, \ x_{24}, \ x_{14}, \ -x_{23}) \rangle. $$

1. The map $\varphi$ is a bijection from the lines of $W(3, F)$ onto the points of $Q(4, F)$.
2. For each point $p$ of $W(3, F)$, let $S(p)$ be the set of the lines of $W(3, F)$ through $p$. Then $\varphi(S(p))$ is the set of the points of a line of $Q(4, F)$.
3. Each line of $Q(4, F)$ is $\varphi(S(p))$ for exactly one point $p$.

So the dual of $W(3, F)$ is isomorphic to $Q(4, F)$.
:::

::: proof
We use the Klein correspondence $\kappa$ of @thm:shlt-klein, with the form $Q_K(\omega) = x_{12} x_{34} - x_{13} x_{24} + x_{14} x_{23}$ of @eq:shlt-klein on $\Lambda^2 E$. So $\kappa(L) = \langle u \wedge v \rangle$ has the coordinates $x_{ij}$.

Step 1: a line $L = \langle u, v \rangle$ is totally isotropic if and only if $x_{12} + x_{34} = 0$. Indeed
$$ B(u, v) = (u_1 v_2 - u_2 v_1) + (u_3 v_4 - u_4 v_3) = x_{12} + x_{34}. $$

Step 2: a linear map. Let $H$ be the hyperplane of $\Lambda^2 E$ with the equation $x_{12} + x_{34} = 0$. On $H$ the five coordinates $x_{12}, x_{13}, x_{14}, x_{23}, x_{24}$ are free, and $x_{34} = -x_{12}$. So the map $\lambda : H \to F^5$ with
$$ \lambda(\omega) = (x_{12}, \ x_{13}, \ x_{24}, \ x_{14}, \ -x_{23}) $$
is linear and bijective. For $\omega \in H$ we put $x_{34} = -x_{12}$ into $Q_K$:
$$ Q_K(\omega) = -x_{12}^2 - x_{13} x_{24} + x_{14} x_{23} = -\big( x_{12}^2 + x_{13} x_{24} + x_{14} \cdot (-x_{23}) \big) = -Q(\lambda(\omega)). $$
So a subspace $U$ of $H$ is totally singular for $Q_K$ if and only if $\lambda(U)$ is totally singular for $Q$.

Step 3: part 1. By part 1 of @thm:shlt-klein, $\kappa$ is a bijection from the lines of $\mathbf{P}^3(F)$ onto the singular points of $Q_K$. By Step 1 the line $L$ is totally isotropic if and only if $\kappa(L)$ lies in $H$. So $\kappa$ maps the lines of $W(3, F)$ bijectively onto the singular points of $Q_K$ in $H$. By Step 2, $\lambda$ maps these bijectively onto the singular points of $Q$. The composite map is $\varphi$.

Step 4: part 2. Let $p = \langle x \rangle$. The map $v \mapsto B(x, v)$ is a linear form, and it is not $0$, since $B$ is nondegenerate. So $x^\perp$ has dimension $3$. It contains $x$, since $B(x, x) = 0$. So $x^\perp$ is a plane $W_p$ of $\mathbf{P}^3(F)$ through $p$. A line through $p$ is $\langle x, v \rangle$, and it is totally isotropic if and only if $B(x, v) = 0$, that is, if and only if it lies in $W_p$. So $S(p) = [p, W_p]$ in the notation of part 3 of @thm:shlt-klein. By that part, $\kappa(S(p))$ is the set of the points of a totally singular subspace $U$ of dimension $2$ of $\Lambda^2 E$. The points $\kappa(L)$ with $L \in S(p)$ lie in $H$, by Step 1, and they span $U$. So $U \subseteq H$. By Step 2, $\lambda(U)$ is a totally singular subspace of dimension $2$ for $Q$. Its points are the points $\varphi(L)$ with $L \in S(p)$. So $\varphi(S(p))$ is a line of $Q(4, F)$.

Step 5: part 3. Let $M$ be a line of $Q(4, F)$, the set of the points of a totally singular subspace $U'$ of dimension $2$ of $F^5$. By Step 2, $\lambda^{-1}(U')$ is a totally singular subspace of dimension $2$ for $Q_K$, and it lies in $H$. By part 3 of @thm:shlt-klein, its points are $\kappa([p, W])$ for a point $p$ and a plane $W$ through $p$. Each line $L$ of $[p, W]$ has $\kappa(L) \in H$, so it is totally isotropic, and it lies in $W_p$ by Step 4. Each point of $W$ lies on a line of $[p, W]$. So $W \subseteq W_p$, and $W = W_p$, since both are planes. So $[p, W] = S(p)$, and $M = \varphi(S(p))$. If also $M = \varphi(S(p'))$, then $S(p) = S(p')$, since $\varphi$ is injective. The set $S(p)$ has $|F| + 1 \ge 3$ lines, and two of them meet only in $p$. So $p' = p$.

Step 6: the isomorphism. In the dual of $W(3, F)$ the points are the lines $L$ of $W(3, F)$, and the lines are the points $p$. Let $\psi(L) = \varphi(L)$ and $\psi(p) = \varphi(S(p))$. By parts 1, 2 and 3, $\psi$ is a bijection from the points of the dual onto the points of $Q(4, F)$, and from the lines of the dual onto the lines of $Q(4, F)$. The point $p$ lies on $L$ if and only if $L \in S(p)$. Since $\varphi$ is injective, this holds if and only if $\varphi(L) \in \varphi(S(p))$. So $\psi$ keeps incidence in both directions, and it is an isomorphism.
:::

Cameron proves the same theorem with the Klein correspondence [@cameronpps, Theorem 8.3]. The program checks the map $\varphi$ directly over the fields with $q = 2, 3, 4, 5, 7, 9$ elements. For each of them it finds a bijection from the lines of $W(3, q)$ onto the points of $Q(4, q)$ that maps the lines through each point onto the points of a line, and it finds each line of $Q(4, q)$ once.

```go file=examples/G25/polygon/polygon.go region=klein
```

Is $W(3, F)$ isomorphic to its dual, that is, to $Q(4, F)$? Both have the same order, so the counts do not decide. Here is a test that does. For two points $x$ and $y$ that are not collinear, let $\{x, y\}^\perp$ be the set of the points that are collinear with both. In a quadrangle of order $(s, t)$ this set has $t + 1$ points: each line through $x$ has exactly one point collinear with $y$, by the remark after @cor:gpol-rank-two. An isomorphism keeps these sets.

In $W(3, F)$ the set $\{x, y\}^\perp$ is the set of the points of the line $\langle x, y \rangle^\perp$ of $\mathbf{P}^3(F)$. Indeed a point $z$ is collinear with $x$ and $y$ if and only if $B(x, z) = B(y, z) = 0$, and these two equations are independent, since $B$ is nondegenerate. All these sets for a fixed $x$ lie in the plane $x^\perp$. Two different lines in a plane meet in exactly one point. So for a fixed $x$ and two points $y, y'$ not collinear with $x$, the sets $\{x, y\}^\perp$ and $\{x, y'\}^\perp$ have exactly $1$ or exactly $t + 1$ common points. For $q = 3$ the program counts the pairs $y, y'$ of this kind, for all $x$. In $W(3, 3)$ it finds $12960$ pairs with $1$ common point and $1080$ pairs with $4$ common points. In $Q(4, 3)$ it finds $3240$ pairs with no common point, $4320$ with $1$ and $6480$ with $2$. So $Q(4, 3)$ is not isomorphic to $W(3, 3)$, and $W(3, 3)$ is not isomorphic to its dual. For $q = 2$ and $q = 4$ the counts for the two quadrangles agree.

This is the general pattern: $Q(4, q)$ is isomorphic to its dual if and only if $q$ is even [@moorhouse2007, §28.3]. For a perfect field $F$ of characteristic $2$, that is, a field in which each element is a square, Cameron gives an isomorphism from $Q(4, F)$ to $W(3, F)$ [@cameronpps, Theorem 8.5]. In characteristic $2$ the form $B_Q$ has the radical $\langle e_0 \rangle$, and the isomorphism is the projection from the point $\langle e_0 \rangle$ onto a space of dimension $4$. So the symplectic quadrangle over such a field is isomorphic to its dual [@cameronpps, Theorem 8.6].

## The quadrangle of order (2, 2)

For $q = 2$ the quadrangles $W(3, 2)$ and $Q(4, 2)$ both have the order $(2, 2)$. By @ex:shlt-doily the first is the quadrangle of @sec:gpol-opening. The next proposition shows that there is only one quadrangle of this order. Its proof uses labels by $\{0, 1\}^3$, as in a proof of Cameron [@cameronpps, Theorem 7.3]. In a generalized quadrangle we use two facts from @sec:gpol-definition. A point off a line is collinear with exactly one point of the line. And three points that are collinear in pairs lie on one line.

We also need a set of points that meets each line once. In this proof we call a set of $5$ points, no two of them collinear, an ovoid.

::: proposition prop:gpol-doily (The quadrangle of order two) {lean="none: this library has not stated it yet"}
Each generalized quadrangle of order $(2, 2)$ is isomorphic to the quadrangle of the $15$ pairs and the $15$ splittings of @sec:gpol-opening.
:::

::: proof
Let $\mathcal{G}$ be a generalized quadrangle of order $(2, 2)$. By @prop:gpol-counts it has $15$ points and $15$ lines. Each point is collinear with $3 \cdot 2 = 6$ other points, so it is not collinear with $8$ points.

Step 1: an ovoid meets each line in exactly one point. Let $O$ be an ovoid. A line has at most one point of $O$, since two points of $O$ are not collinear. Each point of $O$ lies on $3$ lines, and these $5 \cdot 3 = 15$ lines are different. So they are all the lines, and each line has exactly one point of $O$.

Step 2: labels. Fix a point $\infty$. Let $L_1, L_2, L_3$ be the lines through $\infty$, and let $p_i^0$ and $p_i^1$ be the two other points of $L_i$. Let $X$ be the set of the $8$ points that are not collinear with $\infty$. A point $q \in X$ is not on $L_i$, so it is collinear with exactly one point of $L_i$. This point is not $\infty$, so it is $p_i^{a_i}$ for one $a_i \in \{0, 1\}$. We call $f(q) = (a_1, a_2, a_3)$ the label of $q$, and we view it as a vector of $\mathbb{F}_2^3$, with the unit vectors $e_1, e_2, e_3$. Let $E_0 = \{000, 011, 101, 110\}$ be the set of the vectors with an even number of entries $1$.

Step 3: the neighbours in $X$. Let $q \in X$, and let $u_i = p_i^{a_i}$ with $f(q) = (a_1, a_2, a_3)$. The lines $q u_1$, $q u_2$ and $q u_3$ are different. Indeed, let a line $M$ contain $u_i$ and $u_j$ with $i \ne j$. If $\infty$ is on $M$, then $M = L_i$ and $M = L_j$, which is false. So $\infty$ is off $M$, and it is collinear with two points of $M$. This is not possible. Since $q$ lies on exactly three lines, these are the lines through $q$. Let $r_i$ be the third point of $q u_i$. The point $\infty$ is not on $q u_i$, since $q \in X$. So $\infty$ is collinear with only one point of $q u_i$, the point $u_i$, and $r_i \in X$. Each point of $X$ collinear with $q$ lies on one of the three lines and is not $u_i$, so it is one of $r_1, r_2, r_3$.

We compute $f(r_i)$. The point $u_i$ is collinear with $r_i$, so the $i$-th entries of $f(r_i)$ and $f(q)$ agree. Let $j \ne i$. If the $j$-th entries agree, then $u_j$ is collinear with $q$ and with $r_i$. But $u_j$ is not on the line $q r_i$, whose points are $q$, $u_i$ and $r_i$. This is not possible. So the $j$-th entries differ, and
$$ f(r_i) = f(q) + e_j + e_k, \qquad \text{where } \{i, j, k\} = \{1, 2, 3\}. $$ {#eq:gpol-label-step}
So each point of $X$ has exactly three neighbours in $X$, that is, three points of $X$ collinear with it. Their labels are $f(q) + w$ for the three vectors $w \ne 0$ of $E_0$. In particular two collinear points of $X$ have different labels, and all labels of neighbours of $q$ lie in the set $f(q) + E_0$.

Step 4: each label in one set of four occurs twice. Three points of $X$ never have the same label. Indeed, if $q$, $r$ and $r'$ have the label $f$, all three are collinear with $p_1^{f_1}$. None of them is on $L_1$, so they lie on the two other lines through $p_1^{f_1}$. Two of them lie on one line, so they are collinear and have different labels. This is false.

Now fix $q \in X$ with $f(q) = v$, and take $r_1, r_2, r_3$ as in Step 3. By @eq:gpol-label-step, $f(r_1) = v + e_2 + e_3$. The neighbours of $r_1$ in $X$ have the labels $f(r_1) + w$ for $w \ne 0$ in $E_0$, that is, $v$, $v + e_1 + e_2 = f(r_3)$ and $v + e_1 + e_3 = f(r_2)$. The neighbour with the label $v$ is $q$, since $q$ is a neighbour of $r_1$. The neighbour with the label $f(r_2)$ is not $r_2$. Indeed, if $r_1$ and $r_2$ are collinear, then $q$, $r_1$ and $r_2$ are collinear in pairs, and they are not on one line, since $q r_1 \ne q r_2$. So it is a point $r_2' \ne r_2$. In the same way $r_1$ has a neighbour $r_3' \ne r_3$ with the label $f(r_3)$, and $r_2$ has a neighbour $r_1' \ne r_1$ with the label $f(r_1)$. The labels $f(r_1)$, $f(r_2)$ and $f(r_3)$ are different, and different from $v$. So the seven points
$$ q, \ r_1, \ r_2, \ r_3, \ r_1', \ r_2', \ r_3' $$
are different, and their labels lie in $v + E_0$. Let $z$ be the eighth point of $X$. If $f(z) \notin v + E_0$, then the labels of the three neighbours of $z$ lie in $f(z) + E_0$, which does not meet $v + E_0$. So these neighbours are not among the seven points, and they are not $z$. This is not possible, since $|X| = 8$. So $f(z) \in v + E_0$. By the first paragraph of this step, $f(z) \ne f(r_i)$, so $f(z) = v$. We write $q' = z$.

Step 5: the collinear pairs in $X$. By Step 3 each point of $X$ has exactly one neighbour with each label of $v + E_0$ other than its own. The neighbours of $q$ are $r_1, r_2, r_3$. The point $q'$ has a neighbour with the label $f(r_i)$, and it is not $r_i$, since the neighbour of $r_i$ with the label $v$ is $q$. So the neighbours of $q'$ are $r_1', r_2', r_3'$. We know that $r_1$ is collinear with $r_2'$ and $r_3'$, and that $r_2$ is collinear with $r_1'$. The neighbour of $r_2$ with the label $f(r_3)$ is not $r_3$, by the argument of Step 4, so it is $r_3'$. In the same way $r_3$ is collinear with $r_1'$ and $r_2'$. So the collinear pairs in $X$ are
$$ q r_i, \qquad q' r_i', \qquad r_i r_j' \quad (i \ne j), $$
twelve pairs in all. This is the right number, since $8 \cdot 3 / 2 = 12$. So no two points of $O_0 = \{q, r_1', r_2', r_3'\}$ are collinear, and no two points of $O_1 = \{q', r_1, r_2, r_3\}$ are collinear.

Step 6: the ovoids through a point. The sets $\{\infty\} \cup O_0$ and $\{\infty\} \cup O_1$ are ovoids. Conversely, let $O$ be an ovoid with $\infty \in O$, and let $S = O \setminus \{\infty\}$. The four points of $S$ are not collinear with $\infty$, so $S \subseteq X$. Each point of $S$ is on $3$ of the $12$ collinear pairs of Step 5, and no pair has both points in $S$. So each of the $12$ pairs has exactly one point in $S$. If $q \in S$, then $r_1, r_2, r_3 \notin S$, and the pairs $r_i r_j'$ force $r_1', r_2', r_3' \in S$. So $S = O_0$. If $q \notin S$, then the pairs $q r_i$ force $r_1, r_2, r_3 \in S$. So $S = O_1$. Thus exactly two ovoids contain $\infty$, and their only common point is $\infty$. The point $\infty$ was any point, so this holds for each point.

Step 7: the six ovoids. We count the pairs of a point and an ovoid through it in two ways: $15 \cdot 2 = 5 N$, where $N$ is the number of ovoids. So $N = 6$. Two different ovoids have at most one common point, by Step 6. Let $O$ be an ovoid. Each of its $5$ points lies on exactly one other ovoid, and different points give different ovoids. So each of the $5$ other ovoids meets $O$ in exactly one point.

Step 8: the isomorphism. Number the six ovoids $1, \dots, 6$. Map each point $x$ to the pair $\{a, b\}$ of the numbers of the two ovoids through $x$. Two points with the same pair would be two common points of two ovoids, so the map is injective. There are $15$ points and $15$ pairs, so it is a bijection. Let $L$ be a line. By Step 1 each ovoid contains exactly one point of $L$. So the pairs of the three points of $L$ are disjoint, and they form a splitting. A line is determined by two of its points, so different lines give different splittings. There are $15$ of each, so this is a bijection too. If $x$ lies on $L$, then the pair of $x$ is a pair of the splitting of $L$. Conversely, if the pair of $x$ is a pair of the splitting of $L$, then it is the pair of a point $y$ of $L$, and $x = y$. So the two bijections keep incidence in both directions.
:::

In the quadrangle of @sec:gpol-opening, the two ovoids through the pair $12$ are the set of the five pairs that contain $1$ and the set of the five pairs that contain $2$. So the six ovoids are the six letters, and the proof finds the letters back. The quadrangle $Q(4, 2)$ has the order $(2, 2)$ too. So by the proposition it is isomorphic to $W(3, 2)$, and by @thm:gpol-dual the quadrangle of @sec:gpol-opening is isomorphic to its dual. Cameron shows with the same labels that a generalized quadrangle of order $(2, t)$ has $t = 1$, $2$ or $4$, even for infinite $t$, and that for each of these values there is only one [@cameronpps, Theorem 7.3]. @exr:gpol-no-23 asks you to exclude $t = 3$ by a count.

## A quadrangle of order (2, 4)

::: example ex:gpol-two-four (The quadrangle of order two and four)
Let $F = \mathbb{F}_2$. The polynomial $z^2 + z + 1$ has no root in $\mathbb{F}_2$, since it takes the value $1$ at $z = 0$ and at $z = 1$. So on $F^6$ the quadratic form
$$ Q(x) = x_1 x_2 + x_3 x_4 + x_5^2 + x_5 x_6 + x_6^2 $$
is elliptic, as in @sec:shlt-counts. Its quadrangle $Q^{-}(5, 2)$ has the order $(2, 4)$, with $(2 + 1)(8 + 1) = 27$ points and $(4 + 1)(8 + 1) = 45$ lines.

We find the lines through the point $p = \langle e_1 \rangle$. The bilinear form is $B(x, y) = Q(x + y) - Q(x) - Q(y)$, and $B(e_1, x) = x_2$. Take $y = e_2$. Then $Q(e_2) = 0$ and $B(e_1, e_2) = 1$. The space $W = \langle e_1, e_2 \rangle^\perp$ is the set of the vectors with $x_1 = x_2 = 0$. A vector of $W$ is singular if and only if $x_3 x_4 = x_5^2 + x_5 x_6 + x_6^2$, since $-1 = 1$ in $F$. If $(x_5, x_6) = (0, 0)$, the right side is $0$, and $(x_3, x_4)$ is $(1, 0)$ or $(0, 1)$. Otherwise the right side is $1$, so $x_3 = x_4 = 1$, and $(x_5, x_6)$ is one of $(1, 0)$, $(0, 1)$, $(1, 1)$. So $W$ has the $5$ singular points
$$ \langle e_3 \rangle, \quad \langle e_4 \rangle, \quad \langle e_3 + e_4 + e_5 \rangle, \quad \langle e_3 + e_4 + e_6 \rangle, \quad \langle e_3 + e_4 + e_5 + e_6 \rangle, $$
and the $5$ lines through $p$ are the lines $\langle e_1, w \rangle$ for these $w$. This is $t + 1 = 5$, as in the proof of @prop:gpol-classical.

Now the layers from $p$ in the incidence graph. By @eq:gpol-layers they are
$$ 1, \quad t + 1 = 5, \quad (t + 1) s = 10, \quad (t + 1) st = 40, \quad s^2 t = 16, $$
and $1 + 10 + 16 = 27$ and $5 + 40 = 45$. We check two of them directly. The points collinear with $p$ are the singular points $\langle x \rangle \ne p$ with $x_2 = 0$. On these vectors $Q(x) = x_3 x_4 + x_5^2 + x_5 x_6 + x_6^2$, and $x_1$ is free. The singular vectors of $W$, with $0$, are $6$, so there are $2 \cdot 6 = 12$ singular vectors with $x_2 = 0$. Without $0$ and $e_1$ there are $10$. The points opposite $p$ have $x_2 = 1$, and then $Q(x) = x_1 + x_3 x_4 + x_5^2 + x_5 x_6 + x_6^2$. For each choice of $x_3, x_4, x_5, x_6$ exactly one $x_1$ gives $Q(x) = 0$, so there are $2^4 = 16$ such points.

From a line the layers are those of the dual order $(4, 2)$:
$$ 1, \quad 3, \quad 3 \cdot 4 = 12, \quad 3 \cdot 8 = 24, \quad 4^2 \cdot 2 = 32. $$
The program finds these layers from each of the $27$ points and from each of the $45$ lines.
:::

This quadrangle also appears in classical algebraic geometry. A general cubic surface contains $27$ lines, and they lie three at a time in $45$ planes. With these lines as points and these planes as lines, one gets the quadrangle of order $(2, 4)$ [@cameronpps, §7.1]. Its dual is $H(3, 4)$, with $45$ points and $27$ lines.

::: check chk:gpol-classical
1. How many points and lines has $H(3, 9)$, and how many lines go through a point?
2. In $W(3, F)$, which lines through the point $\langle e_1 \rangle$ are totally isotropic?
3. Find $\varphi(\langle e_1, e_3 \rangle)$ in @thm:gpol-dual, and check that it is a point of $Q(4, F)$.
:::
