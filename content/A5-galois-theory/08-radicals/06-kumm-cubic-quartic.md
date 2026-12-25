---
title: The cubic and the quartic again
---

The proof of Galois's criterion builds a formula from a chain of subgroups. For the cubic the chain is $S_3 \supset A_3 \supset 1$, and for the quartic it is $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$. This section follows both chains and finds the formulas of Cardano and Ferrari again, with each step of the formula matched to a step of the group.

## The cubic

Let $f = x^3 + px + q$ have distinct roots $x_1, x_2, x_3$. Their elementary symmetric polynomials (@def:splf-symmetric) are $e_1 = 0$, $e_2 = p$ and $e_3 = -q$. Put
$$ \delta = (x_1 - x_2)(x_1 - x_3)(x_2 - x_3) . $$
A permutation of the roots multiplies $\delta$ by its sign. So $\delta$ is fixed by $A_3$ and changes sign under the transpositions.

::: theorem thm:kumm-cubic (The cubic by resolvents)
Let $K$ have characteristic 0, and let $f = x^3 + px + q \in K[x]$ have distinct roots $x_1, x_2, x_3$ in a field that contains $\omega$. Put
$$ r_1 = x_1 + \omega x_2 + \omega^2 x_3, \qquad r_2 = x_1 + \omega^2 x_2 + \omega x_3 . $$
Then:

1. $r_1 r_2 = -3p$, $\ r_1^3 + r_2^3 = -27q$ and $r_1^3 - r_2^3 = 3(\omega - \omega^2)\delta$;
2. $\delta^2 = -4p^3 - 27q^2$, which lies in $K$;
3. $x_1 = (r_1 + r_2)/3$, $\ x_2 = (\omega^2 r_1 + \omega r_2)/3$ and $x_3 = (\omega r_1 + \omega^2 r_2)/3$.
:::

::: proof
1. Multiplying out and using $\omega + \omega^2 = -1$,
$$ r_1 r_2 = x_1^2 + x_2^2 + x_3^2 - (x_1x_2 + x_1x_3 + x_2x_3) = e_1^2 - 3e_2 = -3p , $$
since $e_1 = 0$ and $e_2 = p$. Next $r_1 + r_2 = 2x_1 - x_2 - x_3 = 3x_1$, so
$$ r_1^3 + r_2^3 = (r_1 + r_2)^3 - 3r_1r_2(r_1 + r_2) = 27x_1^3 + 27px_1 = -27q . $$
For the difference, $r_1^3 - r_2^3 = (r_1 - r_2)(r_1 - \omega r_2)(r_1 - \omega^2 r_2)$, and
$$ r_1 - r_2 = (\omega - \omega^2)(x_2 - x_3), \quad r_1 - \omega r_2 = (1 - \omega)(x_1 - x_2), \quad r_1 - \omega^2 r_2 = (1 - \omega^2)(x_1 - x_3) . $$
Since $(1 - \omega)(1 - \omega^2) = 2 - \omega - \omega^2 = 3$, the product is $3(\omega - \omega^2)\delta$.
2. From part 1, $(r_1^3 - r_2^3)^2 = (r_1^3 + r_2^3)^2 - 4(r_1r_2)^3 = 729q^2 + 108p^3$. Also $(\omega - \omega^2)^2 = \omega^2 - 2 + \omega = -3$, so $(r_1^3 - r_2^3)^2 = -27\delta^2$. Dividing by $-27$ gives $\delta^2 = -27q^2 - 4p^3$.
3. The sum $r_1 + r_2$ is $3x_1$. The other two follow in the same way from $1 + \omega + \omega^2 = 0$ and $x_1 + x_2 + x_3 = 0$.
:::

::: lean thm:kumm-cubic
:::

The theorem gives Cardano's formula with $u = r_1/3$ and $v = r_2/3$: then $uv = -p/3$ and $u^3 + v^3 = -q$, as in @prop:kumm-cardano. It also shows each step of the formula as a step of the group (@fig:kumm-cubic). Suppose $f$ is irreducible over $K$ with group $S_3$, and let $L$ be its splitting field.

