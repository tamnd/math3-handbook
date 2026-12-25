---
title: Components
---

The equations $xz = 0$ and $yz = 0$ in $\mathbb{A}^3$ hold when $z = 0$, and also when $x = y = 0$. So $V(xz, yz)$ is a plane together with a line that is perpendicular to it in the real picture (@fig:avar-components). Two equations in space need not give a curve, and one variety can have pieces of different dimensions.

::: figure fig:avar-components {fig=g7-avar-components width=0.62}
The variety $V(xz, yz)$ in space. Its irreducible components are the plane $z = 0$ and the line $x = y = 0$, which meet in the origin.
:::

## The decomposition

Every variety $X$ is a Noetherian topological space (@sec:avar-topology). So A7, @thm:prsp-components applies: $X$ has finitely many irreducible components $X_1, \dots, X_r$, and
$$ X = X_1 \cup \dots \cup X_r . $$ {#eq:avar-components}
They are the maximal irreducible closed subsets of $X$. The same theorem gives a test. If $X$ is written as a finite union of irreducible closed sets and none of them is contained in another, then these sets are the components.

In the dictionary of @thm:avar-dictionary, larger irreducible sets belong to smaller primes. So the components of $X$ are the sets $V(\mathfrak{p})$ for the minimal primes $\mathfrak{p}$ of $k[X]$. A polynomial vanishes on $X$ exactly when it vanishes on each component, so
$$ I(X) = I(X_1) \cap \dots \cap I(X_r) . $$ {#eq:avar-components-ideal}

::: example ex:avar-plane-line (A plane and a line)
Let $X = V(xz, yz)$. A point of $\mathbb{A}^3$ lies on $X$ exactly when $z = 0$ or $x = y = 0$, so $X = V(z) \cup V(x, y)$. The ideals $(z)$ and $(x, y)$ of $k[x, y, z]$ are prime, since the quotients are $k[x, y]$ and $k[z]$. So both sets are irreducible by @thm:avar-dictionary, and neither contains the other. They are the two components of $X$.

The ideal of $X$ is $(z) \cap (x, y)$ by @eq:avar-components-ideal. Let $f = zg$ lie in $(x, y)$. This ideal is prime and does not contain $z$, so $g \in (x, y)$, and $f \in (xz, yz)$. Hence $I(X) = (xz, yz)$, and the two equations we started with generate the whole ideal. In $k[X]$ the product of the nonzero functions $x$ and $z$ is $0$: the first vanishes on the line, and the second on the plane.
:::

## Hypersurfaces

::: definition def:avar-hypersurface (Affine hypersurface)
An **affine hypersurface** in $\mathbb{A}^n$ is a variety $V(f)$ for a polynomial $f \in k[x_1, \dots, x_n]$ that is not constant. For $n = 2$ it is called an affine plane curve, and for $n = 3$ a surface in $\mathbb{A}^3$.
:::

::: lean def:avar-hypersurface
:::

The ring $k[x_1, \dots, x_n]$ is a unique factorization domain (A4, @cor:pring-z-ufd). So $f = c\,f_1^{e_1} \cdots f_r^{e_r}$ with a constant $c \neq 0$, exponents $e_i \geq 1$, and irreducible polynomials $f_i$ of which no two differ by a constant factor.

::: proposition prop:avar-hypersurface (The components of a hypersurface) {lean="none: the components of a hypersurface from the factorization of f need the Nullstellensatz for principal ideals and unique factorization in k[x_1, ..., x_n], which Mathlib does not combine"}
Let $f = c\,f_1^{e_1} \cdots f_r^{e_r}$ as above.

1. The components of $V(f)$ are $V(f_1), \dots, V(f_r)$. They are different from each other, and $I(V(f_i)) = (f_i)$.
2. $I(V(f)) = (f_1f_2 \cdots f_r)$.
3. Two polynomials that are not constant define the same hypersurface exactly when they have the same irreducible factors, up to constants. In particular, an irreducible hypersurface $V(f)$ determines $f$ up to a constant factor and up to an exponent.
:::

::: proof
1. A product is $0$ at a point exactly when a factor is, so $V(f) = V(f_1) \cup \dots \cup V(f_r)$. In a unique factorization domain an irreducible element generates a prime ideal. So $(f_i)$ is prime, hence radical, and @thm:avar-dictionary shows that $V(f_i)$ is irreducible with the ideal $(f_i)$. If $V(f_i) \subseteq V(f_j)$, then $(f_j) \subseteq (f_i)$, so $f_i$ divides $f_j$. As both are irreducible, they differ by a constant factor, and $i = j$. So the $V(f_i)$ are the components.
2. By @eq:avar-components-ideal the ideal is $(f_1) \cap \dots \cap (f_r)$. A polynomial is divisible by every $f_i$ exactly when it is divisible by their product, since the $f_i$ are different irreducible elements.
3. By part 1 the set $V(f)$ determines the ideals $(f_i)$, so it determines the $f_i$ up to constants. Conversely, the $f_i$ determine $V(f)$.
:::

The proposition fails over $\mathbb{R}$: there $x^2 + y^2$ is irreducible, and its zero set is one point (@sec:avar-computing).

For example, $x^4 - y^4 = (x - y)(x + y)(x^2 + y^2)$ defines four lines in $\mathbb{A}^2$ over $\mathbb{C}$, since $x^2 + y^2 = (x + iy)(x - iy)$. In characteristic $2$ we have $x^4 - y^4 = (x - y)^4$, and there is one line.

::: check chk:avar-components
1. Find the components of $V(x^2y^3 - x^2y^2) \subseteq \mathbb{A}^2$, and the ideal of this variety.
2. Find the components of $V(xy - x, \; y^2 - y) \subseteq \mathbb{A}^2$.
3. Let $f$ and $g$ be irreducible polynomials in $k[x, y]$ with $g \notin (f)$. How large can $V(f) \cap V(g)$ be?
:::
