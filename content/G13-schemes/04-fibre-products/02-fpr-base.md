---
title: Schemes over a base
---

## Schemes with a structure morphism

An algebra over $\mathbb{R}$ is a ring with a homomorphism from $\mathbb{R}$. For schemes the arrow goes in the other direction, and the base can be any scheme.

::: definition def:fpr-over (Scheme over a base)
Let $S$ be a scheme. An **S-scheme** is a scheme $X$ together with a morphism $X \to S$, the *structure morphism*. An *$S$-morphism* from $X$ to $Y$ is a morphism $h : X \to Y$ for which the composite of $h$ with $Y \to S$ is the structure morphism of $X$. We write $\operatorname{Hom}_S(X, Y)$ for the set of the $S$-morphisms. If $S = \operatorname{Spec} A$, we also say *$A$-scheme* and *$A$-morphism*.
:::

::: lean def:fpr-over
:::

By @thm:aff-adjunction an $A$-scheme is a scheme $X$ with a homomorphism $A \to \Gamma(X, \mathcal{O}_X)$. So all rings $\mathcal{O}_X(U)$ are $A$-algebras, and the restrictions are $A$-linear. A morphism is an $A$-morphism exactly when its pullback of functions is $A$-linear. For a field this is the condition of @rem:lrs-linear. For $S = \operatorname{Spec} k$ we get the $k$-schemes and the $k$-morphisms of @sec:schm-points. Each scheme is a $\mathbb{Z}$-scheme in exactly one way (@cor:aff-canonical-map), and all morphisms are $\mathbb{Z}$-morphisms.

::: example ex:fpr-over (The same scheme over three bases)
Let $X = \operatorname{Spec}\mathbb{C}$. How many morphisms $X \to X$ are there?

1. Over $\mathbb{C}$ there is one, the identity.
2. Over $\mathbb{R}$ there are two, the identity and the complex conjugation.
3. Over $\mathbb{Z}$ there is one for each homomorphism of fields $\mathbb{C} \to \mathbb{C}$. There are infinitely many of them.

Now let $X = \mathbb{A}^1_{\mathbb{C}} = \operatorname{Spec}\mathbb{C}[t]$. A $\mathbb{C}$-morphism $\operatorname{Spec}\mathbb{C} \to X$ is a number $c$, the image of $t$. A morphism over $\mathbb{Z}$ is a number together with a homomorphism $\mathbb{C} \to \mathbb{C}$.
:::

An $S$-morphism $S \to X$ is called a *section* of $X \to S$. The integer solutions of the circle are the sections of $C \to \operatorname{Spec}\mathbb{Z}$. For a field $k$ the sections of $X \to \operatorname{Spec} k$ are the points $x$ for which $k \to \kappa(x)$ is an isomorphism (@prop:schm-points). They are called *$k$-rational points* and form the set $X(k)$.

## The fibre product

Let $X$ and $Y$ be $S$-schemes. We look for the $S$-scheme whose points are the pairs of a point of $X$ and a point of $Y$. Here "point" means a point with values in a scheme $T$. F6 has the general notion (@def:lim-pullback).

::: definition def:fpr-fibre-product (Fibre product of schemes)
Let $f : X \to S$ and $g : Y \to S$ be morphisms of schemes. A **fibre product of schemes** $X$ and $Y$ over $S$ is a scheme $X \times_S Y$ with morphisms $p : X \times_S Y \to X$ and $q : X \times_S Y \to Y$ such that $f \circ p = g \circ q$, and with this universal property. For each scheme $T$ and all morphisms $a : T \to X$ and $b : T \to Y$ with $f \circ a = g \circ b$ there is exactly one morphism $h : T \to X \times_S Y$ with $p \circ h = a$ and $q \circ h = b$. We write $h = (a, b)$.
:::

::: lean def:fpr-fibre-product
:::

