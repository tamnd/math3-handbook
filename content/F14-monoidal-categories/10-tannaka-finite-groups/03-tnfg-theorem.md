---
title: The theorem
---

By @thm:tnfg-end a natural family is an element of $K[G]$. Which elements of $K[G]$ also satisfy @eq:tnfg-tensor?

::: definition def:tnfg-tensor-automorphism (Tensor automorphism)
Let $F \colon \mathcal{C} \to \mathsf{Vect}_K$ be a strong monoidal functor. A **tensor automorphism** of $F$ is an invertible monoidal natural transformation $\theta \colon F \Rightarrow F$ (@def:mnct-monoidal-transformation). These form a group $\operatorname{Aut}^{\otimes}(F)$ under composition.
:::

The forgetful functor $\omega$ of $\operatorname{Rep}_K(G)$ is strict monoidal, so for $F = \omega$ the conditions are the equations @eq:tnfg-tensor. Each element $g \in G$ gives the tensor automorphism $\theta_V(v) = gv$.

::: theorem thm:tnfg-tannaka (Tannaka's theorem for finite groups)
Let $G$ be a finite group and $K$ a field of any characteristic. The map $G \to \operatorname{Aut}^{\otimes}(\omega)$ that sends $g$ to its action is an isomorphism of groups. Each monoidal natural transformation $\omega \Rightarrow \omega$ is in the image, so it is invertible.
:::

::: proof
The product in $G$ acts as the composite, so the map is a homomorphism. Let $\theta$ be a monoidal natural transformation $\omega \Rightarrow \omega$, and let $a \in K[G]$ be its element. The family $\theta_{V \otimes W}$ is the action of $\Delta(a)$, and $\theta_V \otimes \theta_W$ is the action of $a \otimes a$. By the uniqueness in @lem:tnfg-two-variables the first equation of @eq:tnfg-tensor says $\Delta(a) = a \otimes a$. The second one says $\varepsilon(a) = 1$. So $a$ is a group-like element of $K[G]$, and by @prop:hpfm-grouplike the group-like elements are the elements of $G$. Different elements $g$ of $G$ have different actions on $K[G]$.
:::

The passage from the representations with $\omega$ and $\otimes$ to the group is called **Tannaka reconstruction**, also for Hopf algebras (@thm:tnfg-recognition) and for more general groups. It needs no semisimplicity. For $\mathbb{Z}/p$ in characteristic $p$ all $p$ elements act by $1$ on the only irreducible representation, but they are different on $K[G]$ (@exr:tnfg-modular).

::: example ex:tnfg-s3 (The six points of the triangle group)
Let $G = S_3$ and $K = \mathbb{C}$, and $\zeta = e^{2 \pi i / 3}$. The irreducible representations are $K$, the sign $L$ and the plane $V$ with the basis $e_1, e_2$. A 3-cycle $c$ acts on $V$ by $e_1 \mapsto \zeta e_1$ and $e_2 \mapsto \zeta^{-1} e_2$, and a transposition $t$ exchanges $e_1$ and $e_2$. By Maschke's theorem a natural family is given by $\theta_K$, $\theta_L$ and $\theta_V$. Let $\theta$ be monoidal. Then $\theta_K = 1$. Let $\theta_L = b$, and let $\theta_V$ have the matrix $\begin{pmatrix} p & q \\ r & s \end{pmatrix}$. The decomposition $V \otimes V \cong K \oplus L \oplus V$ (@ex:rphf-fusion-s3) gives equations. The line of $e_1 \otimes e_2 + e_2 \otimes e_1$ is trivial, and the line of $e_1 \otimes e_2 - e_2 \otimes e_1$ is $L$. The map $V \to V \otimes V$ with $e_1 \mapsto e_2 \otimes e_2$ and $e_2 \mapsto e_1 \otimes e_1$ is a map of representations. We apply @eq:tnfg-natural to these three maps, with $\theta_V \otimes \theta_V$ on $V \otimes V$, and compare coefficients:
$$ ps + qr = 1 , \qquad ps - qr = b , \qquad s^2 = p , \quad p^2 = s , \quad q^2 = r , \quad r^2 = q , \quad qs = 0 , \quad pr = 0 . $$ {#eq:tnfg-s3-equations}
If $q = 0$, then $r = 0$ and $ps = 1$. So $p^3 = 1$, $s = p^2$ and $b = 1$. If $q \neq 0$, then $s = 0$ and $p = s^2 = 0$. So $qr = 1$, $q^3 = 1$, $r = q^2$ and $b = -1$. The first map also gives $pq = 0$ and $rs = 0$, and in both cases this holds. There are three solutions of each kind (@fig:tnfg-s3). The first three are $1, c, c^2$, and the other ones are $t, ct, c^2 t$.
:::

::: figure fig:tnfg-s3 {fig=f14-tnfg-s3 width=0.95}
The six solutions of @eq:tnfg-s3-equations. Left: $q = r = 0$, and $p$ runs through the cube roots of $1$. Right: $p = s = 0$, and $q$ runs through the cube roots of $1$.
:::

The package `examples/F14/tannaka` solves the linear equations @eq:tnfg-natural for matrices over a finite field, and then counts the families with @eq:tnfg-tensor. For $S_3$ over $\mathbb{F}_7$ it tests all $7^6$ elements of $K[S_3]$ and finds 6. For $Q_8$ over $\mathbb{F}_5$ it tests $5^8$ elements and finds 8.

```go file=examples/F14/tannaka/tannaka.go region=monoidal
for a := range vectors(len(g.Mul), g.P) { // a[x] is the coefficient of x
    sum, ok := 0, true
    for x := range a {
        sum += a[x]
        for y := range a { // a ⊗ a = Δ(a) at x ⊗ y
            ok = ok && (x == y && a[x]*a[x]%g.P == a[x] || x != y && a[x]*a[y] == 0)
        }
    }
    if ok && sum%g.P == 1 {
        found = append(found, slices.Clone(a))
    }
}
```

## The algebra of functions

A second proof works also for other functors than $\omega$. We need it in @sec:tnfg-fibre-functors.

The functions $f \colon G \to K$ form a commutative algebra $K^G$. The group acts on it by $(gf)(x) = f(xg)$. The product $m \colon K^G \otimes K^G \to K^G$ and the unit $u \colon K \to K^G$ are maps of representations. For a representation $V$ and a linear form $\xi \in V^*$ let
$$ c_\xi \colon V \to K^G , \qquad c_\xi(v)(x) = \xi(xv) . $$ {#eq:tnfg-coefficient}
The map $c_\xi$ is the *coefficient map* of $\xi$, and its values $c_\xi(v)$ are the *matrix coefficients* of $V$.

::: lemma lem:tnfg-coefficients (Coefficient maps)
Let $V$ and $W$ be in $\operatorname{Rep}_K(G)$, with $\xi \in V^*$ and $\zeta \in W^*$.

1. $c_\xi$ is a map of representations, it is linear in $\xi$, and $c_\xi(v)(1) = \xi(v)$.
2. $c_\zeta \circ f = c_{\zeta \circ f}$ for each map of representations $f \colon V \to W$.
3. $c_{\xi \otimes \zeta} = m \circ (c_\xi \otimes c_\zeta)$, and $c_1 = u$ for $V = K$ and $\xi = 1$.
4. For $V = K^G$ and the linear form $\operatorname{ev}_1(f) = f(1)$ the map $c_{\operatorname{ev}_1}$ is the identity.
:::

::: proof
1. $c_\xi(gv)(x) = \xi(xgv) = c_\xi(v)(xg)$, and this is $(g \, c_\xi(v))(x)$. The rest is seen from the formula.
2. $\zeta(x f(v)) = \zeta(f(xv))$.
3. $(\xi \otimes \zeta)(xv \otimes xw) = \xi(xv) \, \zeta(xw)$, and $c_1(1)(x) = 1$.
4. $\operatorname{ev}_1(xf) = (xf)(1) = f(x)$.
:::

Let $F \colon \operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ be a $K$-linear strong monoidal functor with the structure $(\varphi, \varphi_0)$. By @prop:hpfm-lax-monoid the space $F(K^G)$ is an algebra, with the product $F(m) \circ \varphi$ and the unit $F(u) \varphi_0(1)$.

::: proposition prop:tnfg-points (Transformations are points)
Let $G$ be a finite group, $K$ a field, and $F \colon \operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ a $K$-linear strong monoidal functor. The map $\eta \mapsto \operatorname{ev}_1 \circ \eta_{K^G}$ is a bijection from the monoidal natural transformations $\eta \colon F \Rightarrow \omega$ to the homomorphisms of algebras $\chi \colon F(K^G) \to K$. Each such $\eta$ is an isomorphism, and
$$ \xi(\eta_V(y)) = \chi(F(c_\xi)(y)) \qquad \text{for } y \in F(V) \text{ and } \xi \in V^* . $$ {#eq:tnfg-point-formula}
:::

::: proof
*From $\eta$ to $\chi$.* Let $\eta$ be monoidal and $\chi = \operatorname{ev}_1 \circ \eta_{K^G}$. By @eq:mnct-transformation and by naturality for $m$ and $u$, the map $\eta_{K^G} \colon F(K^G) \to K^G$ is a homomorphism of algebras. So $\chi$ is one. By naturality for $c_\xi$ we get $\chi(F(c_\xi)(y)) = \operatorname{ev}_1 ( c_\xi(\eta_V(y)) ) = \xi(\eta_V(y))$, and this is @eq:tnfg-point-formula. It gives all values of all $\xi$ on $\eta_V(y)$, so $\chi$ determines $\eta$.

*From $\chi$ to $\eta$.* Let $\chi$ be a homomorphism of algebras. Since $F$ is $K$-linear, the right side of @eq:tnfg-point-formula is linear in $\xi$. So the formula defines a vector $\eta_V(y) \in V$, and it is linear in $y$. We check the three conditions.

- *Naturality.* For $f \colon V \to W$ and $\zeta \in W^*$ part 2 of @lem:tnfg-coefficients gives $\zeta(\eta_W(F(f) y)) = \chi(F(c_{\zeta \circ f})(y)) = \zeta(f(\eta_V(y)))$.
- *Tensor products.* Let $y \in F(V)$ and $z \in F(W)$. By part 3 and by naturality of $\varphi$,
$$ \begin{aligned} (\xi \otimes \zeta)\bigl( \eta_{V \otimes W} \varphi(y \otimes z) \bigr) &= \chi\bigl( F(m) \, F(c_\xi \otimes c_\zeta) \, \varphi(y \otimes z) \bigr) \\ &= \chi\bigl( F(m) \, \varphi( F(c_\xi) y \otimes F(c_\zeta) z ) \bigr) . \end{aligned} $$
This is $\chi$ of the product of $F(c_\xi) y$ and $F(c_\zeta) z$, hence $\xi(\eta_V(y)) \, \zeta(\eta_W(z))$. The forms $\xi \otimes \zeta$ span the dual of $V \otimes W$, so $\eta_{V \otimes W} \circ \varphi = \eta_V \otimes \eta_W$.
- *Unit.* $\eta_K(\varphi_0(1)) = \chi(F(u) \varphi_0(1)) = 1$, since $F(u) \varphi_0(1)$ is the unit of $F(K^G)$.

For $V = K^G$ and $\xi = \operatorname{ev}_1$ part 4 gives $\operatorname{ev}_1(\eta_{K^G}(y)) = \chi(y)$. So $\eta$ goes back to $\chi$, and the two maps are inverse to each other.

*Invertible.* Each object of $\operatorname{Rep}_K(G)$ has a left dual, so $\eta$ is an isomorphism by @thm:rgpv-transformation-iso.
:::

*The second proof of @thm:tnfg-tannaka.* Take $F = \omega$. Then $F(K^G)$ is the algebra $K^G$. It has the basis of the functions $\delta_x$ with $\delta_x(x) = 1$ and $\delta_x(y) = 0$ for $y \neq x$. They are idempotent, their sum is 1, and $\delta_x \delta_y = 0$ for $x \neq y$. So a homomorphism $\chi \colon K^G \to K$ sends exactly one of them to $1$, say $\delta_g$, and the other ones to $0$. Hence $\chi(f) = f(g)$. By @eq:tnfg-point-formula the family of $\chi$ satisfies $\xi(\theta_V(v)) = c_\xi(v)(g) = \xi(gv)$ for all $\xi$, so $\theta_V(v) = gv$.

For an infinite group $\operatorname{Aut}^{\otimes}(\omega)$ can be larger than the group: see @exr:tnfg-infinite for $\mathbb{Z}$. For compact groups one more condition repairs the theorem, and Chapter 11 starts from the group $\operatorname{Aut}^{\otimes}(\omega)$ itself.

::: check chk:tnfg-theorem
1. Which equations for $a = \sum_g a_g g$ say that $a$ is group-like? Solve them without @prop:hpfm-grouplike.
2. For $F = \omega$ let $\chi(f) = f(g)$. What is $\eta_{K^G}$ as a map of functions?
:::
