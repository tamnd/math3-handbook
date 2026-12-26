---
title: Rational varieties
---

The points of $\mathbb{P}^n$ are easy to list. If a variety is birational to $\mathbb{P}^n$, then almost all its points can be listed by $n$ free parameters, as for the circle.

::: definition def:mrat-rational-variety (Rational variety) {lean="none: Mathlib has no birational equivalence of quasi-projective varieties, so rational varieties have no statement there"}
An irreducible quasi-projective variety $X$ is a **rational variety** if it is birational to $\mathbb{P}^n$ for some $n \ge 0$. By @cor:mrat-birational this means that $k(X)$ is a purely transcendental extension $k(t_1, \dots, t_n)$ of $k$.
:::

## Quadrics

The lines through one point of a circle find all other points. For a quadric in space we do the same (@fig:mrat-projection).

::: proposition prop:mrat-quadric (Irreducible quadrics are rational) {lean="none: Mathlib has no birational equivalence of quasi-projective varieties, so the rationality of a quadric has no statement there"}
Let $\operatorname{char} k \ne 2$, and let $X \subseteq \mathbb{P}^n$ be a quadric of rank $r \ge 3$. Then $X$ is irreducible, and it is birational to $\mathbb{P}^{n - 1}$.
:::

::: proof
By @thm:pvar-quadrics the form of $X$ is not a product of linear forms, because $r \ge 3$. So it is irreducible, it generates the prime ideal $I(X)$, and $X$ is irreducible (@exr:pvar-irreducible-cone). By @thm:pvar-quadrics we may assume that $X$ is the zero set of
$$ Q = x_0x_1 + g(x_2, \dots, x_n) , \qquad g \ne 0 , $$ {#eq:mrat-quadric}
because a sum of two squares is a product $x_0x_1$ in suitable coordinates. The form $g$ has the rank $r - 2 \ge 1$. The quadric contains the point $p = [1 : 0 : \dots : 0]$. Projection from $p$ and its inverse are
$$ \begin{aligned} \pi &: X \dashrightarrow \mathbb{P}^{n - 1} , & [x_0 : x_1 : \dots : x_n] &\mapsto [x_1 : \dots : x_n] , \\ \rho &: \mathbb{P}^{n - 1} \dashrightarrow X , & [u_1 : \dots : u_n] &\mapsto [-g(u_2, \dots, u_n) : u_1^2 : u_1u_2 : \dots : u_1u_n] . \end{aligned} $$ {#eq:mrat-projection}
The point $\rho([u])$ lies on $X$, since $-g(u) \cdot u_1^2 + g(u_1u_2, \dots, u_1u_n) = 0$. On the open set $u_1 \ne 0$ we have $\pi \circ \rho = \mathrm{id}$. On the open set $x_1 \ne 0$ of $X$ we have $-g(x_2, \dots, x_n) = x_0x_1$. So $\rho(\pi([x])) = [x_0x_1 : x_1^2 : x_1x_2 : \dots : x_1x_n] = [x]$. Both open sets are nonempty, so the two maps are isomorphisms between them.
:::

The proof includes the singular quadrics. If $r \le n$, then $X$ is a cone, and $p$ is a point outside its vertex. A quadric of rank $1$ is a hyperplane counted twice, and one of rank $2$ is a union of two hyperplanes.

::: figure fig:mrat-projection {fig=g7-mrat-projection width=0.62}
A sphere projected from its highest point $p$ to a plane. The line through $p$ and a point $u$ of the plane meets the sphere in one more point $\rho(u)$. Lines through $p$ that touch the sphere are parallel to the plane, so they give no point of the picture.
:::

What happens outside the open sets? For the quadric $xw = yz$ in $\mathbb{P}^3$ and the point $p = [1 : 0 : 0 : 0]$ the maps are
$$ \pi([x : y : z : w]) = [y : z : w] , \qquad \rho([u : v : w]) = [uv : uw : vw : w^2] . $$ {#eq:mrat-segre-plane}
The two lines $y = w = 0$ and $z = w = 0$ of the quadric pass through $p$. The map $\pi$ sends all points of the first line except $p$ to $[0 : 1 : 0]$, and those of the second to $[1 : 0 : 0]$. At these two points $\rho$ is not defined, because its four forms have no common factor and are all $0$ there (@exr:mrat-pgln). In the same way $\pi$ is not defined at $p$, since it has different constant values on the two lines. All other points of the line $w = 0$ in the plane go to $p$. So a birational map can shrink curves to points, and its inverse does this with other curves.

The general procedure for a quadric starts with a point $p$ and uses the lines through it. Let $B(p, v) = Q(p + v) - Q(p) - Q(v)$. If $Q(p) = 0$, then $Q(\lambda p + v) = \lambda B(p, v) + Q(v)$. So the second point on the line through $p$ and $v$ is
$$ B(p, v)\,v - Q(v)\,p . $$ {#eq:mrat-second-point}
If $B(p, v) = 0$ and $Q(v) \ne 0$, the line touches the quadric at $p$, and the formula gives $p$ again.

::: algorithm alg:mrat-param (A quadric from one of its points)
Input: a form $Q$ of degree $2$ with coefficients in $\mathbb{Z}$ or $\mathbb{F}_m$ with $m$ prime, a point $p$ with $Q(p) = 0$, and a vector $v$ that is not a multiple of $p$. Output: the second point of the quadric on the line through $p$ and $v$.

1. Compute $Q(v)$ and $B(p, v) = Q(p + v) - Q(v)$.
2. Compute $B(p, v)\,v - Q(v)\,p$. If this is $0$, the whole line lies on the quadric, and there is no answer.
3. Divide by the greatest common divisor of the entries, or over $\mathbb{F}_m$ by the first entry that is not $0$.
:::

```go file=examples/G7/maps/maps.go region=second
b := make([]int, len(p))
for i := range p {
    b[i] = p[i] + v[i]
}
qv := q.At(v)
bpv := q.At(b) - qv // Q(p) = 0
for i := range p {
    b[i] = bpv*v[i] - qv*p[i]
}
return normal(b, m)
```

For the circle $x^2 + y^2 - z^2$, the point $p = (-1, 0, 1)$ and $v = (2, 1, 0)$ the function returns $(3, 4, 5)$ up to sign, and $v = (3, 2, 0)$ gives $(5, 12, 13)$. @exr:mrat-quadric-f7 uses the algorithm over $\mathbb{F}_7$.

## The quadratic Cremona transformation

::: proposition prop:mrat-cremona (Quadratic Cremona transformation) {lean="none: this library has only the identity of the coordinate vectors, not the rational map and its domain"}
The rational map
$$ \kappa : \mathbb{P}^2 \dashrightarrow \mathbb{P}^2 , \qquad \kappa([x : y : z]) = [yz : xz : xy] $$ {#eq:mrat-cremona}
satisfies $\kappa \circ \kappa = \mathrm{id}$, so it is birational. Its domain is $\mathbb{P}^2$ without the three points $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[0 : 0 : 1]$.
:::

::: proof
If $xyz \ne 0$, then $\kappa([x : y : z]) = [\tfrac1x : \tfrac1y : \tfrac1z]$. So $\kappa$ is its own inverse on this set. The forms $yz, xz, xy$ have only the three corners as common zeros, so $\kappa$ is defined at all other points.

Suppose that $\kappa$ is defined at $[0 : 0 : 1]$. Near this point it is given by three forms $F_0, F_1, F_2$ of one degree, not all $0$ at the point. Both formulas give the same map, so $F_0 \cdot xz = F_1 \cdot yz$ and $F_0 \cdot xy = F_2 \cdot yz$ as forms. Hence $xF_0 = yF_1$ and $xF_0 = zF_2$. So $F_0$ is divisible by $y$ and by $z$, $F_1$ by $x$, and $F_2$ by $x$. All three are $0$ at $[0 : 0 : 1]$, a contradiction. The other corners follow by symmetry.
:::

The map $\kappa$ is the **quadratic Cremona transformation**. It sends each side of the triangle $xyz = 0$, without its corners, to the opposite corner. A line $ax + by + cz = 0$ with $abc \ne 0$ goes to the conic $ayz + bxz + cxy = 0$ through the three corners (@fig:mrat-cremona). For a line through a corner this conic splits, and only a part of it is the image (@exr:mrat-cremona-line).

::: figure fig:mrat-cremona {fig=g7-mrat-cremona width=0.95}
Left, three lines, none through a corner of the triangle $xyz = 0$. Right, their images under $\kappa$, three conics through the three corners. Each conic has the colour of its line. Two lines meet in one point, and their images meet in the image of that point and in the corners.
:::

A composition of maps given by forms usually has a common factor. For $\kappa \circ \kappa$ the substitution gives $[x^2yz : xy^2z : xyz^2]$, with the common factor $xyz$. While the factor is there, the formula hides a part of the domain.

::: algorithm alg:mrat-compose (Composition of rational maps)
Input: forms $F_0, \dots, F_m$ of one degree in $n + 1$ variables, and forms $G_0, \dots, G_l$ of one degree in $m + 1$ variables. Output: forms without a common factor that give $G \circ F$, or the answer that all $G_i(F_0, \dots, F_m)$ are $0$.

1. Substitute: $H_i = G_i(F_0, \dots, F_m)$. If all $H_i$ are $0$, stop.
2. Compute the greatest common divisor $D$ of all $H_i$. Return $H_0/D, \dots, H_l/D$.
:::

```go file=examples/G7/maps/maps.go region=compose
h := make(Map, len(g))
var d Poly
for i := range g {
    h[i] = g[i].Subst(f)
    d = Gcd(d, h[i])
}
if d.IsZero() {
    return nil, false // the image of f lies where g is not defined
}
for i := range h {
    h[i], _ = h[i].Div(d)
}
return h, true
```

For $\mathbb{P}^n$ the answer decides the domain: since $S$ has unique factorization, the domain of the map is the set where the forms without a common factor do not all vanish. The argument is the one that we used for $\kappa$ (@exr:mrat-pgln).

## Curves covered by a line

A variety $X$ is *unirational* if there is a dominant rational map $\mathbb{P}^n \dashrightarrow X$ for some $n$. For $n = 1$ this is no more general than rational.

::: corollary cor:mrat-luroth (Curves with a map from the line) {lean="none: Mathlib has Luroth's theorem only for fields, not for rational maps from P^1 to a variety"}
Let $X$ be an irreducible quasi-projective variety that is not a point. If there is a dominant rational map $\mathbb{P}^1 \dashrightarrow X$, then $X$ is birational to $\mathbb{P}^1$.
:::

::: proof
By @thm:mrat-function-fields there is a homomorphism $k(X) \to k(\mathbb{P}^1) = k(t)$ of $k$-algebras. So $k(X)$ is isomorphic to a field $M$ with $k \subseteq M \subseteq k(t)$. If $M = k$, then all coordinates are constant on an affine open set of $X$, and $X$ is a point. So $M \ne k$, and $M = k(u) \cong k(t)$ by Lüroth's theorem (A5, @thm:aclo-luroth).
:::

## A cubic that is not rational

The nodal cubic $y^2 = x^3 + x^2$ has the parametrization $(t^2 - 1, t^3 - t)$ (@prop:avar-node-points). The curve $y^2 = x^3 - x$ looks similar, but it has none.

::: proposition prop:mrat-cubic-not-rational (A cubic that is not rational) {lean="none: Mathlib has no rational maps to a curve, and the proof needs the four squares lemma for polynomials, which is not there either"}
Let $\operatorname{char} k \ne 2$. The curve $X = V(y^2 - x^3 + x) \subseteq \mathbb{A}^2$ is irreducible, and it is not rational.
:::

The proof is Fermat's descent. It produces smaller solutions of an equation from larger ones, with polynomials in the place of integers. The degree measures the size.

::: lemma lem:mrat-four-squares (Four squares in a pencil) {lean="none: the descent argument with square roots in k[t] and the degrees of p and q is a long proof that Mathlib does not give"}
Let $\operatorname{char} k \ne 2$, and let $p, q \in k[t]$ be coprime. Suppose that $\lambda p + \mu q$ is a square in $k[t]$ for four different points $[\lambda : \mu] \in \mathbb{P}^1$. Then $p$ and $q$ are constant.
:::

::: proof
Suppose that there are such pairs in which $p$ and $q$ are not both constant. Among them choose one for which $m = \max(\deg p, \deg q)$ is as small as possible. We may replace $p$ and $q$ by two independent linear combinations of them. This keeps the hypotheses and the number $m$. After multiplication by constants we may assume that three of the four squares are $p$, $q$ and $p - q$, since every constant is a square in $k$. For the same reason we may write the fourth as $p - c^2q$ with $c \in k$ and $c^2 \ne 0, 1$, up to a constant factor.

Write $p = a^2$ and $q = b^2$. Then $a$ and $b$ are coprime, and
$$ p - q = (a - b)(a + b) , \qquad p - c^2q = (a - cb)(a + cb) $$
are squares. The factors $a - b$ and $a + b$ are coprime, since their sum is $2a$ and their difference is $2b$ up to sign. So each of them is a square. In the same way $a - cb$ and $a + cb$ are squares, because $c \ne 0$. The four combinations $a \pm b$, $a \pm cb$ belong to four different points of $\mathbb{P}^1$, because $c \ne 0$, $c \ne \pm 1$ and $1 \ne -1$. So $a, b$ is a pair of the same kind, and $\max(\deg a, \deg b) = m/2$. This is smaller than $m$ and not $0$, a contradiction.
:::

::: proof (Proof of @prop:mrat-cubic-not-rational)
The polynomial $x^3 - x = x(x - 1)(x + 1)$ is not a square in $k(x)$. So $y^2 - (x^3 - x)$ is irreducible in $k(x)[y]$, and by Gauss's lemma it is irreducible in $k[x, y]$. Hence $X$ is irreducible. No nonzero polynomial in $x$ vanishes on $X$, so $x$ is transcendental over $k$ in $k(X)$, and $k(X)$ is a finite extension of $k(x)$.

Suppose that $X$ is rational. The transcendence degree of $k(X)$ is $1$, so $k(X) \cong k(t)$. The images of $x$ and $y$ are quotients $p/q$ and $r/s$ of polynomials in $k[t]$ in lowest terms, with $r^2/s^2 = (p/q)^3 - p/q$, and $p/q$ is not constant. We multiply by the denominators:
$$ r^2q^3 = s^2\,p\,(p - q)(p + q) . $$ {#eq:mrat-descent}
Since $p$ and $q$ are coprime, $q^3$ is coprime to $p(p - q)(p + q)$. Also $r^2$ is coprime to $s^2$. So $q^3 = cs^2$ and $c\,r^2 = p(p - q)(p + q)$ with a constant $c \ne 0$. In $q^3$ every prime factor has an even exponent, and so it has an even exponent in $q$. Hence $q$ is a square. The factors $p$, $p - q$ and $p + q$ are pairwise coprime, because $\operatorname{char} k \ne 2$. Their product is a square, so each of them is a square. Now $p$, $q$, $p - q$ and $p + q$ are squares, and @lem:mrat-four-squares says that $p$ and $q$ are constant. But $p/q$ is not constant, a contradiction.
:::

::: pitfall pit:mrat-char-two (Characteristic 2)
In characteristic $2$ the curve is $y^2 = x(x + 1)^2$. Then $u = y/(x + 1)$ satisfies $u^2 = x$, so $k(X) = k(u)$, and $X$ is rational.
:::

The closed subsets of $X$ other than $X$ are finite (@prop:avar-plane-closed), so a nonconstant rational map from $\mathbb{P}^1$ to $X$ would be dominant. By @cor:mrat-luroth there is none. For surfaces a similar statement holds, which we do not prove: if $\operatorname{char} k = 0$, then every unirational surface is rational. In dimension $3$ it is false: a smooth cubic hypersurface in $\mathbb{P}^4$ is unirational for $\operatorname{char} k \ne 2$ (@exr:mrat-cubic-threefold), and over $\mathbb{C}$ it is never rational, by a theorem of Clemens and Griffiths [@clemensgriffiths1972].

::: check chk:mrat-rational-varieties
1. Find a birational map from the quadric cone $xz = y^2$ in $\mathbb{P}^3$ (with coordinates $x, y, z, w$) to $\mathbb{P}^2$.
2. Compute $\kappa([1 : 2 : 3])$ and $\kappa([0 : 1 : 1])$.
3. Where does the proof of @prop:mrat-cubic-not-rational fail for $y^2 = x^3 + x^2$?
:::
