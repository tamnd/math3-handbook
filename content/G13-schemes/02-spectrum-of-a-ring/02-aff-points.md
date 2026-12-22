---
title: The points and the topology
---

## Points and their fields

Recall from A7 that the points of $\operatorname{Spec} A$ are the prime ideals of $A$ (@def:prsp-spectrum). When we speak of a point we often write $x$ for it and $\mathfrak{p}_x$ for the prime ideal. The closed sets are the sets $V(I)$ of the primes that contain an ideal $I$, and the sets
$$ D(f) = \{ x \in \operatorname{Spec} A : f \notin \mathfrak{p}_x \} , \qquad f \in A , $$
form a basis of the topology, with $D(f) \cap D(g) = D(fg)$. Each $D(f)$ is quasi-compact (@exr:prsp-basic-open). The zero ring has no prime ideal, so its spectrum is empty.

The prime $\mathfrak{p}_x$ has a residue field (@def:lclz-residue-field). In this book it belongs to the point.

::: definition def:aff-residue-field (Residue field and value)
Let $x$ be a point of $\operatorname{Spec} A$ with the prime ideal $\mathfrak{p} = \mathfrak{p}_x$. The **residue field of a point** $x$ is the field
$$ \kappa(x) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}} , $$
which is the field of fractions of $A/\mathfrak{p}$. The *value* $f(x) \in \kappa(x)$ of an element $f \in A$ at $x$ is the image of $f$ under $A \to A/\mathfrak{p} \to \kappa(x)$.
:::

The kernel of $A \to \kappa(x)$ is $\mathfrak{p}_x$. So $f(x) = 0$ exactly when $f \in \mathfrak{p}_x$. Now the notation of A7 has a meaning: $V(I)$ is the set of the common zeros of the elements of $I$, and $D(f)$ is the set where $f$ is not zero. A fraction $a/s \in A_{\mathfrak{p}}$ has a value at $x$ too, the quotient $a(x)/s(x)$, since $s(x) \ne 0$. If $\mathfrak{p}$ is a maximal ideal, then $A/\mathfrak{p}$ is already a field, and it is $\kappa(x)$. The maximal ideals are the closed points, since the closure of $x$ is $V(\mathfrak{p}_x)$ (@ex:prsp-closure-point).

::: example ex:aff-z12 (The spectrum of $\mathbb{Z}/12$)
The prime ideals of $\mathbb{Z}/12$ are $(2)$ and $(3)$. Both are maximal, with the residue fields $\mathbb{F}_2$ and $\mathbb{F}_3$. So $\operatorname{Spec}\mathbb{Z}/12$ has two closed points. The value of the class of $n$ at the first point is $n$ modulo $2$, and at the second point it is $n$ modulo $3$. There are six pairs of values but twelve elements. The element $6$ has the value $0$ at both points, and $6 \ne 0$ in $\mathbb{Z}/12$. This is possible because $6^2 = 36 = 0$. By @thm:prsp-nilradical an element of a ring has the value $0$ at all points exactly when it is nilpotent.
:::

## The affine line over a field

Let $k$ be a field. The ring $k[x]$ is a principal ideal domain. So its prime ideals are $(0)$ and the ideals $(f)$ with a monic irreducible polynomial $f$. The second kind are the closed points, and the residue field is $k[x]/(f)$, an extension of $k$ of degree $\deg f$. The point $\eta$ with the prime $(0)$ is the [[generic-point|generic point]]. Its closure is the whole line, and its residue field is $k(x)$. The value of a polynomial at $\eta$ is the polynomial itself, as an element of $k(x)$.

If $k$ is algebraically closed, the irreducible monic polynomials are the $x - a$ with $a \in k$. So the closed points are the elements of $k$, all residue fields of closed points are $k$, and the value of $f$ at $(x - a)$ is $f(a)$. Up to the point $\eta$ this is the affine line of G7.

