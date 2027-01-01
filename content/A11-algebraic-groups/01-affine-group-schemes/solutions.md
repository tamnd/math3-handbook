---
title: Solutions
---

## Check yourself

::: answer chk:agsc-opening
1. All of them. For every $X \in \mathfrak{gl}_2$ the matrix $1 - \varepsilon X$ is an inverse, since $(1 + \varepsilon X)(1 - \varepsilon X) = 1 - \varepsilon^2X^2 = 1$. They form a space of dimension $4$.
2. Write $x = a + b\varepsilon$ with $a, b \in \mathbb{F}_3$. Then $x^3 = a^3 + 3a^2b\varepsilon = a^3 = a$. So $x^3 = 1$ exactly when $a = 1$, and the solutions are the three elements $1 + b\varepsilon$.
3. Yes. In characteristic $0$ we have $x \cdot nx^{n-1} - n(x^n - 1) = n$, a unit, so $x^n - 1$ has no repeated factor. By the Chinese remainder theorem $k[x]/(x^n - 1)$ is a product of fields.
:::

::: answer chk:agsc-examples
1. $\Delta(x) = x \otimes x$, $\Delta(t) = t \otimes t$, $\varepsilon(x) = \varepsilon(t) = 1$, $S(x) = t$ and $S(t) = x$, since the adjugate of a $1 \times 1$ matrix is $1$. The map $x \mapsto x$, $t \mapsto x^{-1}$ is an isomorphism of Hopf algebras onto $\mathcal{O}(\mathbb{G}_m)$, so $\mathrm{GL}_1 = \mathbb{G}_m$.
2. Here $Q^{-1} = Q$, and $S(x) = Qx^{\mathsf T}Q$ has the rows $(x_{22}, x_{12})$ and $(x_{21}, x_{11})$. So $S(x_{11}) = x_{22}$, $S(x_{12}) = x_{12}$, $S(x_{21}) = x_{21}$ and $S(x_{22}) = x_{11}$.
3. The pairs $(\alpha, \beta)$ with $\alpha\beta = \gamma$ are $(1, \gamma)$ and $(\gamma, 1)$. So $\Delta(e_\gamma) = e_1 \otimes e_\gamma + e_\gamma \otimes e_1$.
:::

::: answer chk:agsc-subgroups
1. Part 2 is about the Frobenius kernels $G_{(r)}$. The group $\mathbb{Z}/p$ is the kernel of $r \mapsto r^p - r$, not of a power of the Frobenius, and its algebra $k[x]/(x^p - x)$ is reduced.
2. $\mathbb{G}_{a,(2)}$ is the kernel of $r \mapsto r^{p^2}$, so $\mathbb{G}_{a,(2)}(R) = \{ r \in R : r^{p^2} = 0 \}$. Its algebra is $k[x]/(x^{p^2})$, of dimension $p^2$.
3. The element $x \in R$ is not $0$, and $x^p = 0$ since $p \geq 2$. So $x \in \alpha_p(R)$.
:::

::: answer chk:agsc-representations
1. Take $\xi_1(1) = 1$. Then $\psi(1) = (\xi_1 \otimes \mathrm{id})(1 \otimes x^2) = x^2$, so $\psi(c) = cx^2$. The image $kx^2$ is a subrepresentation of $A$, since $\Delta(x^2) = x^2 \otimes x^2$.
2. $V$ contains the generator $x^p$ of $J_H$, and $\Delta(x^m) = \sum_j \binom{m}{j} x^j \otimes x^{m-j}$ lies in $V \otimes A$ for $m \leq p$. A polynomial of degree at most $p$ that $x^p$ divides is a multiple of $x^p$, so $W = kx^p$.
3. $\Delta(c) = c \otimes a + d \otimes c$ does not lie in $kc \otimes A$, because of the term $d \otimes c$. So $kc$ is not stable under $\Delta$.
:::

