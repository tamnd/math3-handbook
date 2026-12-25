---
title: Regular functions
---

## Quasi-projective varieties

The affine line, the projective line and the plane without the origin should all belong to one theory. All three are open subsets of projective varieties.

::: definition def:mrat-quasi-projective (Quasi-projective variety)
A **quasi-projective variety** is an open subset $X$ of a projective variety $Z \subseteq \mathbb{P}^n$, with the Zariski topology that it has as a subset of $\mathbb{P}^n$.
:::

::: lean def:mrat-quasi-projective
:::

Projective varieties are quasi-projective. We regard $\mathbb{A}^n$ as the standard affine piece $U_0$ of $\mathbb{P}^n$. A variety $X \subseteq \mathbb{A}^n$ is then the open subset $\overline{X} \cap U_0$ of its projective closure, so it is quasi-projective. An open subset of a quasi-projective variety is quasi-projective, and so is a closed one. As in Chapter 1, varieties may be reducible. When a statement needs an irreducible variety, we say so.

The quotient $G/H$ of two forms of the same degree has a value at each point $p = [a]$ with $H(a) \ne 0$, since a factor $\lambda$ in the coordinates cancels. These are the functions that we allow, near each point.

::: definition def:mrat-regular (Regular function)
Let $X \subseteq \mathbb{P}^n$ be a quasi-projective variety. A function $f : X \to k$ is a **regular function** if the following holds for each $p \in X$. There are an open neighbourhood $U \subseteq X$ of $p$ and two forms $G$ and $H$ of the same degree such that $H$ has no zero in $U$ and $f = G/H$ on $U$. The regular functions on an open set $U \subseteq X$ form the set $\mathcal{O}_X(U)$.
:::

::: lean def:mrat-regular
:::

Sums and products of regular functions are regular, so $\mathcal{O}_X(U)$ is a $k$-algebra. If a regular function $f$ has no zero, then $1/f = H/G$ is regular. The definition is local: a function is regular on $U$ as soon as it is regular on each set of an open cover of $U$.

On a subset of $\mathbb{A}^n = U_0$ we can use polynomials instead of forms. There $G/H$ has the value of the quotient $G(1, x_1, \dots, x_n)/H(1, x_1, \dots, x_n)$. Conversely, a quotient $g/h$ of polynomials becomes a quotient of forms of the same degree when we homogenize and multiply by a power of $x_0$. The same holds in the other pieces $U_i$.

::: lemma lem:mrat-continuous (Zeros and equality of regular functions) {lean="none: Mathlib has no regular functions on quasi-projective varieties, so their zero sets and their equality on dense sets have no statement there"}
Let $X$ be a quasi-projective variety and $f, g \in \mathcal{O}_X(X)$. The zero set of $f$ is closed in $X$. If $f = g$ on a dense subset of $X$, then $f = g$.
:::

::: proof
A subset of $X$ is closed if its intersection with each set of an open cover is closed there. On a set $U$ where $f = G/H$, the zero set is $V(G) \cap U$, and this is closed in $U$. For the second part apply the first to $f - g$. Its zero set is closed and dense.
:::

## Functions on affine varieties

For an affine variety $X$ we now have two kinds of functions: the polynomial functions of Chapter 1, which form $k[X]$, and the regular functions. The definition of a regular function allows many different quotients. The next theorem says that they add up to nothing new.

::: theorem thm:mrat-affine-regular (Regular functions on an affine variety) {lean="none: Mathlib has no regular functions on a principal open set of an affine variety as sets of points, so their description by b/a^m is not there"}
Let $X \subseteq \mathbb{A}^n$ be an affine variety and $a \in k[X]$. A function on the principal open set $D(a)$ is regular exactly when it has the form $b/a^m$ with $b \in k[X]$ and $m \ge 0$. So $\mathcal{O}_X(D(a)) = k[X]_a$, and in particular $\mathcal{O}_X(X) = k[X]$.
:::

::: proof
A function $b/a^m$ is a quotient of polynomials whose denominator has no zero in $D(a)$, so it is regular. Conversely let $f$ be regular on $D(a)$.