- The first step adjoins $\delta = \sqrt{-4p^3 - 27q^2}$. It is fixed by $A_3$ and by nothing larger, so $K(\delta) = L^{A_3}$.
- The second step adjoins $\omega$, and the third adjoins the cube root $r_1$ of $(-27q + 3(\omega - \omega^2)\delta)/2$. The rotation $(1\,2\,3)$ sends $r_1$ to $\omega^2 r_1$, a Kummer step with group $A_3 \cong \mathbb{Z}/3$.
- Then $r_2 = -3p/r_1$ when $p \neq 0$, and part 3 gives all three roots.

::: figure fig:kumm-cubic {fig=a5-kumm-cubic width=0.95}
Left: the chain $S_3 \supset A_3 \supset 1$. Right: the tower $K \subset K(\delta) \subset L$ of a cubic with group $S_3$. Beside each step is the part of Cardano's formula that it takes: the square root $\delta$ of $-4p^3 - 27q^2$, then, after adjoining $\omega$, the cube root $r_1$ of $(-27q + 3(\omega - \omega^2)\delta)/2$, which reaches $L(\omega)$.
:::

Part 2 settles the sign question of @sec:kumm-radicals. In $\mathbb{C}$ with $\omega = (-1 + i\sqrt 3)/2$, the square root $d$ of Cardano's formula is $(r_1^3 - r_2^3)/54 = i\delta/(6\sqrt 3)$. If $p, q$ are real and the three roots are real and distinct, then $\delta$ is real and not 0. So $q^2/4 + p^3/27 = d^2 = -\delta^2/108 < 0$, and the formula passes through complex numbers. For $x^3 - 15x - 4$, $\delta^2 = 13500 - 432 = 13068$ and $q^2/4 + p^3/27 = -121$.

## The quartic

Let $f = x^4 + px^2 + qx + r$ have distinct roots $x_1, x_2, x_3, x_4$, so that $e_1 = 0$, $e_2 = p$, $e_3 = -q$ and $e_4 = r$. The sums of pairs
$$ s_1 = x_1 + x_2, \qquad s_2 = x_1 + x_3, \qquad s_3 = x_1 + x_4 $$
play the part of the resolvents. Since $x_1 + x_2 + x_3 + x_4 = 0$, the other sum in each pair is $-s_i$.

::: theorem thm:kumm-quartic (The quartic by a cubic)
Let $K$ have characteristic 0, and let $f = x^4 + px^2 + qx + r \in K[x]$ have distinct roots $x_1, \dots, x_4$. Put $\theta_i = -s_i^2$, so that $\theta_1 = (x_1 + x_2)(x_3 + x_4)$, $\theta_2 = (x_1 + x_3)(x_2 + x_4)$ and $\theta_3 = (x_1 + x_4)(x_2 + x_3)$. Then:

1. $\theta_1, \theta_2, \theta_3$ are distinct, and they are the roots of the cubic
$$ R(z) = z^3 - 2pz^2 + (p^2 - 4r)z + q^2 ; $$
2. $s_1s_2s_3 = -q$;
3. $x_1 = (s_1 + s_2 + s_3)/2$, $x_2 = (s_1 - s_2 - s_3)/2$, $x_3 = (-s_1 + s_2 - s_3)/2$ and $x_4 = (-s_1 - s_2 + s_3)/2$;
4. every permutation in $V_4 = \{e, (1\,2)(3\,4), (1\,3)(2\,4), (1\,4)(2\,3)\}$ fixes each $\theta_i$, and $S_4$ permutes the $\theta_i$ through a surjective homomorphism $S_4 \to S_3$ with kernel $V_4$.
:::

