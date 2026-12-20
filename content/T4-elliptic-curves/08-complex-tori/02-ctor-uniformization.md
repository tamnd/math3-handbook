---
title: Every curve over the complex numbers is a torus
---

N5 proved that every pair $g_2, g_3$ with $g_2^3 - 27g_3^2 \neq 0$ comes from a lattice (@thm:ell-uniformization). This section moves a general Weierstrass equation into the lattice form, proves that its j-invariant is the j-invariant of the lattice, and shows that isomorphic curves come from lattices that differ by a factor.

## The lattice form of a Weierstrass equation

Let $E$ be an elliptic curve over $\mathbb{C}$, given by a Weierstrass equation $[a_1, a_2, a_3, a_4, a_6]$ with $\Delta \neq 0$ (@def:glaw-elliptic-curve). Completing the square with $\eta = 2y + a_1x + a_3$ gives @eq:glaw-square,
$$ \eta^2 = 4x^3 + b_2x^2 + 2b_4x + b_6 . $$
Now shift $x$ by $X = x + b_2/12$, so that $x = X - b_2/12$, and put $Y = \eta$. Expand $4x^3 + b_2x^2 + 2b_4x + b_6$ in powers of $X$:

- the coefficient of $X^2$ is $-12 \cdot b_2/12 + b_2 = 0$;
- the coefficient of $X$ is $12(b_2/12)^2 - 2b_2 \cdot b_2/12 + 2b_4 = -(b_2^2 - 24b_4)/12 = -c_4/12$;
- the constant is $-4(b_2/12)^3 + b_2(b_2/12)^2 - 2b_4b_2/12 + b_6 = (b_2^3 - 36b_2b_4 + 216b_6)/216 = -c_6/216$.

