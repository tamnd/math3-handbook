---
title: Projective tangent spaces and Bertini's theorem
---

## The tangent space in projective space

Let $X \subseteq \mathbb{P}^n$ be a projective variety and $p = [a]$ a point of $X$, with $a \in k^{n + 1}$. We could pass to a standard affine piece $U_i \cong \mathbb{A}^n$, which we also call a *chart*. But the homogeneous coordinates give a formula that does not depend on the chart.

::: definition def:tspc-projective (Projective tangent space)
The **projective tangent space** of $X$ at $p = [a]$ is the linear subspace
$$ \mathbb{T}_pX = \Big\{ [v] \in \mathbb{P}^n : \sum_{j = 0}^n \frac{\partial F}{\partial x_j}(a) \, v_j = 0 \text{ for all forms } F \in I(X) \Big\} . $$
:::

::: lean def:tspc-projective
:::

Another vector $a$ for $p$ multiplies each equation by a constant. As before, forms that generate $I(X)$ are enough. The point $p$ lies in $\mathbb{T}_pX$ by the identity of Euler: a form $F$ of degree $d$ satisfies
$$ \sum_{j = 0}^n x_j \frac{\partial F}{\partial x_j} = d \cdot F . $$ {#eq:tspc-euler}
For a monomial the left side counts its variables, and there are $d$ of them.

::: lemma lem:tspc-chart (The tangent space in a chart) {lean="none: Mathlib has no projective closure of an affine subspace, so the comparison of the projective and affine tangent spaces has no statement there"}
Let $p \in X \cap U_0$. Then $\mathbb{T}_pX$ is the projective closure of the affine space $p + T_p(X \cap U_0)$ in $U_0 = \mathbb{A}^n$. In particular $\dim \mathbb{T}_pX = \dim T_pX$.
:::

::: proof
Let $a = (1, a_1, \dots, a_n)$. The ideal of $X \cap U_0$ consists of the polynomials $f(x_1, \dots, x_n) = F(1, x_1, \dots, x_n)$ for the forms $F \in I(X)$. Indeed, such an $f$ vanishes on $X \cap U_0$. Conversely, if $f$ vanishes there, then $x_0f^{\mathrm{h}}$ vanishes on $X$. For $j \ge 1$ we have $\partial f/\partial x_j(a_1, \dots, a_n) = \partial F/\partial x_j(a)$. By @eq:tspc-euler and $F(a) = 0$, we get $\partial F/\partial x_0(a) = -\sum_{j \ge 1} a_j \, \partial F/\partial x_j(a)$. So the equation of $F$ in @def:tspc-projective is
$$ \sum_{j = 1}^n \frac{\partial f}{\partial x_j}(a_1, \dots, a_n) \, (v_j - a_jv_0) = 0 . $$
For $v_0 = 1$ these are the equations of $p + T_p(X \cap U_0)$. The equations define a linear subspace of $\mathbb{P}^n$ that contains $p \in U_0$, so it is the closure of its part in $U_0$.
:::

So $X$ is smooth at $p$ exactly when $\dim \mathbb{T}_pX = \dim_p X$, and we can test this with homogeneous coordinates. For one equation this gives the following. We call a form $F$ of degree $d \ge 1$ in $x_0, \dots, x_n$ a *smooth form* if $F$ and all its partial derivatives have no common zero in $\mathbb{P}^n$. Otherwise it is a *singular form*.

::: proposition prop:tspc-smooth-form (Smooth forms) {lean="none: Mathlib has no Jacobian criterion for hypersurfaces and no smooth hypersurfaces in P^n, so this criterion has no statement there"}
Let $n \ge 1$, and let $F$ be a form of degree $d \ge 1$. Then $F$ is a smooth form exactly when $F$ has no multiple factor and the hypersurface $V(F)$ is a smooth variety. For a smooth form, $I(V(F)) = (F)$, and $V(F)$ has pure dimension $n - 1$.
:::

::: proof
If $F = G^2H$ with $\deg G \ge 1$, then $F$ and its derivatives vanish on $V(G)$, which is not empty. So a smooth form has no multiple factor. Now let $F$ have no multiple factor. Then $V(F)$ is not empty and has pure dimension $n - 1$ (@thm:vdim-hypersurface). By @thm:pvar-nullstellensatz the ideal $I(V(F))$ is the radical of $(F)$. By unique factorization in $k[x_0, \dots, x_n]$ this is $(F)$. So $\mathbb{T}_pV(F)$ is given by one equation, and its dimension is $n - 1$ exactly when some $\partial F/\partial x_j$ is not $0$ at $p$.
:::

::: example ex:tspc-fermat (The Fermat cubic surface)
Let $F = x^3 + y^3 + z^3 + w^3$. The derivatives are $3x^2, 3y^2, 3z^2, 3w^2$. If $\operatorname{char} k \ne 3$, they have no common zero in $\mathbb{P}^3$. So $F$ is a smooth form and $V(F)$ is a smooth surface. If $\operatorname{char} k = 3$, then $F = (x + y + z + w)^3$. The form is singular at each point of $V(F)$. The set $V(F)$ is then a plane. So the Fermat cubic is smooth exactly when the characteristic is not $3$.
:::

If $d$ is not $0$ in $k$, then a common zero of the derivatives is also a zero of $F$ (@exr:tspc-euler). Otherwise this can fail.

::: pitfall pit:tspc-euler (Euler's identity in characteristic p)
Let $\operatorname{char} k = 2$ and $F = x^2 + yz$ in $\mathbb{P}^2$. The partial derivatives are $0$, $z$ and $y$. They have the common zero $[1 : 0 : 0]$. But $F = 1$ there, so the point is not on the conic, and $F$ is a smooth form. If the characteristic divides the degree, always test $F = 0$ too.
:::

## General hyperplane sections

A general plane cuts a smooth quadric surface in $\mathbb{P}^3$ in a smooth conic. Only the tangent planes are bad: they cut it in two lines (@fig:tspc-bertini). The bad planes form a family of dimension $2$, one for each point, and the family of all planes has dimension $3$.

A hyperplane $c_0x_0 + \dots + c_nx_n = 0$ of $\mathbb{P}^n$ is a point $[c_0 : \dots : c_n]$ of the *dual projective space* $\check{\mathbb{P}}^n$, another copy of $\mathbb{P}^n$. We say that a *general* hyperplane has a property if there is a nonempty open subset of $\check{\mathbb{P}}^n$ in which all hyperplanes have it.

::: figure fig:tspc-bertini {fig=g7-tspc-bertini width=0.95}
Plane sections of the quadric $x^2 + y^2 - z^2 = 1$. Left: a general plane cuts it in a smooth conic. Right: the tangent plane at $p$ cuts it in two lines that cross at $p$.
:::

::: theorem thm:tspc-bertini (Bertini's theorem) {lean="none: Mathlib has no theorem on the dimension of fibres and no incidence varieties of hyperplanes, which Bertini's theorem needs"}
Let $X \subseteq \mathbb{P}^n$ be a smooth irreducible projective variety of dimension $r \ge 1$. There is a nonempty open set $U \subseteq \check{\mathbb{P}}^n$ such that for every hyperplane $H \in U$ the variety $X \cap H$ is nonempty and smooth, of pure dimension $r - 1$.
:::

**Bertini's theorem** holds in every characteristic. The proof counts pairs of a point and a bad hyperplane.

::: proof
Let $Z = \{ (p, H) \in X \times \check{\mathbb{P}}^n : \mathbb{T}_pX \subseteq H \}$.

*The set $Z$ is closed.* Let $F_1, \dots, F_m$ be forms that generate $I(X)$, and $J(a)$ the matrix of their partial derivatives at $p = [a]$. Its rank is $n - r$, since $X$ is smooth. The hyperplane with the coefficient vector $c$ contains $\mathbb{T}_pX$ exactly when $c$ is a combination of the rows of $J(a)$. This says that the matrix $J(a)$ with the additional row $c$ has rank at most $n - r$. So all minors of size $n - r + 1$ vanish, and these are polynomials that are homogeneous in $a$ and in $c$. By @prop:mrat-product they define a closed subset of $X \times \check{\mathbb{P}}^n$.

*Its dimension.* The fibre of $Z \to X$ over $p$ consists of the $c \ne 0$ in the row space of $J(a)$. It is a linear space of dimension $n - r - 1$. If $r = n$, it is empty. Let $Z'$ be a component of $Z$. By @thm:vdim-fibres, for the map from $Z'$ to the closure of its image in $X$, we have $\dim Z' \le r + (n - r - 1) = n - 1$. So $\dim Z \le n - 1$.

*The bad hyperplanes.* The image of $Z$ in $\check{\mathbb{P}}^n$ is closed (@cor:mrat-image), and its dimension is at most $n - 1$. So its complement $U$ is open and not empty.

*The good hyperplanes.* Let $H \in U$. Then $X \not\subseteq H$, since otherwise $\mathbb{T}_pX \subseteq H$ for every $p \in X$. By @thm:vdim-hypersurface, $X \cap H$ is not empty and has pure dimension $r - 1$. Let $p \in X \cap H$. The space $\mathbb{T}_pX$ is not contained in $H = \mathbb{T}_pH$. In a chart this says that $T_pX$ is not contained in the hyperplane $T_pH$ of $T_p\mathbb{P}^n$. So their sum is $T_p\mathbb{P}^n$, and $X$ and $H$ meet transversally at $p$. By @prop:tspc-transversal $p$ is a smooth point of $X \cap H$.
:::

If $X$ is a point, a general hyperplane does not meet it, so we assume $r \ge 1$. If $X$ lies in a hyperplane $H_0$, then $H_0$ is one of the bad hyperplanes. The theorem does not say that $X \cap H$ is irreducible. A general line meets a smooth conic in two points, and these are a smooth variety of dimension $0$. For $r \ge 2$ the section is again irreducible [@hartshorne1977], but we do not use this.

Forms of degree $d$ on $X$ are linear forms after the Veronese embedding (@prop:mrat-veronese). So the theorem also holds for sections with a general hypersurface of degree $d$.

## General hypersurfaces

The forms of degree $d$ in $x_0, \dots, x_n$, up to constant factors, are the points of a projective space $\mathbb{P}^N$ with $N = \binom{n + d}{d} - 1$. How many of them are singular?

::: proposition prop:tspc-general-hypersurface (Smooth forms are general) {lean="none: Mathlib has no discriminant of forms of degree d and no incidence variety of singular forms, so this statement is not there"}
Let $n \ge 1$ and $d \ge 1$. The smooth forms are a nonempty open subset of $\mathbb{P}^N$. If $d \ge 2$, the singular forms are an irreducible closed subset of dimension $N - 1$, and they are the zero set of one polynomial in the coefficients.
:::

::: proof
For $d = 1$ all forms are smooth. Let $d \ge 2$, and let $\Sigma \subseteq \mathbb{P}^n \times \mathbb{P}^N$ be the set of the pairs $(p, F)$ such that $F$ and all its derivatives vanish at $p$. It is closed. Consider the fibre over $p = [1 : 0 : \dots : 0]$. The value at $p$ is the coefficient of $x_0^d$ in $F$, and for $i \ge 1$ the value of $\partial F/\partial x_i$ is the coefficient of $x_0^{d - 1}x_i$. The value of $\partial F/\partial x_0$ is $d$ times the first number. So the fibre is given by the vanishing of $n + 1$ coefficients. It is a linear space of dimension $N - n - 1 \ge 0$, in every characteristic. A linear change of coordinates takes each point to each other point and keeps the condition. So all fibres are irreducible of this dimension. By @thm:vdim-irreducible $\Sigma$ is irreducible, and $\dim \Sigma = n + N - n - 1 = N - 1$.

The set $D \subseteq \mathbb{P}^N$ of the singular forms is the image of $\Sigma$. So it is closed and irreducible, and $\dim D \le N - 1$. Hence smooth forms exist, for every $n \ge 1$ and $d \ge 1$.

*The dimension of $D$.* We look for a form with exactly one singular point. Let $G$ be a smooth form of degree $d$ in the variables $x_1, \dots, x_n$, and put $F = G$ as a form in $x_0, \dots, x_n$. For $n = 1$ we take $G = x_1^d$. If $F$ is singular at $[v_0 : v_1 : \dots : v_n]$, then $G$ and its derivatives vanish at $(v_1, \dots, v_n)$. So this vector is $0$, and the point is $[1 : 0 : \dots : 0]$. Hence the fibre of $\Sigma \to D$ over $F$ is one point. By part 1 of @thm:vdim-fibres its dimension is at least $\dim \Sigma - \dim D$. So $\dim D = N - 1$. By @exr:vdim-codimension-one the closed set $D$ is the zero set of one form on $\mathbb{P}^N$.
:::

For $n = 1$ and $d = 2$ the form is $ax^2 + bxy + cy^2$. It is singular exactly when it is a square, and the equation of $D$ is $b^2 - 4ac = 0$. In characteristic $2$ this is $b^2 = 0$, so $D$ is the line $b = 0$ in $\mathbb{P}^2$, still of dimension $N - 1 = 1$. In general the polynomial of $D$ is called the *discriminant*. A program can look for singular points with coordinates in a finite field.

::: algorithm alg:tspc-singular (Singular points over a finite field)
*Input:* a form $F$ in $n + 1$ variables over $\mathbb{F}_p$, given by its terms. *Output:* the singular points of the form with coordinates in $\mathbb{F}_p$.

1. Go through the points of $\mathbb{P}^n(\mathbb{F}_p)$, each with first nonzero coordinate $1$.
2. Keep the point if $F$ and all its partial derivatives vanish there.
:::

`Points(n, p)` lists the points, and `Partial(f, i)` is the derivative by $x_i$.

```go file=examples/G7/tangent/tangent.go region=singular
var sing [][]int
for _, a := range Points(n, p) {
    ok := Eval(f, a, p) == 0
    for i := range a {
        ok = ok && Eval(Partial(f, i), a, p) == 0
    }
    if ok {
        sing = append(sing, a)
    }
}
return sing
```

For the Fermat cubic surface the program finds no singular point over $\mathbb{F}_2$, $\mathbb{F}_5$ and $\mathbb{F}_7$, and all $13$ points of the plane $x + y + z + w = 0$ over $\mathbb{F}_3$. An empty answer is not a proof of smoothness. A singular point can have its coordinates in a larger field, as in @exr:tspc-cubic-count.

::: check chk:tspc-bertini
1. Let $X = V(xz - y^2) \subseteq \mathbb{P}^2$. Find $\mathbb{T}_pX$ at $p = [1 : 1 : 1]$, and all lines $H$ for which $X \cap H$ is one point, in characteristic $\ne 2$.
2. For which $d$ and which characteristics is $x^d + y^d + z^d$ a smooth form?
3. Let $X \subseteq \mathbb{P}^3$ be the quadric cone $xz = y^2$. Show that a general plane section is smooth, although $X$ is singular. Why does the proof of @thm:tspc-bertini not apply?
:::