Over $\mathbb{R}$ there are two kinds of closed points. The ideals $(x - a)$ with $a \in \mathbb{R}$ have the residue field $\mathbb{R}$. The ideals $(x^2 + bx + c)$ with $b^2 < 4c$ have the residue field $\mathbb{R}[x]/(x^2 + bx + c) \cong \mathbb{C}$. Such a polynomial has two roots $z$ and $\bar z$ in $\mathbb{C} \setminus \mathbb{R}$. So the closed points of $\operatorname{Spec}\mathbb{R}[x]$ are the orbits of complex conjugation on $\mathbb{C}$ (@exr:prsp-real-line), and we can draw them as a closed half-plane. This is the right side of @fig:aff-line.

::: figure fig:aff-line {fig=g13-aff-line width=0.95}
Left: the closed points of $\operatorname{Spec}\mathbb{C}[x]$ are the complex numbers. Right: the closed points of $\operatorname{Spec}\mathbb{R}[x]$ are the real numbers, on the edge, and the pairs of conjugate numbers, inside the half-plane. The points $1 + i$ and $1 - i$ on the left lie over the one point $(x^2 - 2x + 2)$ on the right. The hollow dot is the generic point.
:::

The pictures hide two things. The generic point has no place in them. It is not at the side of the plane, since it lies in every nonempty open set. Also, the topology is not the one of the paper. A closed set other than the whole space is a finite set of closed points. So the closed points of the unit disk are dense in $\operatorname{Spec}\mathbb{C}[x]$, and no two nonempty open sets are disjoint.

::: example ex:aff-real-values (Values of a real polynomial)
Take $f = x^3 + x$ in $\mathbb{R}[x]$. At the point $(x - a)$ its value is $a^3 + a \in \mathbb{R}$. At the point $(x^2 + 1)$ its value is the class of $x(x^2 + 1)$ in $\mathbb{R}[x]/(x^2 + 1)$, and this is $0$. So $f$ has two zeros on the line over $\mathbb{R}$, the points $(x)$ and $(x^2 + 1)$, and the degrees of their residue fields are $1$ and $2$. Their sum is the degree of $f$. In G7 we needed $\mathbb{C}$ to have three zeros. Here the point $(x^2 + 1)$ keeps the two missing roots, but it does not say which root is $i$. At the point $(x^2 - 2x + 2)$ we have $x^2 = 2x - 2$, so $x^3 = 2x^2 - 2x = 2x - 4$, and $f$ has the value $3x - 4 \ne 0$.
:::

## The affine line over the integers

The space $\operatorname{Spec}\mathbb{Z}[x]$ is the **affine line over the integers**. By @exr:prsp-dim-zx it has four kinds of points. In the table $p$ is a prime number, $f \in \mathbb{Z}[x]$ is a primitive irreducible polynomial of positive degree, and $g \in \mathbb{Z}[x]$ is monic with an irreducible reduction $\bar g$ modulo $p$.

| prime ideal | residue field | the closure of the point |
| --- | --- | --- |
| $(0)$ | $\mathbb{Q}(x)$ | the whole space |
| $(p)$ | $\mathbb{F}_p(x)$ | the fibre over $p$, a copy of $\operatorname{Spec}\mathbb{F}_p[x]$ |
| $(f)$ | $\mathbb{Q}[x]/(f)$ | the curve $V(f)$ |
| $(p, g)$ | $\mathbb{F}_p[x]/(\bar g)$ | the point |

The inclusion $\mathbb{Z} \to \mathbb{Z}[x]$ gives a map $\operatorname{Spec}\mathbb{Z}[x] \to \operatorname{Spec}\mathbb{Z}$, and it sends a prime $P$ to $P \cap \mathbb{Z}$. Over the point $(p)$ lie the primes that contain $p$. They are the points of the affine line over $\mathbb{F}_p$. Over the point $(0)$ lie the primes $(0)$ and $(f)$, and these are the points of the affine line over $\mathbb{Q}$. So the affine line over $\mathbb{Z}$ is the family of the affine lines over all prime fields. A polynomial $F \in \mathbb{Z}[x]$ is a function on this family, and its zeros form a curve that meets most fibres. @fig:aff-zx shows the curve $x^2 + 1 = 0$ and the function $2x - 1$.