The definition says that the square in @fig:fpr-square is a pullback in the category of schemes. In terms of points with values in $T$ we have a bijection
$$ (X \times_S Y)(T) \to X(T) \times_{S(T)} Y(T) , \qquad h \mapsto (p \circ h, q \circ h) , $$ {#eq:fpr-functor}
for each scheme $T$, and it is natural in $T$. Here $X(T)$ is the set of all morphisms $T \to X$. Only for a $k$-scheme $X$ and the field $k$ itself does $X(k)$ mean the $k$-morphisms, as in @sec:schm-points. On the right side we have a fibre product of sets: the pairs $(a, b)$ with the same image in $S(T)$. If $T$ is an $S$-scheme, we can restrict to $S$-morphisms and get
$$ \operatorname{Hom}_S(T, X \times_S Y) = \operatorname{Hom}_S(T, X) \times \operatorname{Hom}_S(T, Y) . $$ {#eq:fpr-functor-base}
So $X \times_S Y$ is the product of $X$ and $Y$ in the category of $S$-schemes.

::: figure fig:fpr-square {fig=g13-fpr-square width=0.66}
The universal property of the fibre product. Each pair $(a, b)$ that agrees over $S$ comes from exactly one morphism $h$, the dashed arrow.
:::

A fibre product is unique up to a unique isomorphism that respects $p$ and $q$. This holds for each pullback, by the uniqueness of $h$. The next section proves that it always exists. We often write an equality sign for such an isomorphism.

Several facts follow from the universal property only. We have $X \times_S S = X$ and $X \times_S Y = Y \times_S X$. For $S$-morphisms $u : X \to X'$ and $v : Y \to Y'$ there is a morphism $u \times v : X \times_S Y \to X' \times_S Y'$, given by the pair $(u \circ p, v \circ q)$. The pair of two identities gives the *diagonal*
$$ \Delta_X = (\mathrm{id}_X, \mathrm{id}_X) : X \to X \times_S X . $$ {#eq:fpr-diagonal}
On points with values in $T$ it is $a \mapsto (a, a)$. Chapter 6 uses the diagonal to exclude the line with two origins. An $S$-morphism $u : X \to Y$ has a *graph* $(\mathrm{id}_X, u) : X \to X \times_S Y$, and @exr:fpr-graph connects it with the diagonal of $Y$.

::: example ex:fpr-equal-functions (Fibre products that you know)
1. Let $f_1, f_2 : X \to \mathbb{A}^1_{\mathbb{Z}}$ be two functions on $X$. The fibre product of $f_1$ and $f_2$ over $\mathbb{A}^1_{\mathbb{Z}}$ has the $T$-valued points $(a, b)$ with $a^\flat(f_1) = b^\flat(f_2)$. It is the solution of the equation $f_1(x) = f_2(x')$ in two points of $X$.
2. Let $S$ be an open subscheme of a scheme $S'$, and let $X$ and $Y$ be $S$-schemes. Two morphisms $T \to S$ are equal exactly when they are equal as morphisms to $S'$. So $X \times_S Y = X \times_{S'} Y$.
:::

The base matters. When the ring of the base grows, two points must agree in more ways, so the product becomes smaller. We will see that $\operatorname{Spec}\mathbb{C} \times_{\mathbb{C}} \operatorname{Spec}\mathbb{C}$ is one point, that the product over $\mathbb{R}$ has two points, and that the product over $\mathbb{Q}$ has infinitely many. Here $\times_{\mathbb{C}}$ stands for $\times_{\operatorname{Spec}\mathbb{C}}$.

::: check chk:fpr-base
1. Let $A$ be a ring. Which $A$-morphisms $\mathbb{A}^1_A \to \mathbb{A}^1_A$ are there?
2. Find all $\mathbb{R}$-morphisms $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}[t]$. What are their images?
3. Show with @eq:fpr-functor that $X \times_X Y = Y$ for each morphism $Y \to X$.
4. Let $u : X \to Y$ be an $S$-morphism. Is $u$ determined by its graph? Which composite gives $u$ back?
:::