So the substitution
$$ X = x + \frac{b_2}{12} , \qquad Y = 2y + a_1x + a_3 $$ {#eq:ctor-to-lattice}
turns $E$ into the lattice form
$$ Y^2 = 4X^3 - g_2X - g_3 , \qquad g_2 = \frac{c_4}{12} , \quad g_3 = \frac{c_6}{216} . $$ {#eq:ctor-g2-g3}
Its discriminant is
$$ g_2^3 - 27g_3^2 = \frac{c_4^3}{1728} - \frac{27c_6^2}{46656} = \frac{c_4^3 - c_6^2}{1728} = \Delta , $$
by @eq:glaw-identities, since $46656 = 27 \cdot 1728$. So the lattice form has the same discriminant as $E$, and it is not $0$.

For $y^2 + y = x^3 - x$ the coefficients are $[0, 0, 1, -1, 0]$. Then $b_2 = 0$, $b_4 = -2$, $b_6 = 1$, so $c_4 = 48$ and $c_6 = -216$. The substitution is $X = x$, $Y = 2y + 1$, and the lattice form is
$$ Y^2 = 4X^3 - 4X + 1 , \qquad g_2 = 4 , \quad g_3 = -1 , \quad \Delta = 64 - 27 = 37 . $$ {#eq:ctor-37a}

## Homothetic lattices and the two j-invariants

::: definition def:ctor-homothetic (Homothetic lattices)
Two lattices $\Lambda$ and $\Lambda'$ are **homothetic lattices** if $\Lambda' = c\Lambda$ for some $c \in \mathbb{C}^\times$.
:::

N5 calls such lattices *similar* and shows that $\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau$ and $\Lambda_{\tau'}$ are similar exactly when $\tau' = g\tau$ for some $g \in \mathrm{SL}_2(\mathbb{Z})$ (@prop:ell-similar-lattices). Homothety is an equivalence relation, and every lattice is homothetic to some $\Lambda_\tau$ with $\operatorname{Im}\tau > 0$. Multiplication by $c$ rotates the lattice by the angle $\arg c$ and stretches it by $|c|$ (@fig:ctor-homothety). By @eq:ell-scaling, $g_2(c\Lambda) = c^{-4}g_2(\Lambda)$ and $g_3(c\Lambda) = c^{-6}g_3(\Lambda)$, so $j(c\Lambda) = j(\Lambda)$.

::: figure fig:ctor-homothety {fig=t4-ctor-homothety width=0.9}
The square lattice $\Lambda = \varpi(\mathbb{Z} + \mathbb{Z}i)$ of $y^2 = x^3 - x$ (open dots) and the homothetic lattice $u\Lambda$ with $u = (1 + i)/2$ (filled dots), the lattice of $y^2 = x^3 + 4x$. The map $z \mapsto uz$ turns the shaded square of $\Lambda$ by $45$ degrees and shrinks it by $|u| = 1/\sqrt2$ onto the shaded square of $u\Lambda$.
:::

::: theorem thm:ctor-j-agree (The two j-invariants agree)
Let $E$ be an elliptic curve over $\mathbb{C}$, given by a Weierstrass equation. There is exactly one lattice $\Lambda$ with $g_2(\Lambda) = c_4/12$ and $g_3(\Lambda) = c_6/216$. The map
$$ \psi(z) = \left( \wp(z) - \frac{b_2}{12} , \ \frac{\wp'(z) - a_1x - a_3}{2} \right) \text{ with } x = \wp(z) - \frac{b_2}{12} , \qquad \psi(0) = O , $$
is a bijection from $\mathbb{C}/\Lambda$ onto $E(\mathbb{C})$ and an isomorphism of groups. Moreover $j(\Lambda) = j(E)$.
:::

::: proof
Existence. Since $\Delta \neq 0$, @thm:ell-uniformization gives a lattice $\Lambda$ with the invariants $g_2 = c_4/12$ and $g_3 = c_6/216$.

The bijection. By @prop:ell-torus-curve and @eq:ell-group-law, $\Phi(z) = (\wp(z), \wp'(z))$ is a bijection and an isomorphism of groups from $\mathbb{C}/\Lambda$ onto the curve @eq:ctor-g2-g3. The inverse of @eq:ctor-to-lattice, $x = X - b_2/12$ and $y = (Y - a_1x - a_3)/2$, maps that curve onto $E$, and $\psi$ is this map after $\Phi$. In projective coordinates the substitution is $[x : y : z] \mapsto [x + b_2z/12 : 2y + a_1x + a_3z : z]$, which fixes $O = [0 : 1 : 0]$ and maps lines to lines. The group law of @def:glaw-group uses only lines and $O$, so the substitution respects it.

The j-invariant. By @eq:ell-j and @eq:ctor-g2-g3,
$$ j(\Lambda) = 1728\,\frac{g_2^3}{g_2^3 - 27g_3^2} = 1728\,\frac{c_4^3/1728}{\Delta} = \frac{c_4^3}{\Delta} , $$
which is $j(E)$ by @eq:glaw-j.

Uniqueness. Let $\Lambda'$ be a second lattice with the same $g_2$ and $g_3$. Then $j(\Lambda') = j(\Lambda)$. Write $\Lambda = \omega_1\Lambda_\tau$ and $\Lambda' = \omega_1'\Lambda_{\tau'}$ with $\tau, \tau'$ in the upper half plane. Then $j(\tau) = j(\tau')$, so $\tau' = g\tau$ with $g \in \mathrm{SL}_2(\mathbb{Z})$ by @thm:ell-uniformization. By @prop:ell-similar-lattices, $\Lambda' = c\Lambda$ for some $c \neq 0$. Then $g_2 = c^{-4}g_2$ and $g_3 = c^{-6}g_3$.

If $g_2g_3 \neq 0$, then $c^4 = c^6 = 1$, so $c^2 = 1$ and $c = \pm 1$. Since $-\Lambda = \Lambda$, we get $\Lambda' = \Lambda$.

If $g_3 = 0$, then $g_2 \neq 0$ and $c^4 = 1$, so $c \in \{\pm 1, \pm i\}$. The square lattice $\Lambda_i$ has $i\Lambda_i = \Lambda_i$, so $g_3(\Lambda_i) = i^{-6}g_3(\Lambda_i) = -g_3(\Lambda_i)$. Hence $g_3(\Lambda_i) = 0$ and $j(\Lambda_i) = 1728 = j(\Lambda)$. As before, $\Lambda = d\Lambda_i$ for some $d \neq 0$. Then $i\Lambda = d\,i\Lambda_i = \Lambda$, so $c\Lambda = \Lambda$ for each of the four values of $c$.

If $g_2 = 0$, then $g_3 \neq 0$ and $c^6 = 1$. Let $\rho = e^{2\pi i/3}$. Since $\rho^2 = -1 - \rho$, the lattice $\Lambda_\rho$ has $\rho\Lambda_\rho = \Lambda_\rho$, and so $-\rho\Lambda_\rho = \Lambda_\rho$. The sixth roots of unity are the powers of $-\rho$. As in the case $g_3 = 0$, $g_2(\Lambda_\rho) = \rho^{-4}g_2(\Lambda_\rho)$ forces $g_2(\Lambda_\rho) = 0$, so $j(\Lambda_\rho) = 0 = j(\Lambda)$. Then $\Lambda = d\Lambda_\rho$ for some $d \neq 0$, and $c\Lambda = \Lambda$ for every $c$ with $c^6 = 1$.
:::

We call $\Lambda$ the lattice of $E$. Over $\mathbb{C}$ the curve is a torus, and from now on we move freely between a point $P \in E(\mathbb{C})$ and a $z \in \mathbb{C}/\Lambda$ with $\psi(z) = P$. For the lattice form itself $\psi$ is $\Phi$. For $y^2 + y = x^3 - x$ the map $\psi$ is $z \mapsto (\wp(z), (\wp'(z) - 1)/2)$, with the lattice of $g_2 = 4$ and $g_3 = -1$.

## Isomorphic curves

::: proposition prop:ctor-homothetic-iso (Isomorphic curves come from homothetic lattices)
Let $E$ and $E'$ be elliptic curves over $\mathbb{C}$ with lattices $\Lambda$ and $\Lambda'$. The following are equivalent:

1. $E$ and $E'$ are isomorphic over $\mathbb{C}$ by an admissible change of variables;
2. $j(E) = j(E')$;
3. $\Lambda$ and $\Lambda'$ are homothetic.

More precisely, if the change $[u, r, s, t]$ takes $E$ to $E'$, then $\Lambda' = u\Lambda$.
:::

::: proof
Statements 1 and 2 are equivalent by @thm:glaw-j-classifies, since $\mathbb{C}$ is algebraically closed of characteristic 0. By @thm:ctor-j-agree, $j(E) = j(\Lambda)$ and $j(E') = j(\Lambda')$. If $\Lambda' = c\Lambda$, then $j(\Lambda') = j(\Lambda)$ by @eq:ell-scaling. If $j(\Lambda) = j(\Lambda')$, the uniqueness step of the proof of @thm:ctor-j-agree gives $\Lambda' = c\Lambda$. So 2 and 3 are equivalent.

For the last claim, @prop:glaw-delta-scale gives $c_4' = u^{-4}c_4$ and $c_6' = u^{-6}c_6$. So the invariants of $E'$ are $u^{-4}g_2(\Lambda)$ and $u^{-6}g_3(\Lambda)$. By @eq:ell-scaling these are the invariants of $u\Lambda$. The lattice with given invariants is unique, so $\Lambda' = u\Lambda$.
:::

So the map $z \mapsto uz$ from $\mathbb{C}/\Lambda$ to $\mathbb{C}/u\Lambda$ is the change of variables seen on the tori, and $\wp(uz; u\Lambda) = u^{-2}\wp(z; \Lambda)$ by @eq:ell-scaling.

For example, $y^2 = x^3 - x$ and $y^2 = x^3 + 4x$ both have $j = 1728$. The change $x = u^2x'$, $y = u^3y'$ takes $y^2 = x^3 + ax$ to $y'^2 = x'^3 + (a/u^4)x'$. To go from $a = -1$ to $4$ we need $u^4 = -1/4$. With $u = (1 + i)/2$ we get $u^2 = i/2$ and $u^4 = -1/4$. So the two curves are isomorphic over $\mathbb{Q}(i)$, and their lattices differ by the factor $u$ (@fig:ctor-homothety). They are not isomorphic over $\mathbb{R}$, since $u^4 < 0$ has no real solution $u$.

## Computing the invariants

The lattice of a curve comes from the AGM in @sec:ctor-periods. The way back, from a basis of a lattice to $g_2$ and $g_3$, is a sum. The Eisenstein sums $G_4$ and $G_6$ converge slowly, since the terms of $G_4$ fall only like $|\omega|^{-4}$. Their expansions in $q = e^{2\pi i\tau}$ converge fast [@serre1973, Chapter VII]. For the lattice $\omega_1\Lambda_\tau$ they read
$$ g_2 = \frac{(2\pi/\omega_1)^4}{12}\Big(1 + 240\sum_{n \geq 1}\sigma_3(n)q^n\Big) , \qquad g_3 = \frac{(2\pi/\omega_1)^6}{216}\Big(1 - 504\sum_{n \geq 1}\sigma_5(n)q^n\Big) , $$ {#eq:ctor-q-series}
where $\sigma_k(n)$ is the sum of the $k$th powers of the divisors of $n$.

::: algorithm alg:ctor-invariants (The invariants of a curve and of a lattice)
Input: a Weierstrass equation $[a_1, a_2, a_3, a_4, a_6]$, or a basis $\omega_1, \omega_2$ of a lattice.
1. From the equation: $b_2, b_4, b_6 \gets a_1^2 + 4a_2, \ 2a_4 + a_1a_3, \ a_3^2 + 4a_6$
2. | $c_4 \gets b_2^2 - 24b_4$; $c_6 \gets -b_2^3 + 36b_2b_4 - 216b_6$
3. | return $g_2 = c_4/12$, $g_3 = c_6/216$ and $\Delta = g_2^3 - 27g_3^2$
4. From the lattice: reduce the basis until $\tau = \omega_2/\omega_1$ has $|\tau| \geq 1$ and $|\operatorname{Re}\tau| \leq \tfrac12$
5. | $q \gets e^{2\pi i\tau}$, so that $|q| \leq e^{-\pi\sqrt3} < 0.005$
6. | sum the two series of @eq:ctor-q-series until $n^6|q|^n < 10^{-18}$, and return $g_2$ and $g_3$
:::

After the reduction in step 4, $\operatorname{Im}\tau \geq \sqrt3/2$, which gives the bound on $|q|$. A dozen terms then reach the precision of a double. The package `torus` does both halves.

```go file=examples/T4/torus/torus.go region=invariants
// Invariants returns g2 = c4/12 and g3 = c6/216, the invariants of the
// lattice of c, and the discriminant g2^3 - 27 g3^2 = (c4^3 - c6^2)/1728.
func (c Curve) Invariants() (g2, g3, disc float64) {
    b2, b4, b6 := c.b()
    c4 := b2*b2 - 24*b4
    c6 := -b2*b2*b2 + 36*b2*b4 - 216*b6
    g2, g3 = c4/12, c6/216
    return g2, g3, g2*g2*g2 - 27*g3*g3
}
```

```go file=examples/T4/torus/lattice.go region=lattice
// LatticeInvariants returns g2 and g3 of the lattice Z w1 + Z w2. With
// tau = w2/w1 reduced and q = exp(2 pi i tau), it sums the q-series
// g2 = (2 pi/w1)^4 (1 + 240 sum sigma_3(n) q^n)/12 and
// g3 = (2 pi/w1)^6 (1 - 504 sum sigma_5(n) q^n)/216.
func LatticeInvariants(w1, w2 complex128) (g2, g3 complex128) {
    w1, w2 = reduce(w1, w2)
    q := cmplx.Exp(2i * math.Pi * w2 / w1) // |q| <= exp(-pi sqrt(3)) < 0.005
    var s3, s5 complex128
    qn := complex(1, 0)
    for n := 1; n < 100; n++ {
        qn *= q
        t := cmplx.Abs(qn) * math.Pow(float64(n), 6)
        if t < 1e-18 {
            break
        }
        s3 += complex(sigma(n, 3), 0) * qn
        s5 += complex(sigma(n, 5), 0) * qn
    }
    a := 2 * math.Pi / w1
    a2 := a * a
    g2 = a2 * a2 * (1 + 240*s3) / 12
    g3 = a2 * a2 * a2 * (1 - 504*s5) / 216
    return g2, g3
}
```

The test `TestAgainstN5` compares these sums with direct lattice sums from the package of N5. The test `TestSquareLattice` checks that $g_3 = 0$ for $\mathbb{Z} + \mathbb{Z}i$. The test `TestRoundTrip` feeds the basis that @sec:ctor-periods finds for five curves, among them $y^2 + y = x^3 - x$, back into the series. They return $g_2$ and $g_3$ within $10^{-11}$.

::: check chk:ctor-uniformization
1. Find $g_2$, $g_3$, $\Delta$ and $j$ of $y^2 = x^3 - 2$ from its $c_4$ and $c_6$.
2. Are the lattices of $y^2 = x^3 + 1$ and $y^2 = x^3 - 2$ homothetic? Over which field are the curves isomorphic?
3. If $\Lambda' = 2i\Lambda$, express $g_2(\Lambda')$ and $g_3(\Lambda')$ through $g_2(\Lambda)$ and $g_3(\Lambda)$.
:::
