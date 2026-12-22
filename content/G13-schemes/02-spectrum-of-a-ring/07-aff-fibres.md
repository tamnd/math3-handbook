---
title: Fibres of a map of spectra
---

## The fibre has a ring

Let $\varphi : A \to B$ be a ring homomorphism, and let $f : \operatorname{Spec} B \to \operatorname{Spec} A$ be its morphism. Which points lie over a point $y$ of $\operatorname{Spec} A$, and which functions live there? For $\mathbb{C}[t] \to \mathbb{C}[x]$, $t \mapsto x^2$, the points over $t = c$ are the solutions of $x^2 = c$. The ring that belongs to this equation is $\mathbb{C}[x]/(x^2 - c)$. It arises from $\mathbb{C}[x]$ when we put $t = c$, that is, from the tensor product of $\mathbb{C}[x]$ with the residue field at $t = c$ over $\mathbb{C}[t]$.

::: proposition prop:aff-fibre (The fibre over a point)
Let $\varphi : A \to B$ be a ring homomorphism, let $f : \operatorname{Spec} B \to \operatorname{Spec} A$ be its morphism, and let $y \in \operatorname{Spec} A$ be a point with the prime $\mathfrak{p}$. The homomorphism $B \to B \otimes_A \kappa(y)$, $b \mapsto b \otimes 1$, gives a morphism
$$ i : \operatorname{Spec}(B \otimes_A \kappa(y)) \to \operatorname{Spec} B , $$ {#eq:aff-fibre}
and $i$ is a homeomorphism onto the set $f^{-1}(y)$ with the topology of a subset. If $\mathfrak{p}$ is maximal, then $B \otimes_A \kappa(y) = B/\mathfrak{p}B$, and the fibre is a closed subscheme.
:::

::: proof
By @thm:lclz-fibre the map $i$ is a bijection onto $f^{-1}(y)$. We have to compare the topologies. The ring $F = B \otimes_A \kappa(y)$ arises from $B$ in two steps. The field $\kappa(y)$ is the localization of $A/\mathfrak{p}$ at the nonzero elements. So $F$ is the localization of $C = B/\mathfrak{p}B$ at the image $S$ of $A \setminus \mathfrak{p}$. By @prop:prsp-functorial $\operatorname{Spec} C \to \operatorname{Spec} B$ is a homeomorphism onto a closed subset. For the second step let $j : \operatorname{Spec} S^{-1}C \to \operatorname{Spec} C$. The basic open set $D(c/s)$ of $\operatorname{Spec} S^{-1}C$ is $D(c/1) = j^{-1}(D(c))$. So each open set of $\operatorname{Spec} S^{-1}C$ is the preimage of an open set, and the injective continuous map $j$ is a homeomorphism onto its image. If $\mathfrak{p}$ is maximal, then $\kappa(y) = A/\mathfrak{p}$ and $F = B/\mathfrak{p}B$.
:::

In this chapter the *fibre* of $f$ over $y$ is the affine scheme $\operatorname{Spec}(B \otimes_A \kappa(y))$. Chapter 4 explains the tensor product as a fibre product of schemes. A point $x$ in the fibre has the same residue field in the fibre and in $\operatorname{Spec} B$, because a quotient by an ideal inside $\mathfrak{p}_x$ and a localization at elements outside $\mathfrak{p}_x$ do not change $\kappa(x)$. But the ring of the fibre can have nilpotent elements also when $B$ has none.

For $A = \mathbb{Z}$ and $B = \mathbb{Z}[x]$ the fibre over $(p)$ is $\operatorname{Spec}\mathbb{F}_p[x]$, and over $(0)$ it is $\operatorname{Spec}\mathbb{Q}[x]$. This is the family of lines in @sec:aff-points. For $B = \mathbb{Z}[x]/(F)$ the fibre over $(p)$ is $\operatorname{Spec}\mathbb{F}_p[x]/(\bar F)$.

## The Gaussian integers

::: example ex:aff-gaussian (Three kinds of fibres)
For $B = \mathbb{Z}[i] = \mathbb{Z}[x]/(x^2 + 1)$ the fibre over $(p)$ has the ring $\mathbb{F}_p[x]/(x^2 + 1)$.

1. Over $2$ the ring is $\mathbb{F}_2[x]/(x + 1)^2$. With $\varepsilon = x + 1$ this is $\mathbb{F}_2[\varepsilon]$. The fibre is a double point. In $\mathbb{Z}[i]$ this says $2 = -i(1 + i)^2$.
2. Over $3$ the ring is the field $\mathbb{F}_9$. The fibre is one point with a residue field of degree $2$. The number $3$ is a prime of $\mathbb{Z}[i]$.
3. Over $5$ the ring is $\mathbb{F}_5[x]/(x - 2) \times \mathbb{F}_5[x]/(x - 3)$, two copies of $\mathbb{F}_5$. The fibre has two points. In $\mathbb{Z}[i]$ we have $5 = (2 + i)(2 - i)$.
4. Over $(0)$ the ring is $\mathbb{Q}(i)$, one point with a residue field of degree $2$ over $\mathbb{Q}$.
:::

The rings are different, but all four have dimension $2$ over the residue field of the point below. @fig:aff-gaussian shows the fibres up to $29$. We now prove that nothing else happens.

::: figure fig:aff-gaussian {fig=g13-aff-gaussian width=0.95}
The spectrum of $\mathbb{Z}[i]$ over the spectrum of $\mathbb{Z}$, for the primes up to $29$. The program finds the factors of $x^2 + 1$ modulo $p$. Two dots: $p$ is a product of two Gaussian primes that are not associated, with one of them given. One hollow dot: $p$ is a Gaussian prime, with a residue field of $p^2$ elements. The ringed dot over $2$ is a double point.
:::

::: proposition prop:aff-fibre-degree (Points counted with their degrees)
Let $B$ be an $A$-algebra that is a free $A$-module of rank $n$, and let $y \in \operatorname{Spec} A$. The fibre over $y$ has finitely many points $x_1, \dots, x_r$. Its ring is the product of its local rings $F_1, \dots, F_r$ at these points, and
$$ \sum_{i = 1}^r e_i \, [\kappa(x_i) : \kappa(y)] = n , $$ {#eq:aff-degree}
where $e_i \ge 1$ is the length of the ring $F_i$ as a module over itself.
:::

::: proof
The ring $F = B \otimes_A \kappa(y)$ is a vector space of dimension $n$ over $\kappa(y)$, since $B \cong A^n$. So it is an Artinian ring (@prop:nart-finite-algebra), and it is the product of finitely many Artinian local rings $F_1, \dots, F_r$ (@thm:nart-structure). The spectrum of a finite product is the disjoint union of the spectra (@exr:aff-product), and each $F_i$ has one prime ideal. So the points are $x_1, \dots, x_r$, and $F_i$ is the local ring at $x_i$. A composition series of $F_i$ has $e_i$ steps, and each quotient is isomorphic to the residue field $\kappa(x_i)$. So $F_i$ has the dimension $e_i[\kappa(x_i) : \kappa(y)]$ over $\kappa(y)$. The sum of these dimensions is $n$.
:::

For $\mathbb{Z}[i]$ we have $n = 2$. So a fibre is of one of three kinds: two points with $e = 1$ and degree $1$, one point with $e = 1$ and degree $2$, or one point with $e = 2$ and degree $1$. By @prop:ufd-gaussian-mod-p and @thm:ufd-gaussian-primes the first kind occurs for $p \equiv 1$ modulo $4$, the second for $p \equiv 3$ modulo $4$, and the third only for $p = 2$. The next section counts the same points with a program that knows nothing about Gaussian integers.

::: example ex:aff-squaring-fibres (The fibres of the squaring map)
Let $k$ be a field and $k[t] \to k[x]$, $t \mapsto x^2$. The $k[t]$-module $k[x]$ is free with the basis $1, x$, so $n = 2$. Over $t = c$ with $c \in k$ the ring is $k[x]/(x^2 - c)$, one of the four cases of @ex:lrs-parabola: two points, a double point, or one point of degree $2$. Over the generic point the ring is $k(x)$ as an algebra over $k(t)$ with $t = x^2$, one point of degree $2$.

If $1 + 1 = 0$ in $k$ and $k$ is algebraically closed, then $x^2 - c = (x - \sqrt{c})^2$. So each fibre over a closed point is a double point. The map is a bijection on closed points, and it is even a homeomorphism. It is not an isomorphism, since $x$ is not a polynomial in $x^2$. The fibres show this at each point, and the map of sets does not show it anywhere.
:::

## When fibres are empty or jump

The proposition needs that $B$ is free. Otherwise the number in @eq:aff-degree can change from fibre to fibre.

::: example ex:aff-half-fibres (A curve that misses a point)
Let $B = \mathbb{Z}[x]/(2x - 1)$. Since $x$ is an inverse of $2$, this ring is $\mathbb{Z}[1/2]$ (@prop:lclz-away-quotient), and $\operatorname{Spec} B \to \operatorname{Spec}\mathbb{Z}$ is the inclusion of the open set $D(2)$. Over an odd prime $p$ the fibre has the ring $\mathbb{F}_p$, one point. Over $2$ the ring is $\mathbb{F}_2[x]/(-1) = 0$, so the fibre is the empty scheme. This agrees with @ex:aff-half. So $\operatorname{Spec} B$ is a closed subset of the affine line over $\mathbb{Z}$, and its image in $\operatorname{Spec}\mathbb{Z}$ is not closed. A finitely generated abelian group in which only $0$ has finite order is free. For a free group all fibres have the same dimension by @prop:aff-fibre-degree. So $\mathbb{Z}[1/2]$ is not finitely generated as a group.
:::

::: example ex:aff-jump (A fibre that is a whole line)
Let $B = k[t, x]/(tx)$ over $k[t]$. Over $t = c$ with $c \ne 0$ the ring is $k[x]/(cx) = k$, one point. Over $t = 0$ the ring is $k[x]$, a whole line. The space $\operatorname{Spec} B$ consists of the two axes $t = 0$ and $x = 0$ of the plane, and the first axis lies over one point. Chapter 11 studies the condition of flatness, which forbids such jumps.
:::

::: pitfall pit:aff-fibre-nilpotent (A reduced ring can have a fibre with nilpotents)
The ring $\mathbb{Z}[i]$ is an integral domain, and the ring of its fibre over $2$ is $\mathbb{F}_2[\varepsilon]$. If you compute the fibre as a set, you find one point over $2$ and one point over $3$, and you do not see a difference. The ring shows it: over $3$ the sum @eq:aff-degree is $1 \cdot 2$, and over $2$ it is $2 \cdot 1$. So write down the ring $B \otimes_A \kappa(y)$ first, and find its primes after that.
:::

::: check chk:aff-fibres
1. Find the fibres of $\operatorname{Spec}\mathbb{Z}[\sqrt{2}] \to \operatorname{Spec}\mathbb{Z}$ over $2$, $3$ and $7$, with their rings.
2. Let $k[t] \to k[x, y]/(xy - t)$ be the inclusion. For which $c \in k$ is the ring of the fibre over $t = c$ an integral domain?
3. Find the fibre of $\operatorname{Spec}\mathbb{Z}/12 \to \operatorname{Spec}\mathbb{Z}$ over $2$, $3$, $5$ and over $(0)$. Is $\mathbb{Z}/12$ free over $\mathbb{Z}$?
4. For which ring homomorphisms $A \to B$ are all fibres of $\operatorname{Spec} B \to \operatorname{Spec} A$ empty?
:::