::: proof
1. Group the roots as $\{x_1, x_2\}$ and $\{x_3, x_4\}$, and let $s = s_1$, $a = x_1x_2$ and $b = x_3x_4$. Then
$$ f = (x^2 - sx + a)(x^2 + sx + b) = x^4 + (a + b - s^2)x^2 + s(a - b)x + ab , $$
so $p = a + b - s^2$, $q = s(a - b)$ and $r = ab$. Hence $s^2(a + b)^2 - s^2(a - b)^2 = 4abs^2$ reads
$$ s^2(p + s^2)^2 - q^2 = 4rs^2 . $$
With $t = s^2 = -\theta_1$ this is $t^3 + 2pt^2 + (p^2 - 4r)t - q^2 = 0$, that is, $R(\theta_1) = 0$. The other groupings give $R(\theta_2) = R(\theta_3) = 0$. Next, expanding gives
$$ \theta_1 - \theta_2 = -(x_1 - x_4)(x_2 - x_3) , $$
and in the same way the other differences are products of differences of roots. So the $\theta_i$ are distinct, and they are the three roots of the monic cubic $R$.
2. Since $x_2 + x_3 + x_4 = -x_1$, expanding gives $s_1s_2s_3 = x_1(x_2x_3 + x_2x_4 + x_3x_4) + x_2x_3x_4 = e_3 = -q$.
3. For example $s_1 - s_2 - s_3 = x_2 - x_1 - x_3 - x_4 = 2x_2$. The others are alike.
4. Each $\theta_i$ depends only on a splitting of $\{1, 2, 3, 4\}$ into two pairs, and there are three such splittings. A permutation of the four indices permutes the three splittings, and this gives a homomorphism $S_4 \to S_3$. Each element of $V_4$ maps every splitting to itself. The transposition $(1\,2)$ swaps the second and third splittings, and $(2\,3)$ swaps the first and the second. So the image is all of $S_3$, and the kernel has $24/6 = 4$ elements, so it is $V_4$.
:::

::: lean thm:kumm-quartic
:::

The numbers $x_1x_2 + x_3x_4 = p - \theta_1$, and the two like it, are the roots of a cubic that Chapter 10 calls the resolvent cubic. It differs from $R$ by the shift $z \mapsto p - z$, and @exr:kumm-lagrange-quartic finds it.

The theorem gives a radical tower that follows the chain $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$ (@fig:kumm-quartic). Suppose $f$ has group $S_4$, with splitting field $L$.

- Solve the cubic $R$ by @thm:kumm-cubic. Its square root step adjoins the product of the differences $\theta_i - \theta_j$, which is a product of the six differences $x_i - x_j$ by the proof of part 1. It is fixed by $A_4$. After $\omega$, its cube root step reaches a field that contains $K(\theta_1, \theta_2, \theta_3) = L^{V_4}$.
- Adjoin $s_1 = \sqrt{-\theta_1}$. It is fixed by $(1\,2)(3\,4)$, which generates a subgroup $\mathbb{Z}/2$ of $V_4$.
- Adjoin $s_2 = \sqrt{-\theta_2}$. Then $s_3 = -q/(s_1s_2)$ when $q \neq 0$, and part 3 gives the roots.

::: figure fig:kumm-quartic {fig=a5-kumm-quartic width=0.95}
Left: the chain $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$ with indices 2, 3, 2, 2. Right: the matching tower of fields for a quartic with group $S_4$. Beside each step is its part of the method: a square root and a cube root to solve the cubic $R$, then the square roots $s_1$ and $s_2$.
:::

Ferrari found the method in 1540 in another form. Complete the square:
$$ \Big(x^2 + \frac p2 + m\Big)^2 = 2mx^2 - qx + \Big(\frac p2 + m\Big)^2 - r . $$
The right side is a square in $x$ when its discriminant vanishes, $q^2 = 8m((p/2 + m)^2 - r)$. Dividing by 8 gives
$$ m^3 + pm^2 + \frac{p^2 - 4r}{4}m - \frac{q^2}{8} = 0 , $$
which is the cubic $R$ under $m = -\theta/2$. Take a root $m \neq 0$ of it, and put $s = \sqrt{2m}$ and $t = q/(2s)$. Then the right side is $(sx - t)^2$, and the quartic splits into two quadratics,
$$ x^2 - sx + \frac p2 + m + t = 0, \qquad x^2 + sx + \frac p2 + m - t = 0 . $$
Here $s^2 = 2m = -\theta$, so $s$ is one of the pair sums. If $q = 0$, the quartic is a quadratic in $x^2$ and needs no cubic.