*One denominator near each point.* Let $p \in D(a)$. There are a neighbourhood $U \subseteq D(a)$ of $p$ and $g, h \in k[X]$ such that $h$ has no zero in $U$ and $f = g/h$ on $U$. The principal open sets are a basis of the topology, so there is an $e \in k[X]$ with $p \in D(e) \subseteq U$. Put $g_p = eg$ and $h_p = eh$. Then $h_p(p) \ne 0$, and we claim that
$$ f\,h_p = g_p \quad \text{at every point of } D(a) . $$ {#eq:mrat-one-denominator}
In $D(e)$ this holds since $f = g/h$ there. Outside $D(e)$ we have $e = 0$, so both sides are $0$.

*Finitely many points are enough.* The functions $h_p$ for all $p \in D(a)$ have no common zero in $D(a)$. So $a$ vanishes at every common zero of the $h_p$ in $X$. By the Nullstellensatz (@thm:avar-dictionary) a power of $a$ lies in the ideal that the $h_p$ generate:
$$ a^m = c_1h_{p_1} + \dots + c_rh_{p_r} , \qquad c_i \in k[X] . $$
This sum is finite, and the sets $D(h_{p_1}), \dots, D(h_{p_r})$ already cover $D(a)$.

*Gluing.* We multiply by $f$ and use @eq:mrat-one-denominator. On $D(a)$ we get
$$ a^mf = c_1h_{p_1}f + \dots + c_rh_{p_r}f = c_1g_{p_1} + \dots + c_rg_{p_r} . $$
The right side is an element $b$ of $k[X]$, so $f = b/a^m$. For $a = 1$ this is the last statement. Different elements of $k[X]_a$ are different functions on $D(a)$ (@prop:avar-principal).
:::

The proof does not use that $X$ is irreducible. The step that multiplies by $e$ is the reason: it makes both sides of @eq:mrat-one-denominator vanish on the parts of $X$ where we know nothing about $g/h$.

## A function without a global formula

On an open set that is not principal, one quotient may not be enough.

::: example ex:mrat-two-formulas (Two quotients, one function)
Let $X = V(xw - yz) \subseteq \mathbb{A}^4$. The points of $X$ are the matrices with the rows $(x, y)$ and $(z, w)$ and determinant $0$. On the open set $U = D(y) \cup D(w)$ put
$$ f = \frac{x}{y} \ \text{ if } y \ne 0 , \qquad f = \frac{z}{w} \ \text{ if } w \ne 0 . $$
If both are not $0$, the two values agree, since $xw = yz$ (@fig:mrat-local). So $f$ is regular on $U$. Its value is the number $\lambda$ for which the first column of the matrix is $\lambda$ times the second.

No single quotient $g/h$ with $g, h \in k[X]$ gives $f$ on all of $U$. Suppose there is one, and $h$ has no zero in $U$. For $\lambda \in k$ let $E_\lambda \subseteq X$ be the plane of the matrices with first column $\lambda$ times the second. It has the coordinates $y$ and $w$, and it meets the complement of $U$ only in the zero matrix $0$. On $E_\lambda$ the polynomial $h$ has at most one zero. A nonconstant polynomial in two variables has infinitely many zeros, so $h$ is the constant $h(0)$ on $E_\lambda$, and $h(0) \ne 0$. This holds for every $\lambda$, and every point of $U$ is in some $E_\lambda$. Hence $f = g/h(0)$ on $U$ is a polynomial function. On $E_\lambda$ without the point $0$ it has the value $\lambda$, so it has the value $\lambda$ at $0$ as well. But $0$ lies in all the planes $E_\lambda$, a contradiction.
:::

::: figure fig:mrat-local {fig=g7-mrat-local width=0.8}
The function $f$ of @ex:mrat-two-formulas. On $D(y)$ it is $x/y$, on $D(w)$ it is $z/w$, and where the two sets overlap the quotients agree. Outside both sets, where $y = w = 0$, the function has no value.
:::

## The local ring of a point

Sometimes only the behaviour near one point matters. Two regular functions, each given on an open neighbourhood of $p$, are *equal near $p$* if they agree on some neighbourhood of $p$. The classes of functions near $p$ form a ring $\mathcal{O}_{X,p}$. The classes with value $0$ at $p$ form an ideal $\mathfrak{m}_p$. Every class outside $\mathfrak{m}_p$ is a unit, because $1/f$ is regular where $f \ne 0$. So $\mathcal{O}_{X,p}$ is a [[local-ring]] with the maximal ideal $\mathfrak{m}_p$, and evaluation at $p$ gives $\mathcal{O}_{X,p}/\mathfrak{m}_p \cong k$. We call it the *local ring* of $X$ at $p$. It does not change when we replace $X$ by an open neighbourhood of $p$.

::: proposition prop:mrat-local-ring (The local ring of an affine variety) {lean="none: Mathlib has no local ring of a variety at a point as germs of regular functions, so its identification with the localization is not there"}
Let $X$ be an affine variety, $p \in X$, and $M \subseteq k[X]$ the maximal ideal of the functions that vanish at $p$. Then $\mathcal{O}_{X,p}$ is the localization $k[X]_M$ of A7, @def:lclz-at-prime.
:::

::: proof
A fraction $g/h$ with $h(p) \ne 0$ gives a class in $\mathcal{O}_{X,p}$, and every class arises in this way by @def:mrat-regular. Suppose that $g/h$ gives the class $0$. Then $g$ vanishes on some $D(e)$ with $e(p) \ne 0$. So $eg = 0$ in $k[X]$, and $g/h = 0$ in $k[X]_M$.
:::

::: check chk:mrat-regular
1. On the circle $C$ in $\mathbb{A}^2$ with $\operatorname{char} k \ne 2$, find a quotient for $f = (1 - x)/y$ that is defined at $(1, 0)$. What is $f(1, 0)$?
2. Which functions are regular on $\mathbb{A}^1 \setminus \{ 0, 1 \}$?
3. Let $X = V(xy) \subseteq \mathbb{A}^2$ and $p = (1, 0)$. Show that $y$ is $0$ in $\mathcal{O}_{X,p}$.
:::