::: figure fig:aff-zx {fig=g13-aff-zx width=0.95}
The space $\operatorname{Spec}\mathbb{Z}[x]$ with its fibres over $2$, $3$, $5$ and $7$. A program found the points. The point $(p, x - r)$ has the height $r/p$ in its fibre. Dots on the curve: the points of $V(x^2 + 1)$. Over $2$ there is one point, which counts twice. Over $3$ and $7$ there is one point with a residue field of degree $2$, drawn hollow. Over $5$ there are two points. Squares: the zeros of $2x - 1$. There is none over $2$.
:::

::: example ex:aff-gauss-points (The points of $x^2 + 1 = 0$ over $2$, $3$ and $5$)
The points $(p, g)$ of $V(x^2 + 1)$ over $p$ are given by the irreducible factors $\bar g$ of $x^2 + 1$ in $\mathbb{F}_p[x]$.

1. $p = 2$: here $x^2 + 1 = (x + 1)^2$. The only point is $(2, x + 1)$, with the residue field $\mathbb{F}_2$.
2. $p = 3$: the squares in $\mathbb{F}_3$ are $0$ and $1$, so $-1 = 2$ is no square, and $x^2 + 1$ is irreducible. The only point is $(3, x^2 + 1)$. Its residue field has $9$ elements.
3. $p = 5$: $2^2 = 4 = -1$, so $x^2 + 1 = (x - 2)(x - 3)$. The two points are $(5, x - 2)$ and $(5, x - 3)$, with the residue field $\mathbb{F}_5$.

The curve has one more point, the prime $(x^2 + 1)$ itself. It lies over $(0)$ and has the residue field $\mathbb{Q}(i)$. All these points together are the closed set $V(x^2 + 1)$, a copy of $\operatorname{Spec}\mathbb{Z}[x]/(x^2 + 1) = \operatorname{Spec}\mathbb{Z}[i]$ by @prop:prsp-functorial. @sec:aff-fibres counts them for all $p$.
:::

::: example ex:aff-half (The function $2x - 1$)
We look for the closed points where $F = 2x - 1$ has the value $0$. At a point $(p, x - r)$ the value is $2r - 1 \in \mathbb{F}_p$. For odd $p$ it is $0$ for exactly one class $r$, the inverse of $2$, and this is $r = (p + 1)/2$. So the zeros are $(3, x - 2)$, $(5, x - 3)$, $(7, x - 4)$ and so on, one for each odd prime. In $\mathbb{F}_p[x]$ the polynomial $2x - 1$ has degree $1$. So no point $(p, g)$ with $\deg g \ge 2$ is a zero.

For $p = 2$ the polynomial is $-1 = 1$. So on the fibre over $2$ the function has the value $1$ at every point, and it has no zero there. If you think of the curve as the graph of the rational number $x = 1/2$, then it leaves the line at $2$, where $1/2$ has its pole. In Chapter 3 the projective line over $\mathbb{Z}$ has a point for it.
:::

::: pitfall pit:aff-fibre-dot (A curve can have more points in a fibre than a picture shows)
Over $3$ the set $V(x^2 + 1)$ is one point, but this point is not a dot with one coordinate in $\mathbb{F}_3$. A drawing with the heights $0$, $1$, $2$ over $3$ has no place for it. If you search only for roots in $\mathbb{F}_p$, you miss all points of degree at least $2$, and you find that the curve has no points over $3$, $7$ and $11$. The points of the fibre are the irreducible factors, not the roots.
:::

::: check chk:aff-points
1. Find the points of $\operatorname{Spec}\mathbb{Q}[x]$ where $x^4 - 4$ is zero, with their residue fields.
2. At which points of $\operatorname{Spec}\mathbb{Z}/12$ is the class of $10$ zero? Which elements of $\mathbb{Z}/12$ have the same values as $10$ at all points?
3. Let $k$ be algebraically closed. What is the value of $x^2 + 1$ at the generic point of $\operatorname{Spec} k[x]$? Is it zero for some $k$?
4. Find the points of $V(3x - 1) \subseteq \operatorname{Spec}\mathbb{Z}[x]$ over $2$, $3$ and $5$.
:::