::: algorithm alg:kumm-ferrari (Ferrari's method)
1. solve the cubic $m^3 + pm^2 + \frac{p^2 - 4r}{4}m - \frac{q^2}{8}$ and take its root $m$ of largest modulus
2. put $s \gets \sqrt{2m}$
3. if $s \neq 0$, put $t \gets q/(2s)$, and otherwise $t \gets \sqrt{p^2/4 - r}$
4. return the roots of $x^2 - sx + (p/2 + m + t)$ and of $x^2 + sx + (p/2 + m - t)$
:::

```go file=examples/A5/radicals/radicals.go region=ferrari
// the resolvent cubic 8m^3 + 8pm^2 + (2p^2 - 8r)m - q^2 = 0
ms := Cubic(p, (p*p-4*r)/4, -q*q/8)
m := ms[0]
for _, x := range ms[1:] {
    if cmplx.Abs(x) > cmplx.Abs(m) {
        m = x // a root m != 0, the largest one for accuracy
    }
}
s := cmplx.Sqrt(2 * m)
var t complex128 // then y^4 + py^2 + qy + r = (y^2 + p/2 + m)^2 - (sy - t)^2
if s != 0 {
    t = q / (2 * s)
} else {
    t = cmplx.Sqrt(p*p/4 - r) // q = 0, a quadratic in y^2
}
y := [4]complex128{}
// y^2 - sy + (p/2 + m + t) = 0 and y^2 + sy + (p/2 + m - t) = 0
y[0], y[1] = quadratic(-s, p/2+m+t)
y[2], y[3] = quadratic(s, p/2+m-t)
```

The root of largest modulus is not 0 unless $p = q = r = 0$. Taking it avoids dividing by a small $s$.

::: example ex:kumm-ferrari (A quartic by Ferrari's method)
Take $x^4 - 2x^2 - 8x - 3$, so $p = -2$, $q = -8$ and $r = -3$. The cubic of @thm:kumm-quartic is
$$ R(z) = z^3 + 4z^2 + 16z + 64 = (z + 4)(z^2 + 16) , $$
with roots $-4$ and $\pm 4i$. Take $\theta_1 = -4$, so $s_1 = 2$, and $\theta_2 = -4i$, so $s_2 = \sqrt 2(1 + i)$. Then $s_3 = -q/(s_1s_2) = 8/(2\sqrt 2(1 + i)) = \sqrt 2(1 - i)$. Part 3 gives
$$ x_1 = 1 + \sqrt 2, \quad x_2 = 1 - \sqrt 2, \quad x_3 = -1 + i\sqrt 2, \quad x_4 = -1 - i\sqrt 2 . $$
In Ferrari's form, $m = -\theta_1/2 = 2$, $s = 2$ and $t = -2$. The two quadratics are $x^2 - 2x - 1$ and $x^2 + 2x + 3$, and their product is the quartic.
:::

The test file of the package checks @ex:kumm-bombelli and @ex:kumm-ferrari. It also compares the formulas with roots found by Newton's method on several cubics and quartics, which is @exr:kumm-compute-formulas.

::: check chk:kumm-cubic-quartic
1. Compute $\delta^2$ for $x^3 - 3x + 1$, and check that it is a square in $\mathbb{Q}$. What does this say about the group?
2. Find the cubic $R$ of @thm:kumm-quartic for $x^4 + 4x^2 + 2$, and its roots.
3. Which elements of $S_4$ fix $s_1 = x_1 + x_2$?
:::
