---
title: Unipotent elements in characteristic 0 and p
---

The opening section showed the matrix $u = 1 + E_{12}$ twice. In characteristic $3$ it has order $3$, and in characteristic $0$ its powers fill the line $\mathbb{G}_a$. This section proves that the same holds for each unipotent element. In characteristic $0$ it lies on a copy of $\mathbb{G}_a$, and in characteristic $p$ it has finite order, a power of $p$.

## Exponential and logarithm

In this part $\operatorname{char} k = 0$, so $\mathbb{Q} \subseteq k$. In the ring $\mathbb{Q}[[x]]$ of formal power series put

$$E(x) = \sum_{m \ge 0} \frac{x^m}{m!}, \qquad L(x) = \sum_{m \ge 1} \frac{(-1)^{m+1}x^m}{m}.$$

These series satisfy

$$E(L(x)) = 1 + x, \qquad L(E(x) - 1) = x.$$ {#eq:jdgr-exp-log}

For the proof, let $D$ be the formal derivative. It obeys the chain rule for the substitution of a series without a constant term. We have $DL = (1 + x)^{-1}$ and $DE = E$. For $F = E(L(x))$ we get $DF = F \cdot (1 + x)^{-1}$, so $D\big((1 + x)^{-1}F\big) = 0$. In characteristic $0$ a series with the derivative $0$ is a constant, so $(1 + x)^{-1}F = F(0) = 1$. For $H = L(E(x) - 1)$ we get $DH = E^{-1} \cdot E = 1$ and $H(0) = 0$, so $H = x$.

Let $N$ be a nilpotent $n \times n$ matrix over $k$, with $N^n = 0$. Then $f \mapsto f(N)$ is a ring homomorphism $\mathbb{Q}[[x]] \to k[N]$: only the terms of degree less than $n$ count, and for polynomials it is the usual substitution. If $g$ has no constant term, then $g(N)$ is nilpotent and $(f \circ g)(N) = f(g(N))$, since both sides depend only on $f$ and $g$ modulo $x^n$. So for a nilpotent $N$ and a unipotent $u$ we can define

$$\exp N = E(N), \qquad \log u = L(u - 1).$$

Both are finite sums. The matrix $\exp N$ is unipotent and $\log u$ is nilpotent, and by @eq:jdgr-exp-log we have $\exp(\log u) = u$ and $\log(\exp N) = N$. For $s, t \in k$ the binomial formula gives

$$\exp(sN)\exp(tN) = \sum_{a, b \ge 0} \frac{s^at^b}{a!\,b!}N^{a + b} = \sum_{m \ge 0} \frac{(s + t)^m}{m!}N^m = \exp((s + t)N).$$

::: proposition prop:jdgr-char-zero-unipotent (Unipotent elements in characteristic 0) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $\operatorname{char} k = 0$, let $G$ be an algebraic group, and let $u \in G$ be a unipotent element with $u \neq e$.

1. There is exactly one homomorphism $\varphi_u \colon \mathbb{G}_a \to G$ with $\varphi_u(1) = u$. It is an isomorphism of $\mathbb{G}_a$ onto a closed subgroup of $G$.
2. The image $\varphi_u(\mathbb{G}_a)$ is the closure of the set $\{u^m : m \in \mathbb{Z}\}$. In particular, $u$ has infinite order.
3. Each unipotent group is connected.
:::

::: proof
By @prop:lnag-embedding we can take $G$ to be a closed subgroup of $\mathrm{GL}_n$. Then $u$ is a unipotent matrix, by @thm:jdgr-jordan, part 3. Put $N = \log u$. Then $N \neq 0$, since $u = \exp N$ and $u \neq 1$.

*The homomorphism.* Define $\varphi(t) = \exp(tN) = \sum_{m < n} t^mN^m/m!$. Its entries are polynomials in $t$, so $\varphi \colon \mathbb{G}_a \to \mathrm{GL}_n$ is a morphism. It is a homomorphism by the formula above, and $\varphi(m) = \exp(N)^m = u^m$ for $m \in \mathbb{Z}$. By @prop:lnag-image, $\varphi(\mathbb{G}_a)$ is closed in $\mathrm{GL}_n$.

*The image lies in $G$.* The set $\mathbb{Z}$ is infinite, and the closed subsets of the line other than the line are finite. So $\mathbb{Z}$ is dense in $\mathbb{G}_a$. The map $\varphi$ is continuous, so

$$\varphi(\mathbb{G}_a) = \varphi\big(\overline{\mathbb{Z}}\big) \subseteq \overline{\varphi(\mathbb{Z})} \subseteq G,$$

since $G$ is closed and contains all $u^m$. The set $\varphi(\mathbb{G}_a)$ is closed and contains $\varphi(\mathbb{Z})$, so it equals $\overline{\varphi(\mathbb{Z})}$. This proves part 2, except for the infinite order.

*An isomorphism.* If $\varphi(t) = 1$, then $tN = \log(\exp(tN)) = \log 1 = 0$, so $t = 0$. Hence $\varphi$ is injective, and $u$ has infinite order. Choose an entry with $N_{ij} \neq 0$. The map $\psi(x) = L(x - 1)_{ij}/N_{ij}$, with $L$ cut off at the degree $n - 1$, is a polynomial in the entries of $x$, so it is a morphism $\mathrm{GL}_n \to k$. It satisfies $\psi(\varphi(t)) = (tN)_{ij}/N_{ij} = t$. So $\psi$ restricted to $\varphi(\mathbb{G}_a)$ is the inverse of $\varphi$, and $\varphi$ is an isomorphism onto its image.

*Uniqueness.* Let $\varphi'$ be a second homomorphism with $\varphi'(1) = u$. Then $\varphi'(m) = u^m = \varphi(m)$ for all $m \in \mathbb{Z}$. The set of the points where two morphisms to an affine variety agree is closed. It contains the dense set $\mathbb{Z}$, so $\varphi' = \varphi$.

*Part 3.* Let $G$ be unipotent and $u \in G$ with $u \neq e$. The set $\varphi_u(\mathbb{G}_a)$ is irreducible and contains $e$. An irreducible subset lies in an irreducible component, and by @thm:lnag-identity-component the only component that contains $e$ is $G^\circ$. So $u \in G^\circ$, and $G = G^\circ$.
:::

Milne proves more: for a unipotent group $U$ in characteristic $0$, the map $\exp$ is an isomorphism of varieties from $\operatorname{Lie}(U)$ onto $U$, and an isomorphism of algebraic groups when $U$ is commutative [@milne2015a, Proposition 15.31]. @exr:jdgr-log-unipotent asks for a part of this.

::: example ex:jdgr-u3-log (A closed subgroup of $U_3$)
Let $\operatorname{char} k = 0$ and $u = 1 + aE_{12} + bE_{23} + cE_{13}$. Put $N_0 = u - 1$. Then $N_0^2 = abE_{13}$ and $N_0^3 = 0$, so

$$N = \log u = N_0 - \tfrac{1}{2}N_0^2 = aE_{12} + bE_{23} + \big(c - \tfrac{1}{2}ab\big)E_{13}.$$

Again $N^2 = abE_{13}$ and $N^3 = 0$. So

$$\varphi_u(t) = 1 + tN + \tfrac{1}{2}t^2N^2 = 1 + taE_{12} + tbE_{23} + \big(t(c - \tfrac{1}{2}ab) + \tfrac{1}{2}t^2ab\big)E_{13}.$$

At $t = 1$ the $(1, 3)$ entry is $c$, as it must be. For $a = b = c = 1$ the $(1, 3)$ entry of $\varphi_u(t)$ is $\frac{1}{2}t + \frac{1}{2}t^2$, and the power $u^m$ has the $(1, 3)$ entry $\frac{1}{2}m(m + 1)$ (@fig:jdgr-exp). When $ab \neq 0$ the curve is not a line in $U_3 \cong k^3$, but it is still a closed subgroup isomorphic to $\mathbb{G}_a$.
:::

::: figure fig:jdgr-exp {fig=a11-jdgr-exp width=0.6}
The closed subgroup $\varphi_u(\mathbb{G}_a)$ of @ex:jdgr-u3-log for $a = b = c = 1$, drawn by the entries $x_{12} = t$ and $x_{13} = \frac{1}{2}t + \frac{1}{2}t^2$ (the entry $x_{23}$ equals $x_{12}$). The dots are the powers $u^m$ for $m = -2, \dots, 2$. In characteristic $0$ the powers $u^m$ for all $m \in \mathbb{Z}$ are dense in the curve.
:::

## Characteristic $p$

::: proposition prop:jdgr-char-p-unipotent (Unipotent elements in characteristic $p$) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $\operatorname{char} k = p > 0$, and let $G$ be an algebraic group.

1. An element $g \in G$ is unipotent exactly when $g^{p^r} = e$ for some $r \ge 0$. If $G \subseteq \mathrm{GL}_n$ is closed and $g$ is unipotent, then $g^{p^r} = e$ for each $r$ with $p^r \ge n$.
2. Let $\varphi \colon \mathbb{G}_a \to G$ be a homomorphism. Then $\varphi(t)^p = e$ for all $t \in k$. So a unipotent element $u$ with $u^p \neq e$ is not in the image of a homomorphism from $\mathbb{G}_a$.
3. Let $q$ be a power of $p$ and $n \ge 2$. Then $U_n(\mathbb{F}_q)$ is a finite closed subgroup of $\mathrm{GL}_n$ with $q^{n(n-1)/2}$ elements. It is a unipotent group, and it is not connected.
:::

::: proof
*Part 1.* As before we can take $G \subseteq \mathrm{GL}_n$ closed. For $0 < i < p$ the integer $\binom{p}{i}$ is a multiple of $p$, so it is $0$ in $k$. Hence $(x + y)^p = x^p + y^p$ for commuting matrices $x$ and $y$, and by induction $(x + y)^{p^r} = x^{p^r} + y^{p^r}$. Let $g = 1 + N$ be unipotent, with $N^n = 0$. Then $g^{p^r} = 1 + N^{p^r} = 1$ when $p^r \ge n$. Conversely, if $g^{p^r} = 1$, then $(g - 1)^{p^r} = g^{p^r} - 1 = 0$, so $g - 1$ is nilpotent.

*Part 2.* In $k$ we have $pt = 0$, so $\varphi(t)^p = \varphi(pt) = \varphi(0) = e$.

*Part 3.* The field $k$ is algebraically closed, so it contains the roots of $x^q - x$, which form the field $\mathbb{F}_q$. The unitriangular matrices with entries in $\mathbb{F}_q$ form a subgroup (@prop:syl-unitriangular). Each of the $n(n - 1)/2$ entries above the diagonal takes $q$ values, so the group has $q^{n(n-1)/2}$ elements. A finite subset of $\mathrm{GL}_n$ is closed. Its elements are unipotent matrices, so it is a unipotent group by @thm:jdgr-jordan, part 3. Its irreducible components are its points, and it has more than one point, so it is not connected.
:::

So part 3 of @prop:jdgr-char-zero-unipotent fails in characteristic $p$. Even $\mathbb{G}_a$ has finite closed subgroups in characteristic $p$, for instance the zero set $\mathbb{F}_p$ of $t^p - t$. This polynomial satisfies $(s + t)^p - (s + t) = (s^p - s) + (t^p - t)$, so its zero set is a subgroup.

::: example ex:jdgr-order-four (An element of order $4$)
Let $\operatorname{char} k = 2$ and $u = 1 + E_{12} + E_{23}$ in $\mathrm{GL}_3$. Put $N = E_{12} + E_{23}$, so $N^2 = E_{13}$ and $N^3 = 0$. Then $u^2 = 1 + N^2 = 1 + E_{13} \neq 1$, and $u^4 = 1 + N^4 = 1$. So $u$ has order $4$. By @prop:jdgr-char-p-unipotent, part 2, it is not in the image of a homomorphism $\mathbb{G}_a \to \mathrm{GL}_3$. For $\operatorname{char} k \neq 2$ the map $t \mapsto 1 + tE_{12} + tE_{23} + \frac{1}{2}(t^2 - t)E_{13}$ is such a homomorphism $\mathbb{G}_a \to \mathrm{GL}_3$, with the value $u$ at $t = 1$. (The map $t \mapsto 1 + tE_{12} + tE_{23} + \frac{1}{2}t^2E_{13}$ of the opening section has the value $1 + E_{12} + E_{23} + \frac{1}{2}E_{13}$ at $t = 1$.) Its formula has the factor $\frac{1}{2}$, which does not exist in characteristic $2$.
:::

::: check chk:jdgr-characteristic
1. Let $\operatorname{char} k = 0$ and $u = 1 + 2E_{12}$. Find $\log u$ and the homomorphism $\varphi_u$.
2. Let $\operatorname{char} k = 3$. Find the order of $u = 1 + E_{12} + E_{23} + E_{34}$ in $\mathrm{GL}_4$.
3. Let $\operatorname{char} k = 5$. Show that the set of the matrices $1 + tE_{12}$ with $t \in \mathbb{F}_5$ is a closed subgroup of $\mathrm{GL}_2$ that is not connected.
:::
