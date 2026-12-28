---
title: Characteristic p and Cartier
---

In this section $k$ is any field of characteristic $p > 0$. As in Chapter 10, a smooth scheme over $k$ is separated and of finite type over $k$.

## The relative Frobenius morphism

On each scheme $X$ over $k$ the map $y \mapsto y^p$ of functions is a homomorphism of rings. With the identity on points it gives a morphism $X \to X$, the absolute Frobenius morphism. It sends a constant $c$ to $c^p$, so it is not a morphism over $k$. We correct this by a change of the target.

::: definition def:dgen-frobenius (The relative Frobenius morphism) {lean="none: Mathlib has the Frobenius map of a ring, and we did not find the relative Frobenius morphism of a scheme"}
Let $X$ be a scheme over $k$. The *twist* $X'$ is the base change of $X$ along the homomorphism $k \to k$, $c \mapsto c^p$. For a function $y$ on an open set $U \subset X$ we write $y'$ for the pullback of $y$ to $U'$. The **relative Frobenius morphism** of $X$ is the morphism $F : X \to X'$ over $k$ with
$$ F^\ast(y') = y^p . $$ {#eq:dgen-frobenius}
:::

For affine $X = \operatorname{Spec} B$ this says $X' = \operatorname{Spec} B'$ with $B' = B \otimes_k k$, where $k$ on the right is an algebra over $k$ by $c \mapsto c^p$. We have $y' = y \otimes 1$ and $(cy)' = c^py'$ for $c \in k$. The map $F^\ast(y \otimes c) = cy^p$ is well defined, because $(ay)^pc = y^p \cdot a^pc$. It is linear over $k$. These maps agree on smaller affine sets, so they glue.

If $X \subset \mathbb{A}^n$ is given by polynomials $g_j(z_1, \dots, z_n)$, then $X' \subset \mathbb{A}^n$ is given by the polynomials whose coefficients are the $p$th powers of those of $g_j$. The morphism $F$ sends $(z_1, \dots, z_n)$ to $(z_1^p, \dots, z_n^p)$. For $k = \mathbb{F}_p$ we have $X' = X$.

@fig:dgen-frobenius shows $F$ and the projection $W : X' \to X$ with $W^\ast y = y'$.

::: figure fig:dgen-frobenius {fig=g14-dgen-frobenius width=0.95}
The scheme $X$, its twist $X'$ and the relative Frobenius morphism $F$. The square on the right is a fibre square over the map $c \mapsto c^p$ of $k$. The composite $W \circ F$ is the absolute Frobenius morphism of $X$. The slanted arrow says that $F$ is a morphism over $k$. The dashed arrows show the images of a function $y$ under $W^\ast$ and $F^\ast$.
:::

::: lemma lem:dgen-twist (Properties of the twist) {lean="none: the statement is about sheaves of forms on a scheme, which Mathlib does not have"}
Let $X$ be smooth over $k$.

1. The morphism $F$ is finite and a homeomorphism.
2. The differential of the complex $F_\ast\Omega^\bullet_X$ is linear over $\mathcal{O}_{X'}$.
3. The scheme $X'$ is smooth over $k$, and $\dim_k H^j(X', \Omega^i_{X'}) = \dim_k H^j(X, \Omega^i_X)$ for all $i$ and $j$.
:::

::: proof
*Part 1.* Let $X = \operatorname{Spec} B$. Each $y \in B$ is a root of $T^p - F^\ast(y')$. So $B$ is integral over $B'$, and it is finite because it is of finite type over $k$. The composite $W^\ast$ followed by $F^\ast$ is $y \mapsto y^p$ on $B$. In the other order we get
$$ \Bigl(\sum_\nu c_\nu y_\nu^p\Bigr)' = \sum_\nu c_\nu^p (y_\nu')^p = \Bigl(\sum_\nu c_\nu y_\nu'\Bigr)^p , $$
the $p$th power map of $B'$. A prime ideal contains $y$ if and only if it contains $y^p$. So both composites are the identity on points, and $F$ and $W$ are homeomorphisms, inverse to each other.

*Part 2.* For functions $y$, constants $c$ and forms $\omega$ we have $d(cy^p\omega) = cy^p\,d\omega$, since $d(y^p) = py^{p-1}\,dy = 0$.

*Part 3.* Smoothness and $\Omega^i$ are compatible with base change (@prop:smo-permanence, @prop:smo-sheaf-rules). By @thm:cech-flat-base-change the group $H^j(X', \Omega^i_{X'})$ is $H^j(X, \Omega^i_X) \otimes_k k$ along $c \mapsto c^p$.
:::

If $k$ is perfect, then $c \mapsto c^p$ is an isomorphism, and so is $W$. Then $X'$ is the scheme $X$ with another map to $\operatorname{Spec} k$. But $X$ and $X'$ need not be isomorphic over $k$ (@exr:dgen-twist).

## The theorem of Cartier

By @lem:dgen-twist the complex $F_\ast\Omega^\bullet_X$ consists of quasi-coherent $\mathcal{O}_{X'}$-modules and linear maps. Over an affine set $U'$ a section of its cohomology sheaf $\mathcal{H}^i(F_\ast\Omega^\bullet_X)$ is a closed form of degree $i$ on $U$ modulo exact ones. The product of forms induces a product of these sheaves.

::: theorem thm:dgen-cartier (Cartier) {lean="none: Mathlib does not have the complex of the sheaves of forms on a scheme"}
Let $X$ be smooth over a field $k$ of characteristic $p$. There is exactly one family of $\mathcal{O}_{X'}$-linear maps
$$ C^{-1} : \Omega^i_{X'} \to \mathcal{H}^i(F_\ast\Omega^\bullet_X) , \qquad i \geq 0 , $$ {#eq:dgen-cartier}
with $C^{-1}(1) = 1$, with $C^{-1}(\omega \wedge \eta) = C^{-1}(\omega) \wedge C^{-1}(\eta)$, and with
$$ C^{-1}(dy') = [y^{p-1}\,dy] \quad \text{for each function } y \text{ on an open set of } X . $$ {#eq:dgen-cartier-one}
All these maps are isomorphisms.
:::

The map $C^{-1}$ is the **Cartier isomorphism** of $X$. Its inverse is called $C$.

::: example ex:dgen-line-three (The line for $p = 3$)
Let $B = k[z]$. Then $B' = k[z']$ and $F^\ast z' = z^3$. The theorem claims $\ker d = k[z^3]$, and that the classes of $z^2\,dz$, $z^5\,dz$, $z^8\,dz$ and so on are a basis of the cokernel of $d$. This is @eq:dgen-line. We have
$$ C^{-1}\bigl((z'^2 - z' + 1)\,dz'\bigr) = [(z^6 - z^3 + 1)z^2\,dz] = [(z^8 - z^5 + z^2)\,dz] . $$
In the other direction take $\omega = (z^8 + z^7 + 2z^2 + z)\,dz$. The forms $z^7\,dz = d(2z^8)$ and $z\,dz = d(2z^2)$ are exact. So $C([\omega]) = (z'^2 + 2)\,dz'$. For a polynomial in any characteristic $p$ we keep the exponents $mp - 1$ and send $z^{mp-1}\,dz$ to $z'^{m-1}\,dz'$.
:::

The plan of the proof: (1) We define $C^{-1}$ in degree $1$ by a derivation. (2) Products give all degrees. (3) For affine space we compute both sides by the Künneth formula. (4) For general $X$ we compare with affine space by étale coordinates. A first reading can skip step 4, the hardest one.

For steps 1 and 2 we need a description of maps out of $\Omega^1_{X'}$. Let $U = \operatorname{Spec} B$ be open in $X$, and let $M$ be a module over $B'$. The $B'$-linear maps $\phi : \Omega_{B'/k} \to M$ correspond to the maps $\delta : B \to M$ with
$$ \delta(x + y) = \delta(x) + \delta(y) , \quad \delta(xy) = x'\delta(y) + y'\delta(x) , \quad \delta(c) = 0 \text{ for } c \in k , $$ {#eq:dgen-derivation}
by $\delta(y) = \phi(dy')$. Indeed, given $\delta$, the map $y \otimes c \mapsto c\,\delta(y)$ on $B' = B \otimes_k k$ is well defined, because $\delta(ay) = a^p\delta(y)$ for $a \in k$. It is a derivation over $k$, so it factors through $\Omega_{B'/k}$.

::: proof {of=thm:dgen-cartier}
*Step 1: degree 1.* Let $\delta(y)$ be the class of $y^{p-1}\,dy$. This form is closed. It satisfies @eq:dgen-derivation. First, $(xy)^{p-1}\,d(xy) = x^p \cdot y^{p-1}\,dy + y^p \cdot x^{p-1}\,dx$, and $x'$ acts as $x^p$. Second, $dc = 0$. For the sum take the polynomial
$$ P(x, y) = \frac{(x + y)^p - x^p - y^p}{p} = \sum_{0 < i < p} \frac{1}{p}\binom{p}{i}x^iy^{p-i} \in \mathbb{Z}[x, y] . $$ {#eq:dgen-sum-polynomial}
In the forms over $\mathbb{Z}[x, y]$ we have $p\,dP = p(x + y)^{p-1}\,d(x + y) - px^{p-1}\,dx - py^{p-1}\,dy$, and we can cancel $p$ there. So in $\Omega_{B/k}$
$$ (x + y)^{p-1}\,d(x + y) - x^{p-1}\,dx - y^{p-1}\,dy = dP(x, y) , $$ {#eq:dgen-sum-exact}
and the classes add. We get one $B'$-linear map $C^{-1}$ in degree $1$ with @eq:dgen-cartier-one. These maps commute with restriction to smaller affine sets.

*Step 2: products.* A form $\omega$ of degree $1$ has $\omega \wedge \omega = 0$. So the map $(\omega_1, \dots, \omega_i) \mapsto C^{-1}(\omega_1) \wedge \dots \wedge C^{-1}(\omega_i)$ is alternating, and it gives $C^{-1}$ on $\Omega^i_{X'} = \Lambda^i\Omega^1_{X'}$. The construction respects products, and it is the only one, because the forms $dy'$ generate $\Omega^1_{X'}$.

*Step 3: affine space.* Let $B = k[z_1, \dots, z_n]$. For $n = 0$ both sides are $k$ in degree $0$. For $n = 1$ the claim is @eq:dgen-line: $C^{-1}$ sends the basis $z'^m$ of $B'$ to the basis $z^{mp}$ of $\ker d$. It sends the basis $z'^m\,dz'$ to the classes of $z^{mp+p-1}\,dz$, a basis of $\operatorname{coker} d$. For $n > 1$ the complex $\Omega^\bullet_{B/k}$ is the tensor product over $k$ of the complexes for the single variables, with the sign $d(\omega \wedge \eta) = d\omega \wedge \eta + (-1)^i\omega \wedge d\eta$. By @thm:exto-kunneth the products of the basis classes of the factors are a basis of the cohomology. Up to signs they are the images of the products of the $z_\nu'^m$ and the $z_\nu'^m\,dz_\nu'$, and these are a basis of $\bigoplus_i \Omega^i_{B'/k}$.

*Step 4: étale coordinates.* The claim is local on $X$. By @thm:smo-etale-local we may assume $X = \operatorname{Spec} B$ with an étale homomorphism $g : A = k[z_1, \dots, z_n] \to B$. Consider
$$ \theta : \tilde{B} = B' \otimes_{A'} A \to B , \qquad b \otimes a \mapsto F^\ast(b)\,g(a) . $$ {#eq:dgen-square}
We show that $\theta$ is an isomorphism.

First, $\theta$ is étale. We use the lifting property of @thm:smo-lifting. Let $T$ be a $\tilde{B}$-algebra, $I \subset T$ an ideal with $I^2 = 0$, and $B \to T/I$ a homomorphism over $\tilde{B}$. Since $A \to B$ is étale, there is exactly one lift $B \to T$ over $A$. Composed with $\theta$, it gives a second homomorphism $\tilde{B} \to T$ over $A$ that agrees modulo $I$ with the given one. The map $A \to \tilde{B}$ is étale too, as the base change of $A' \to B'$. So both are equal, and the lift is linear over $\tilde{B}$.

Second, $\operatorname{Spec} B \to \operatorname{Spec}\tilde{B}$ is bijective. The $p$th power of each element of $\tilde{B}$ lies in the image of $B'$. So a prime ideal of $\tilde{B}$ is determined by its preimage in $B'$, and $\operatorname{Spec}\tilde{B} \to \operatorname{Spec} B'$ is injective. Its composite with $\operatorname{Spec} B \to \operatorname{Spec}\tilde{B}$ is the bijective map $F$.

Third, let $\mathfrak{q} \subset B$ be the prime ideal over $\mathfrak{r} \subset \tilde{B}$. The field $\kappa(\mathfrak{q})$ is finite and separable over $\kappa(\mathfrak{r})$, and $\mathfrak{r}B_\mathfrak{q} = \mathfrak{q}B_\mathfrak{q}$ (@prop:smo-unramified). But the $p$th power of each element of $\kappa(\mathfrak{q})$ lies in $\kappa(\mathfrak{r})$. So the two fields are equal. By part 1 of @lem:dgen-twist $B$ is finite over $B'$, hence over $\tilde{B}$. Only one prime ideal lies over $\mathfrak{r}$, so $B_\mathfrak{r} = B_\mathfrak{q}$ is a finite module over $\tilde{B}_\mathfrak{r}$, and $B_\mathfrak{r}/\mathfrak{r}B_\mathfrak{r} = \kappa(\mathfrak{r})$. By Nakayama's lemma $1$ generates $B_\mathfrak{r}$. Étale maps are flat (@cor:flm-smooth-locus), so $B_\mathfrak{r}$ is free (@thm:flt-local-free), and its rank is $1$. Thus $\tilde{B}_\mathfrak{r} \to B_\mathfrak{r}$ is an isomorphism for all $\mathfrak{r}$.

Now $\Omega^i_{B/k} = B \otimes_A \Omega^i_{A/k} = B' \otimes_{A'} \Omega^i_{A/k}$. The differential of $\Omega^\bullet_{B/k}$ is linear over $B'$, so it is $1 \otimes d$. The ring $B'$ is flat over $A'$. Hence the cohomology of $\Omega^\bullet_{B/k}$ is $B' \otimes_{A'} H^i(\Omega^\bullet_{A/k})$. Also $\Omega^i_{B'/k} = B' \otimes_{A'} \Omega^i_{A'/k}$. Both $C^{-1}$ for $B$ and $1 \otimes C^{-1}$ for $A$ respect products and send $dz_\nu'$ to $[z_\nu^{p-1}\,dz_\nu]$. So they are equal, and by step 3 they are isomorphisms.
:::

The proof shows a little more. The ring $A$ is free over $A'$ with the basis of all $z_1^{e_1}\cdots z_n^{e_n}$ with $0 \leq e_\nu < p$. So for $X$ of pure dimension $n$ the sheaf $F_\ast\mathcal{O}_X$ is locally free of rank $p^n$ over $\mathcal{O}_{X'}$. Katz proves the theorem for a smooth scheme over any base scheme of characteristic $p$ [@katz1970, Theorem 7.2]. We do not prove this and do not use it.

For a closed form $\omega$ of degree $1$ we write $C(\omega)$ for the image of its class. Then $C(\omega) = 0$ if and only if $\omega$ is locally exact, and
$$ C(y^p\omega) = y'\,C(\omega) , \qquad C(y^{p-1}\,dy) = dy' . $$ {#eq:dgen-cartier-rules}

## A number for cubic curves

Let $p$ be odd. Let $f \in k[x]$ be a cubic polynomial without multiple roots in an algebraic closure of $k$. Let $E$ be the smooth projective curve $y^2 = f(x)$. As in @ex:cech-double-cover it is glued from two affine curves,
$$ U : y^2 = f(x) , \qquad V : v^2 = u^4f(1/u) , \qquad u = x^{-1}, \quad v = x^{-2}y . $$ {#eq:dgen-elliptic-cover}
There $u^4f(1/u)$ is $u$ times a polynomial of degree at most $3$ that is not $0$ at $u = 0$. So exactly one point $O$ of $E$ lies outside $U$.

::: proposition prop:dgen-hasse (The Hasse coefficient) {lean="none: the statement uses the cohomology of a sheaf on a curve and the Cartier isomorphism, which Mathlib does not have"}
Let $c$ be the coefficient of $x^{p-1}$ in $f(x)^{(p-1)/2}$.

1. The group $H^1(E, \mathcal{O}_E)$ has the basis $[y/x]$, a class for the cover $U$, $V$. The map that $g \mapsto g^p$ induces on it sends $[y/x]$ to $c \cdot [y/x]$.
2. On the open set $U_y \subset U$ with $y \neq 0$ we have $C\bigl(\frac{dx}{y}\bigr) = c \cdot \frac{dx'}{y'}$. So $\frac{dx}{y}$ is locally exact on $U_y$ if and only if $c = 0$.
3. If $k = \mathbb{F}_p$, then the number of points satisfies $\#E(\mathbb{F}_p) \equiv 1 - c$ modulo $p$.
:::

::: proof
*Part 1.* The ring $\mathcal{O}(U \cap V)$ has the basis $x^m$, $yx^m$ with $m \in \mathbb{Z}$ over $k$. The functions on $U$ have the basis $x^m$, $yx^m$ with $m \geq 0$. Those on $V$ have the basis $u^m = x^{-m}$, $vu^m = yx^{-2-m}$ with $m \geq 0$. Only $yx^{-1}$ is missing. The $p$th power map is a homomorphism of the sheaf of rings, so it acts on Čech cochains. We have
$$ \Bigl(\frac{y}{x}\Bigr)^p = \frac{y \cdot f(x)^{(p-1)/2}}{x^p} . $$
Let $a_l$ be the coefficient of $x^l$ in $f^{(p-1)/2}$. The right side is the sum of the terms $a_l\,yx^{l-p}$, and only $l - p = -1$ gives a nonzero class.

*Part 2.* By @eq:dgen-cartier-rules
$$ C\Bigl(\frac{dx}{y}\Bigr) = C\Bigl(\frac{y^{p-1}\,dx}{y^p}\Bigr) = \frac{1}{y'}\,C\bigl(f(x)^{(p-1)/2}\,dx\bigr) . $$
By the rule at the end of @ex:dgen-line-three we keep the exponents $mp - 1$. The degree of $f^{(p-1)/2}$ is $\frac{3}{2}(p - 1) < 2p - 1$. So only $m = 1$ occurs, with $C(c\,x^{p-1}\,dx) = c\,dx'$. On $U'_y$ the functions $2$ and $y'$ are units, so the equation of $E'$ makes $dy'$ a multiple of $dx'$. Since $E'$ is smooth, $dx'$ generates the invertible sheaf $\Omega^1$ there. So $\frac{dx'}{y'}$ is not $0$ at any point of $U'_y$.

*Part 3.* Let $x \in \mathbb{F}_p$. The number of $y \in \mathbb{F}_p$ with $y^2 = f(x)$ is $1$ if $f(x) = 0$, it is $2$ if $f(x)$ is a nonzero square, and $0$ otherwise. So it is $1 + f(x)^{(p-1)/2}$ modulo $p$. Since $\mathbb{F}_p^\times$ is cyclic, the sum of $x^l$ over $x \in \mathbb{F}_p$ is $-1$ if $l > 0$ and $p - 1$ divides $l$. Otherwise it is $0$, also for $l = 0$. All $l$ that occur are less than $2(p - 1)$. So modulo $p$ the number of points is
$$ 1 + \sum_{x \in \mathbb{F}_p}\bigl(1 + f(x)^{(p-1)/2}\bigr) \equiv 1 + 0 + a_{p-1} \cdot (-1) = 1 - c . $$
:::

::: example ex:dgen-hasse (Seven curves)
For $p = 5$ and $f = x^3 + x + 1$ we have $f^2 = x^6 + 2x^4 + 2x^3 + x^2 + 2x + 1$. So $c = 2$, and the number of points is $\equiv -1 \equiv 4$. In @ex:rrsf-points we counted $N = 9$ points. The following program finds $c$, and a second function of the package counts points.

```go file=examples/G14/cartier/cartier.go region=hasse
// Hasse returns the coefficient of x^(p-1) in f^((p-1)/2) modulo the odd
// prime p. The number f[i] is the coefficient of x^i.
func Hasse(f []int, p int) int {
    power := []int{1}
    for range (p - 1) / 2 {
        next := make([]int, len(power)+len(f)-1)
        for i, a := range power {
            for j, b := range f {
                next[i+j] = (next[i+j] + a*b) % p
            }
        }
        power = next
    }
    if len(power) < p {
        return 0
    }
    return (power[p-1]%p + p) % p
}
```

It gives for the seven curves $y^2 = x^3 + ax + b$ of @ex:rrsf-points:

| $p$ | $5$ | $5$ | $7$ | $7$ | $11$ | $13$ | $13$ |
|---|---|---|---|---|---|---|---|
| $(a, b)$ | $(1, 1)$ | $(0, 1)$ | $(1, 1)$ | $(1, 0)$ | $(1, 1)$ | $(1, 1)$ | $(0, 1)$ |
| $c$ | $2$ | $0$ | $3$ | $0$ | $9$ | $9$ | $2$ |
| $N$ | $9$ | $6$ | $5$ | $8$ | $14$ | $18$ | $12$ |

In each column $N \equiv 1 - c$ modulo $p$. For $(7; (1, 0))$ we see $c = 0$ without a program: $f^3 = x^3(x^2 + 1)^3$ has only odd exponents, and $p - 1 = 6$ is even.
:::

A curve $E$ with $c = 0$ is called supersingular. The volume on elliptic curves (T4) studies these curves.

::: check chk:dgen-cartier

1. Compute $C$ of $(1 + z)^4\,dz$ for $p = 5$ and for $p = 3$.
2. Let $u$ be a unit on $X$. Show that $\frac{du}{u}$ is closed and that $C\bigl(\frac{du}{u}\bigr) = \frac{du'}{u'}$.
3. Find $c$ for $y^2 = x^3 - x$ over $\mathbb{F}_3$, and count the points.
4. Where does the proof of @thm:dgen-cartier use that $X$ is smooth?
:::