::: answer chk:agsc-lie-algebra
1. Let $D, D'$ be derivations into $k_e$. Then $(D \otimes D')\Delta(x) = D(x)D'(1) + D(1)D'(x) = 0$, since a derivation kills $1$. The same holds with $D$ and $D'$ exchanged. So $[D, D'](x) = 0$, and $[D, D'] = 0$ because $x$ generates $k[x]$.
2. $X_{D_X}(x_{ij}) = \sum_l x_{il}D_X(x_{lj}) = (xX)_{ij}$. So $X_{D_X}$ sends the matrix $x$ to $xX$. On $t$ it gives $tD_X(t) = -t\operatorname{tr} X$.
3. $\varphi^*(x) = x^n$, so $d\varphi(D)(x) = D(x^n) = nD(x)$. On $\operatorname{Lie}(\mathbb{G}_m) = k$ the map $d\varphi$ is the multiplication by $n$. It is $0$ if $n = 0$ in $k$, and an isomorphism otherwise.
:::

::: answer chk:agsc-smooth
1. $\operatorname{Lie}(\mathrm{SL}_2) = \mathfrak{sl}_2$ has dimension $3$ (@ex:agsc-lie-examples). It equals the Krull dimension, so $\mathrm{SL}_2$ is smooth by @prop:agsc-smooth.
2. Over $\mathbb{F}_5$, yes, since $6 \neq 0$ in $\mathbb{F}_5$ (@ex:agsc-not-smooth). Over $\mathbb{F}_3$, no: a derivation into $k_e$ satisfies $D(x^6 - 1) = 6D(x) = 0$ for every value $D(x)$, so $\dim \operatorname{Lie}(\mu_6) = 1$, while the Krull dimension of the finite algebra is $0$. Here $x^6 - 1 = (x^2 - 1)^3$ over $\mathbb{F}_3$.
3. At the same place as for $\mu_p$. Here $A = k[x]/(x^p)$, $I = (x)$ and $n = 1$. The polynomial $P = T^p$ satisfies $P(x) = 0 \in I^{p+1}$ and $\partial P/\partial T = 0$. Euler's formula gives $p \cdot P = 0$, and $p = 0$ in $k$.
:::

::: answer chk:agsc-varieties
1. $m^*(f)(x, y) = f(xy)$ and $i^*(f)(x) = f(x^{-1})$. On the coordinate these are $x \mapsto x \otimes x$ and $x \mapsto x^{-1}$, the maps $\Delta$ and $S$ of item 2 of @prop:agsc-examples.
2. The counit axiom $(\mathrm{id} \otimes \varepsilon) \circ \Delta = \mathrm{id}$.
3. $\mathcal{O}(\mathrm{GL}_{n,(1)}) = k[y_{ij}]/(y_{ij}^p)$ by part 3 of @prop:agsc-frobenius-kernel. Its nilradical is $(y_{ij})$, with the quotient $k$. So $G_{\mathrm{red}}$ is the trivial group, and $G(k) = \{1\}$.
:::

::: answer chk:agsc-finite
1. By Section 1.3, $\mu_{p^r} = \mathbb{G}_{m,(r)}$. So $\operatorname{Lie}(\mu_{p^r}) = \operatorname{Lie}(\mathbb{G}_m) = k$, of dimension $1$.
2. Whether $\mathcal{O}(G)$ is reduced, and the number of points, since the points are the homomorphisms $\mathcal{O}(G) \to k$. The Lie algebra needs also the point $e$. The group-like and the primitive elements need $\Delta$. For example, $\mathcal{O}(\mu_p) = k[x]/(x^p - 1) \cong k[y]/(y^p) = \mathcal{O}(\alpha_p)$ as algebras, with $y = x - 1$.
3. By @lem:agsc-dual-points they are the points. So each dual has the one group-like element $e$, which matches $\alpha_p(k) = \{0\}$ and $\mu_p(k) = \{1\}$.
:::

::: answer chk:agsc-next
1. By @thm:agsc-points, $G \mapsto G(k)$ is an equivalence from the smooth algebraic group schemes onto the affine algebraic groups.
2. The intersection of the two group schemes must be smooth, so that it is the variety $H \cap K$. This is @thm:agsc-cartier.
3. A derivation $D$ into $k_e$ of $k[x, y]$ is fixed by $D(x)$ and $D(y)$. The line has the ideal $(y)$, so its Lie algebra is $D(y) = 0$. The curve has the ideal $(y - x^p)$, and $D(y - x^p) = D(y) - p \cdot 0^{p-1}D(x) = D(y)$, so its Lie algebra is also $D(y) = 0$. The intersection has the ideal $(y, x^p)$ and the algebra $k[x]/(x^p)$, so it is $\alpha_p$, with a Lie algebra of dimension $1$. The variety $H \cap K = \{0\}$ has the Lie algebra $0$.
:::

## Solutions

::: solution exr:agsc-gl2-antipode
The adjugate of $x$ has the rows $(x_{22}, -x_{12})$ and $(-x_{21}, x_{11})$. So
$$ \begin{aligned} S(x_{11}) &= tx_{22} , & S(x_{12}) &= -tx_{12} , & S(x_{21}) &= -tx_{21} , \\ S(x_{22}) &= tx_{11} , & S(t) &= x_{11}x_{22} - x_{12}x_{21} . \end{aligned} $$
Then $\sum_l S(x_{1l})x_{l1} = tx_{22}x_{11} - tx_{12}x_{21} = t\det(x) = 1$, and $x_{11}(e) = 1$.
:::

::: solution exr:agsc-ga-gm-points
A homomorphism $g \colon k[x] \to R$ is fixed by $g(x)$, and every value occurs. So $\mathbb{G}_a(R) = R$ as a set. The product is $(gh)(x) = [g, h](x \otimes 1 + 1 \otimes x) = g(x) + h(x)$, the addition of $R$. A homomorphism $g \colon k[x, x^{-1}] \to R$ is fixed by $g(x)$, which is a unit since $g(x)g(x^{-1}) = 1$, and every unit occurs. The product is $(gh)(x) = [g, h](x \otimes x) = g(x)h(x)$.
:::

::: solution exr:agsc-ker-det
The homomorphism $\det$ has $\det^*(s) = \det(x)$ and $\det^*(s^{-1}) = t$ on $\mathcal{O}(\mathbb{G}_m) = k[s, s^{-1}]$. The ideal $I_{\mathbb{G}_m}$ is generated by $s - 1$. By @prop:agsc-kernel the kernel has the algebra $k[x_{ij}, t]/(t\det(x) - 1, \det(x) - 1)$. In it $t - 1 = t(1 - \det(x)) + (t\det(x) - 1)$ is $0$. So the algebra is $k[x_{ij}]/(\det(x) - 1) = \mathcal{O}(\mathrm{SL}_n)$, with the same $\Delta$.
:::

::: solution exr:agsc-lie-sp2
By part 4 of @thm:agsc-lie-algebra, $1 + \varepsilon X$ lies in $\operatorname{Lie}(\mathrm{Sp}_2)$ exactly when $(1 + \varepsilon X)^{\mathsf T}J_1(1 + \varepsilon X) = J_1$, that is, when $X^{\mathsf T}J_1 + J_1X = 0$. Let $X$ have the rows $(a, b)$ and $(c, d)$. Then $J_1X$ has the rows $(c, d)$ and $(-a, -b)$, and $X^{\mathsf T}J_1$ has the rows $(-c, a)$ and $(-d, b)$. The sum has the rows $(0, a + d)$ and $(-a - d, 0)$. It is $0$ exactly when $\operatorname{tr} X = a + d = 0$.
:::

::: solution exr:agsc-mu-n-kernel
1. The map has $\varphi^*(x) = x^n$, and $I_{\mathbb{G}_m} = (x - 1)$. By @prop:agsc-kernel the kernel has the algebra $k[x, x^{-1}]/(x^n - 1)$. Since $x \cdot x^{n-1} = 1$ in $k[x]/(x^n - 1)$, this is $k[x]/(x^n - 1) = \mathcal{O}(\mu_n)$.
2. Since $x \cdot nx^{n-1} - n(x^n - 1) = n$ is a unit, $x^n - 1$ has $n$ different roots in $k$. They form the group $\Gamma = \mu_n(k)$ of order $n$, which is cyclic as a finite subgroup of $k^\times$, so $\Gamma \cong \mathbb{Z}/n$. By the Chinese remainder theorem $f \mapsto (f(\zeta))_{\zeta \in \Gamma}$ is an isomorphism of algebras $k[x]/(x^n - 1) \to k^\Gamma$. The value of $\Delta(f)$ at $(\zeta, \eta)$ is $f(\zeta\eta)$, since both sides are homomorphisms in $f$ and agree on $x$. This is the coproduct of $k^\Gamma$ in item 9 of @prop:agsc-examples. In the same way the counit is $f \mapsto f(1)$ and $S(f)(\zeta) = f(\zeta^{-1})$. So $\mu_n$ is the constant group of $\Gamma \cong \mathbb{Z}/n$.
:::

::: solution exr:agsc-sln-reduced
The partial derivative $\partial \det/\partial x_{ij}$ is the cofactor $C_{ij}$, and the expansion along row $i$ gives $\sum_j x_{ij}C_{ij} = \det(x)$. At a common zero $a$ of $\det(x) - 1$ and all $C_{ij}$ we would get $1 = \det(a) = \sum_j a_{ij}C_{ij}(a) = 0$. Now suppose that $\det(x) - 1 = g^2h$ in $\overline{k}[x_{ij}]$ with $g$ not constant. By the [[hilbert-nullstellensatz|Nullstellensatz]] $g$ has a zero $a \in \overline{k}^{n^2}$, since $(g) \neq (1)$. At $a$ the polynomial $g^2h$ and all its partial derivatives $2g\,\partial g\,h + g^2\,\partial h$ vanish, a contradiction. So $\det(x) - 1$ is a product of irreducible factors that are pairwise not associate. In the factorial ring $\overline{k}[x_{ij}]$ such a product generates a radical ideal: if $f^m$ is a multiple of it, then each factor divides $f$, and so does their product. So $\mathcal{O}(\mathrm{SL}_n) \otimes \overline{k} = \overline{k}[x_{ij}]/(\det(x) - 1)$ is reduced, and $\mathrm{SL}_n$ is smooth by @def:agsc-smooth.
:::

::: solution exr:agsc-frobenius-gln
For $f \in \mathcal{O}(G_0)$ we have $f(F_G g) = f(g)^p$. For $g = 1 + \varepsilon X$ this gives $x_{ij}(F_G g) = (\delta_{ij} + \varepsilon X_{ij})^p = \delta_{ij}$, since $p = 0$ in $k$ and $\varepsilon^p = 0$. Also $t(F_G g) = t(g)^p = (1 - \varepsilon\operatorname{tr} X)^p = 1$. So $F_G(1 + \varepsilon X) = 1$, and $1 + \varepsilon X \in G_{(1)}(k[\varepsilon])$. Its image in $G_{(1)}(k)$ is $1$. So every element $1 + \varepsilon X$ of $\operatorname{Lie}(G)$ lies in $\operatorname{Lie}(G_{(1)})$. The other inclusion holds since $G_{(1)} \subseteq G$. So $\operatorname{Lie}(G_{(1)}) = \operatorname{Lie}(G) = \mathfrak{gl}_n$, as in @prop:agsc-frobenius-lie.
:::

::: solution exr:agsc-ga-invariant
By part 1 of @thm:agsc-lie-algebra the left invariant derivations are the maps $X_D = (\mathrm{id} \otimes D) \circ \Delta$ for the derivations $D$ into $k_e$, and $D$ is fixed by $c = D(x)$. Since $D(x^j) = jx(e)^{j-1}c$ is $c$ for $j = 1$ and $0$ for $j \neq 1$,
$$ X_D(x^m) = \sum_j \binom{m}{j} x^{m-j} D(x^j) = mx^{m-1}c . $$
So $X_D = c \, d/dx$.
:::

::: solution exr:agsc-alpha-p-squared
The ideal $J = (x^p, y^p)$ is a Hopf ideal: $\Delta(x^p) = (x \otimes 1 + 1 \otimes x)^p = x^p \otimes 1 + 1 \otimes x^p$ in characteristic $p$, $x^p(e) = 0$ and $S(x^p) = -x^p$, and the same holds for $y^p$. By @prop:tnag-closed, $G = V(J)$ is a closed subgroup scheme. Its algebra $k[x, y]/(x^p, y^p)$ has the basis $x^ay^b$ with $a, b < p$, so its dimension is $p^2$. A point over a field $K$ is a pair $(r, s)$ with $r^p = s^p = 0$, so $r = s = 0$. A derivation into $k_e$ is fixed by $D(x)$ and $D(y)$, and every pair occurs, since $D(x^p) = p \cdot 0^{p-1}D(x) = 0$. So $\dim \operatorname{Lie}(G) = 2$, while the Krull dimension is $0$. The test `TestAlphaPSquared` of `examples/A11/hopf` finds these numbers for $p = 2, 3, 5$.
:::

::: solution exr:agsc-mu-p2
In $\mathcal{O}(\mu_{p^2}) = k[x]/(x^{p^2} - 1)$ the $p^2$ elements $x^i$ with $i < p^2$ are group-like. In $A = \mathcal{O}(\mathbb{G}_{a,(2)}) = k[x]/(x^{p^2})$ let $g = \sum_i c_ix^i$ be group-like, so $c_0 = 1$. Let $\pi \colon A \to k[x]/(x^2)$ be the quotient map. Then $(\mathrm{id} \otimes \pi)\Delta(x^i) = x^i \otimes 1 + ix^{i-1} \otimes x$, so
$$ (\mathrm{id} \otimes \pi)\Delta(g) = g \otimes 1 + g' \otimes x , \qquad (\mathrm{id} \otimes \pi)(g \otimes g) = g \otimes 1 + c_1g \otimes x , $$
where $g'$ is the formal derivative. So $g' = c_1g$, that is, $(i + 1)c_{i+1} = c_1c_i$. This gives $c_i = c_1^i/i!$ for $i < p$, and for $i = p - 1$ it gives $0 = c_1c_{p-1} = c_1^p/(p - 1)!$. So $c_1 = 0$ and $g' = 0$. Then $c_i = 0$ unless $p$ divides $i$, so $g$ lies in the subalgebra $B = k[z]$ with $z = x^p$. Here $z^p = 0$ and $\Delta(z) = z \otimes 1 + 1 \otimes z$, so $B \cong \mathcal{O}(\alpha_p)$ as Hopf algebras, and $g$ is group-like in $B$. By @prop:agsc-order-p, $g = 1$. An isomorphism of Hopf algebras maps group-like elements bijectively onto group-like elements, and $p^2 \neq 1$. So the two groups are not isomorphic.
:::

::: solution exr:agsc-sl2-comodule
For $g \in \mathrm{SL}_2(R)$ the map $(\mathrm{id} \otimes g)\rho$ sends $e_j$ to $\sum_i e_i \otimes x_{ij}(g)$, the column $j$ of $g$. This is $ge_j$, so $\rho$ is the coaction of @eq:tnag-action. The two axioms:
$$ (\rho \otimes \mathrm{id})\rho(e_j) = \sum_{i, l} e_l \otimes x_{li} \otimes x_{ij} = \sum_l e_l \otimes \Delta(x_{lj}) = (\mathrm{id} \otimes \Delta)\rho(e_j) , $$
and $(\mathrm{id} \otimes \varepsilon)\rho(e_j) = \sum_i e_i\delta_{ij} = e_j$.
:::

::: solution exr:agsc-sl2-kernel-f3
In the package the call `SL[int64](NewFp(3), 2).FrobeniusKernel(1)` builds the kernel, and its method `Dim` returns $27$; the test `TestSL2KernelF3` checks this. By hand: with $y_{ij} = x_{ij} - \delta_{ij}$,
$$ \det(x) - 1 = y_{11} + y_{22} + y_{11}y_{22} - y_{12}y_{21} . $$
So $y_{22}(1 + y_{11}) = y_{12}y_{21} - y_{11}$. Since $y_{11}^3 = 0$, the element $1 + y_{11}$ has the inverse $u = 1 - y_{11} + y_{11}^2$, and $y_{22} = (y_{12}y_{21} - y_{11})u$. Then $y_{22}^3 = (y_{12}^3y_{21}^3 - y_{11}^3)u^3 = 0$ holds without a new condition, in characteristic $3$. So
$$ \mathcal{O}(\mathrm{SL}_{2,(1)}) \cong \mathbb{F}_3[y_{11}, y_{12}, y_{21}]/(y_{11}^3, y_{12}^3, y_{21}^3) , $$
with the basis $y_{11}^ay_{12}^by_{21}^c$, $a, b, c \leq 2$. There are $27$ monomials, and the largest degree is $6$, for $y_{11}^2y_{12}^2y_{21}^2$. The same argument gives $p^3$ for every $p$, as the tests find for $p = 2, 3, 5$.
:::

::: solution exr:agsc-perfect-smooth
Let $A = \mathcal{O}(G)$. A nilpotent element of $A \otimes \overline{k}$ lies in $A \otimes k'$ for a finite extension $k' \subseteq \overline{k}$, so we show that each $A \otimes k'$ is reduced. Since $k$ is perfect, $k'/k$ is separable, and $k' = k[T]/(f)$ with $f$ separable, so $\gcd(f, f') = 1$. Since $A$ is reduced and Noetherian, its nilradical $0$ is the intersection of its finitely many minimal primes $\mathfrak{p}_i$. So $A$ embeds into $\prod_i L_i$ with the fields $L_i = \operatorname{Frac}(A/\mathfrak{p}_i)$. Tensor products over a field keep injective maps, so $A \otimes k'$ embeds into $\prod_i L_i \otimes k' = \prod_i L_i[T]/(f)$. Over $L_i$ we still have $\gcd(f, f') = 1$, so $f$ has no repeated factor, and $L_i[T]/(f)$ is a product of fields by the Chinese remainder theorem. So $A \otimes k'$ is reduced, and $G$ is smooth by @def:agsc-smooth.
:::

::: solution exr:agsc-end-alpha-p
By part 3 of @thm:tnag-hopf an endomorphism $\varphi$ is a Hopf algebra homomorphism $\varphi^* \colon A \to A$, $A = k[x]/(x^p)$. Then $f = \varphi^*(x)$ satisfies $\Delta(f) = (\varphi^* \otimes \varphi^*)(x \otimes 1 + 1 \otimes x) = f \otimes 1 + 1 \otimes f$. So $f$ is primitive, and $f = cx$ by @prop:agsc-order-p. Conversely, for $c \in k$ the rule $x \mapsto cx$ is an algebra homomorphism, since $(cx)^p = 0$. It respects $\Delta$, the counit and $S$ on $x$, since $cx$ is primitive. On points it sends $r = g(x)$ to $g(cx) = cr$.
:::

::: solution exr:agsc-p-power
1. By the Leibniz rule $X^p(ab) = \sum_j \binom{p}{j} X^j(a)X^{p-j}(b)$. The binomial coefficients with $0 < j < p$ are $0$ in $k$, so $X^p(ab) = X^p(a)b + aX^p(b)$. From $\Delta \circ X = (\mathrm{id} \otimes X) \circ \Delta$ we get $\Delta \circ X^p = (\mathrm{id} \otimes X)^p \circ \Delta = (\mathrm{id} \otimes X^p) \circ \Delta$.
2. $X(x^m) = cmx^m$ for $m \in \mathbb{Z}$, so $X^p(x^m) = c^pm^px^m = c^pmx^m$, since $m^p = m$ in $\mathbb{F}_p$. So $X^p = c^p \, x \, d/dx$. By @ex:agsc-gm-invariant the derivation $c \, x \, d/dx$ belongs to the element $c$ of $\operatorname{Lie}(\mathbb{G}_m) = k$, so $X \mapsto X^p$ is $c \mapsto c^p$ there.
:::

::: solution exr:agsc-laurent-lean
```lean
import Mathlib

noncomputable example : HopfAlgebra ℚ (LaurentPolynomial ℚ) := by
  infer_instance

example (n : ℤ) :
    HopfAlgebra.antipode ℚ (LaurentPolynomial.T n : LaurentPolynomial ℚ) = LaurentPolynomial.T (-n) := by
  exact LaurentPolynomial.antipode_T n
```

The instance is `LaurentPolynomial.instHopfAlgebra`, the Hopf algebra of the group $\mathbb{Z}$ as in @prop:hpfm-monoid-algebra. The lemma `LaurentPolynomial.antipode_T` is $S(x^n) = x^{-n}$, item 2 of @prop:agsc-examples.
:::
