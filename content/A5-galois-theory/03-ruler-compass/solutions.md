---
title: Solutions
---

## Check yourself

::: answer chk:rcc-rules
1. The perpendicular to the real axis at 1 meets the circle with centre 1 through 0 at $1 + i$ and $1 - i$. The circles with centres 0 and 1 of radius 1 meet at $\frac12 \pm \frac{\sqrt 3}{2}i$. The line through these two points meets the real axis at $\frac12$.
2. The circle with centre 0 through $z$ and the circle with centre 1 through $z$ meet at $z$ and $\bar z$, since both are symmetric in the real axis. If $z = \bar z$ is real, then $\bar z = z$ is constructible already. The line through 0 and $z$ meets the circle with centre 0 through $z$ at $z$ and $-z$.
3. Subtracting gives $x^2 - (x - 2)^2 = 0$, that is $4x - 4 = 0$. The common chord is the line $x = 1$. Then $y^2 = 3$, and the circles meet at $1 + i\sqrt 3$ and $1 - i\sqrt 3$.
:::

::: answer chk:rcc-field
1. For $i$: $a = 0$, $b = 1$, $r = 1$, so $x = y = \frac{1}{\sqrt 2}$ and $\sqrt i = \frac{1 + i}{\sqrt 2}$. For $-3 + 4i$: $r = 5$, so $x = \sqrt{1} = 1$ and $y = \sqrt 4 = 2$. Indeed $(1 + 2i)^2 = -3 + 4i$.
2. Put $y = x$ in $x^2 + y^2 = 2$: then $x^2 = 1$, and the meeting points are $1 + i$ and $-1 - i$. Their coordinates lie in $\mathbb{Q}$, so here the step has degree 1.
3. $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt 2, \sqrt{1 + \sqrt 2})$. Each step adjoins the square root of an element of the field below.
:::

::: answer chk:rcc-degree
1. $\sqrt[4]{3} = \sqrt{\sqrt 3}$ is constructible; it has degree 4, since $x^4 - 3$ is Eisenstein at 3. The number $\sqrt[5]{3}$ has degree 5 by Eisenstein, and 5 is not a power of 2, so it is not constructible.
2. A rational root would be an integer dividing 4. The values at $1, -1, 2, -2, 4, -4$ are $2, 6, 6, 2, 56, -48$. So the cubic has no rational root, it is irreducible, and its real root has degree 3. It is not constructible.
3. No. By @thm:rcc-wantzel the degree of a constructible number is a power of 2, and 12 is not.
:::

::: answer chk:rcc-trisect
1. Put $\theta = 40^\circ$. Then $\cos 3\theta = \cos 120^\circ = -\frac12$, so $4c^3 - 3c = -\frac12$ with $c = \cos 40^\circ$. Multiply by 2 and write $x = 2c$: $x^3 - 3x + 1 = 0$.
2. The angle of $45^\circ$ can be trisected, since $\cos 15^\circ = \frac{\sqrt 6 + \sqrt 2}{4}$ is constructible. The angle of $30^\circ$ cannot be trisected with ruler and compass. If $10^\circ$ were constructible, so would be its double $20^\circ$, against @prop:rcc-cos20.
3. $4 \cdot \frac{27}{64} - 3 \cdot \frac34 = \frac{27}{16} - \frac{36}{16} = -\frac{9}{16}$. So $\cos\theta = \frac34$ is rational, and $\theta$ is constructible, with $e^{i\theta} = \frac34 + \frac{\sqrt 7}{4}i$.
:::

::: answer chk:rcc-circle
1. A square with the area $\pi$ of the unit circle has a side $s$ with $s^2 = \pi$. If $s$ were constructible, then so would be $s \cdot s = \pi$, since the constructible numbers form a field.
2. Neither is constructible. If $\pi + \sqrt 2$ were constructible, so would be $\pi = (\pi + \sqrt 2) - \sqrt 2$. If $\pi^2$ were constructible, it would be algebraic, and then so would be $\pi$, a root of $x^2 - \pi^2$.
3. Yes. Each is a root of $ax^2 + bx + c$ with integers $a, b, c$. There are countably many such polynomials, and each has at most two roots.
:::

::: answer chk:rcc-polygons
1. $12 = 2^2 \cdot 3$, $20 = 2^2 \cdot 5$ and $51 = 3 \cdot 17$ have the form of @thm:rcc-polygon-necessary, and all three polygons are constructible. The 14-gon is not, since $14 = 2 \cdot 7$ and 7 is not a Fermat prime.
2. $e^{2\pi i/9}$ has degree $3 \cdot 2 = 6$, and $e^{2\pi i/25}$ has degree $5 \cdot 4 = 20$.
3. Put $y = 2^2$. Then $2^6 + 1 = y^3 + 1 = (y + 1)(y^2 - y + 1)$, so $5$ divides $65 = 5 \cdot 13$. With $y = 2^4$ the same identity gives $4097 = 17 \cdot 241$. Neither number is prime.
:::

::: answer chk:rcc-converse
1. The derivative $4x^3 - 1$ has one real zero, $x_0 = 4^{-1/3} \approx 0.63$. So $f$ falls until $x_0$ and rises after it, and $f(x_0) \approx -1.47 < 0$. Since $f$ tends to $+\infty$ at both ends, it has exactly two real roots.
2. Yes. As a quadratic in $x^2$ the roots are $x^2 = 2 \pm \sqrt 2$, so $x = \pm\sqrt{2 \pm \sqrt 2}$. These lie in a tower of two quadratic steps.
3. Every number of degree 2 is constructible, by the quadratic formula. Not every number of degree 8 is. Let $\beta = \sqrt\alpha$ with $\alpha$ the real root of @ex:rcc-quartic. If $\beta$ were constructible, so would be $\alpha = \beta^2$. And $\beta$ is a root of $x^8 - x^2 - 1$, which is irreducible over $\mathbb{Q}$.
:::

## Exercises

::: solution exr:rcc-sqrt-2-sqrt-3
$\left(\frac{\sqrt 6 + \sqrt 2}{2}\right)^2 = \frac{6 + 2 + 2\sqrt{12}}{4} = \frac{8 + 4\sqrt 3}{4} = 2 + \sqrt 3$. Both sides are positive, so they are equal.

For the construction, get $\sqrt 3$ as the height of the triangle on the segment from $-1$ to $1$ with sides 2. Add 2 to get $2 + \sqrt 3$. Then take its square root by the circle on a diameter of length $3 + \sqrt 3$, as in @fig:rcc-square-root. A tower is $\mathbb{Q} \subset \mathbb{Q}(\sqrt 3) \subset \mathbb{Q}(\sqrt 3, \sqrt{2 + \sqrt 3})$. By the identity, $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt 2, \sqrt 3)$ is another one.
:::

::: solution exr:rcc-which-polygons
The 6-gon, 10-gon and 15-gon are constructible, and the 9-gon and 18-gon are not, since 9 divides them.

- The 6-gon: bisect each arc of the triangle.
- The 10-gon: bisect each arc of the pentagon.
- The 15-gon: $\frac{2}{5} - \frac{1}{3} = \frac{1}{15}$. So the arc from the second corner of the pentagon back to the first corner of the triangle is one fifteenth of the circle.
:::

::: solution exr:rcc-cos-22
By the double angle formula, $\cos^2 22.5^\circ = \frac{1 + \cos 45^\circ}{2} = \frac{2 + \sqrt 2}{4}$, and $\cos 22.5^\circ > 0$. So $\cos 22.5^\circ = \frac12\sqrt{2 + \sqrt 2}$. It lies in the tower $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt 2, \sqrt{2 + \sqrt 2})$, so the angle is constructible.

With $c = \cos 22.5^\circ$, $(4c^2 - 2)^2 = 2$, so $c$ is a root of $8x^4 - 8x^2 + 1$. Put $y = 2x$; then $y^4 - 4y^2 + 2$ is Eisenstein at 2. So $c$ has degree 4.
:::

::: solution exr:rcc-golden
From @prop:rcc-pentagon, $2\cos 72^\circ = \frac{\sqrt 5 - 1}{2}$. So $1 + 2\cos 72^\circ = \frac{1 + \sqrt 5}{2} = \phi$. Then $\phi^2 = \frac{6 + 2\sqrt 5}{4} = \frac{3 + \sqrt 5}{2} = \phi + 1$. The tower is $\mathbb{Q} \subset \mathbb{Q}(\sqrt 5)$.
:::

::: solution exr:rcc-first-step
The line is the real axis $y = 0$. It meets the circle $x^2 + y^2 = 1$ at $\pm 1$, and the circle $(x - 1)^2 + y^2 = 1$ at 0 and 2. Subtracting the circle equations gives $2x - 1 = 0$, so the circles meet at $\frac12 \pm \frac{\sqrt 3}{2}i$. The new points are $-1$, $2$ and $\frac12 \pm \frac{\sqrt 3}{2}i$. Their coordinates lie in $\mathbb{Q}(\sqrt 3)$.

With $F = \mathbb{Q}$, @prop:rcc-new-point-degree predicts $F(\sqrt d)$ with $d \in \mathbb{Q}$. Here $d = 1$ for the first two meetings, which make rational points, and $d = 3$ for the third.
:::

::: solution exr:rcc-trisect-some
The angle of $30^\circ$ is constructible, with $\cos 30^\circ = \frac{\sqrt 3}{2}$, and this trisects $90^\circ$. The angle of $15^\circ$ is half of $30^\circ$, and it trisects $45^\circ$. If $\theta$ is constructible, then $\theta$ itself trisects $3\theta$.

For $\cos\varphi = \frac{11}{16}$, put $c = \frac{a}{4}$ in $4c^3 - 3c = \frac{11}{16}$. Multiplying by 16 gives $a^3 - 12a - 11 = 0$. Here $a = -1$ is a root, and
$$ a^3 - 12a - 11 = (a + 1)(a^2 - a - 11) . $$
So the three roots $c$ are $-\frac14$ and $\frac{1 \pm 3\sqrt 5}{8}$, all constructible. The roots of $4c^3 - 3c = \cos\varphi$ are the cosines of $\frac{\varphi}{3}$, $\frac{\varphi + 2\pi}{3}$ and $\frac{\varphi + 4\pi}{3}$. Numerically $\varphi \approx 46.57^\circ$, and $\cos(\varphi/3) = \frac{1 + 3\sqrt 5}{8} \approx 0.9635$. So the angle $\varphi/3$ is constructible, and $\varphi$ can be trisected.
:::

::: solution exr:rcc-nine-gon
The first part is the first item of the check in @sec:rcc-trisect. A rational root of $x^3 - 3x + 1$ would be $\pm 1$, and the values there are $-1$ and $3$. So the cubic is irreducible by @thm:irrt-degree-three, and $2\cos 40^\circ$ has degree 3.

If the regular 9-gon were constructible, then $e^{2\pi i/9}$ would be, and so would its real part $\cos 40^\circ$. Degree 3 is not a power of 2, so this is impossible. @lem:rcc-prime-power agrees: $e^{2\pi i/9}$ has degree $3 \cdot 2 = 6$, not a power of 2.
:::

::: solution exr:rcc-fourth-root
$\sqrt[4]{2} = \sqrt{\sqrt 2}$ lies in $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt[4]{2})$, so it is constructible. $\sqrt[3]{2}$ is not, by @thm:rcc-cube.

The sum $s = \sqrt[4]{2} + \sqrt[3]{2}$ is not constructible. If it were, then $s - \sqrt[4]{2} = \sqrt[3]{2}$ would be, since the constructible numbers form a field. The product $\sqrt[3]{2}\cdot\sqrt[3]{4} = \sqrt[3]{8} = 2$ is constructible. So a product or sum of numbers that are not constructible can be constructible.
:::

::: solution exr:rcc-cos-2pi-9
By @exr:rcc-nine-gon, $2\cos(2\pi/9)$ is a root of the irreducible cubic $x^3 - 3x + 1$. So $\cos(2\pi/9)$ has degree 3. By @lem:rcc-prime-power, $\zeta = e^{2\pi i/9}$ has degree 6.

Let $c = \cos(2\pi/9)$. Then $\zeta + \zeta^{-1} = 2c$, so $\zeta$ is a root of $x^2 - 2cx + 1$ over $\mathbb{Q}(c)$. Since $\zeta$ is not real and $\mathbb{Q}(c) \subset \mathbb{R}$, this quadratic is irreducible over $\mathbb{Q}(c)$. So $[\mathbb{Q}(\zeta) : \mathbb{Q}(c)] = 2$, and by the tower law $6 = 2 \cdot 3$.
:::

::: solution exr:rcc-quartic-tower
As a quadratic in $\beta^2$, $\beta^2 = 5 \pm 2\sqrt 6$. So $\beta = \pm\sqrt{5 \pm 2\sqrt 6}$ lies in the tower $\mathbb{Q} \subset \mathbb{Q}(\sqrt 6) \subset \mathbb{Q}(\sqrt 6, \sqrt{5 + 2\sqrt 6})$, for the sign $+$. For the sign $-$, use $\sqrt{5 - 2\sqrt 6}$ in place of $\sqrt{5 + 2\sqrt 6}$.

Since $(\sqrt 2 + \sqrt 3)^2 = 5 + 2\sqrt 6$, the four roots are $\pm\sqrt 2 \pm \sqrt 3$. The top of the tower is $\mathbb{Q}(\sqrt 2 + \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$, and its middle field is $\mathbb{Q}(\sqrt 6)$. The tower through $\mathbb{Q}(\sqrt 2)$ or $\mathbb{Q}(\sqrt 3)$ reaches the same top.
:::

::: solution exr:rcc-polygon-list
A loop over the package does it:

```text
for n := 3; n <= 300; n++ {
    if construct.PowerOfTwo(construct.Phi(n)) != construct.Constructible(n) {
        panic(n)
    }
}
```

The loop never panics, and the list has 37 entries, which is the test `TestPhiAgrees`:

- Up to 100: 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 24, 30, 32, 34, 40, 48, 51, 60, 64, 68, 80, 85, 96.
- From 101 to 300: 102, 120, 128, 136, 160, 170, 192, 204, 240, 255, 256, 257, 272.

The smallest odd entry above 100 is $255 = 3 \cdot 5 \cdot 17$. The next odd one is the prime 257.
:::

::: solution exr:rcc-lean-power-of-two
If 3 divides $2^n$, then 3 divides 2, since 3 is prime. That is false, and `omega` sees it:

```lean
example (n : ℕ) : ¬ (3 ∣ 2 ^ n) := by
  intro h
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
  omega
```

In @thm:rcc-cube this fact shows that the degree 3 of $\sqrt[3]{2}$ does not divide any $2^n$.
:::

::: solution exr:rcc-phi-power-two
Write $n = 2^k \prod p^{a}$ over the odd primes $p$ that divide $n$, with $p^a$ dividing $n$ exactly. Then
$$ \varphi(n) = \varphi(2^k)\prod p^{a - 1}(p - 1) , $$
and $\varphi(2^k)$ is 1 or $2^{k-1}$.

Suppose $\varphi(n)$ is a power of 2. Each factor $p^{a-1}(p - 1)$ is then a power of 2. The odd prime $p$ cannot divide it, so $a = 1$. And $p - 1 = 2^m$, so $p = 2^m + 1$. By part 1 of @exr:rcc-fermat-form, $m$ is a power of 2, and $p$ is a Fermat prime.

Conversely, if $n = 2^k p_1 \cdots p_r$ with distinct Fermat primes, then $\varphi(n) = \varphi(2^k)\prod(p_i - 1)$, a product of powers of 2.
:::

::: solution exr:rcc-trisect-criterion
1. The proofs of @prop:rcc-new-point-degree and @thm:rcc-tower never used that the bottom field is $\mathbb{Q}$. Replace $\mathbb{Q}$ by the real field $F$ that holds the coordinates of the starting points. The same argument shows that a constructible point lies over a tower of real quadratic extensions of $F$. Adjoining $i$ gives a tower over $F(i)$. Conversely, every element of such a tower is constructible from 0, 1 and $e^{i\varphi}$, by the same induction.
2. The angle $\varphi$ can be trisected exactly when $\cos(\varphi/3)$ is constructible from the starting points. It is a root of $g = 4x^3 - 3x - \cos\varphi \in F[x]$, by @eq:rcc-triple. If $g$ has a root in $F$, then $g$ is that linear factor times a quadratic, and all three roots are constructible. If $g$ has no root in $F$, it is irreducible over $F$, being a cubic. Then $\cos(\varphi/3)$ has degree 3 over $F$. Every element of a tower over $F(i)$ has degree over $F$ dividing $2^{n+1}$. So $\cos(\varphi/3)$ is not constructible from the starting points.
:::

::: solution exr:rcc-fermat-form
1. Suppose $m$ has an odd factor $q > 1$, and write $m = jq$. Put $y = 2^j$. Since $q$ is odd, $y + 1$ divides $y^q + 1 = 2^m + 1$. And $1 < y + 1 < 2^m + 1$, so $2^m + 1$ is not prime. Hence $m$ has no odd factor above 1, and it is a power of 2.
2. $5 \cdot 2^7 + 1 = 641$ and $5^4 + 2^4 = 625 + 16 = 641$. So mod 641, $5 \cdot 2^7 \equiv -1$. Raising to the fourth power, $5^4 \cdot 2^{28} \equiv 1$. Since $5^4 \equiv -2^4$, this gives $-2^{32} \equiv 1$, so 641 divides $2^{32} + 1$.
3. Let $F_k = 2^{2^k} + 1$. Then $F_0 F_1 \cdots F_{k-1} = F_k - 2$, by induction: $(F_k - 2)F_k = (2^{2^k} - 1)(2^{2^k} + 1) = F_{k+1} - 2$. So for $j < k$, a common divisor of $F_j$ and $F_k$ divides 2. All $F_k$ are odd, so they are coprime.
:::

::: solution exr:rcc-countable
A construction is a finite list of steps. Each step names two of the finitely many points made so far, and one of three moves. So the constructions of length $m$ are finitely many, and the constructions form a countable union of finite sets. Each construction makes finitely many points. So the constructible numbers are countable. Since $\mathbb{R}$ is not countable, some real number is not constructible.

Let $C$ be the field of constructible numbers. For each $n$, the number $\sqrt[2^n]{2}$ lies in $C$, as $n$ square roots of 2. It is a root of $x^{2^n} - 2$, which is irreducible by Eisenstein at 2. So $[C : \mathbb{Q}] \geq 2^n$ for every $n$, and $C$ is not a finite extension. Every element of $C$ lies in a tower of degree $2^n$, a finite extension, so it is algebraic.
:::

::: solution exr:rcc-wantzel
1. Let the chain be $r_1, \dots, r_n$, with $r_j^2 = d_j$ built by field operations from $r_1, \dots, r_{j-1}$. Put $K_j = \mathbb{Q}(r_1, \dots, r_j)$. Then $d_j \in K_{j-1}$, and $[K_j : K_{j-1}]$ is 1 or 2. The root lies in $K_n$, and $[K_n : \mathbb{Q}]$ divides $2^n$ by the tower law. The degree of the irreducible equation of the root is the degree of the root over $\mathbb{Q}$. It divides $[K_n : \mathbb{Q}]$, so it divides $2^n$.
2. $x^3 - 2$ has no rational root, so it is irreducible of degree 3, and 3 does not divide $2^n$. For $4x^3 - 3x - a$ with $a = \pm\frac{u}{16}$, put $y = 4x$. Then $y^3 - 12y \mp u = 0$. For $a = \pm\frac12, \pm\frac14, \pm\frac34$ the value $u$ is 8, 4 or 12. A rational root would be an integer dividing $u$, and trying each one shows there is none. For $a = \frac{11}{16}$, $y = -1$ is a root, and for $a = -\frac{11}{16}$, $y = 1$ is. This is @exr:rcc-trisect-some.
3. If the $p$-gon is constructible, then $e^{2\pi i/p}$ has degree $p - 1$ a power of 2, by @lem:rcc-prime-power. If the $p^2$-gon is constructible, then $e^{2\pi i/p^2}$ has degree $p(p - 1)$, which the odd prime $p$ divides. That is not a power of 2.
:::

::: solution exr:rcc-gauss
1. The list of @exr:rcc-polygon-list is the list of Gauss: each entry is a power of 2 times distinct primes among 3, 5, 17 and 257.
2. Gauss's claim is that the $n$-gon is constructible only for these $n$. That is the statement of @thm:rcc-polygon-necessary.
3. Let $\eta_0 = \sum_{k \in S}\zeta^k$ and $\eta_1$ the sum over the other eight nonzero residues. Since $1 + \zeta + \dots + \zeta^{16} = 0$, $\eta_0 + \eta_1 = -1$. The product $\eta_0\eta_1$ has 64 terms $\zeta^{s + t}$ with $s \in S$ and $t \notin S$. Since $-1 = 16 \in S$, $s + t \equiv 0$ never happens: $t = -s$ would be a square. Multiplying by a square $q$ maps the pairs with sum $r$ to pairs with sum $qr$. For a non-square $m$, the map $(s, t) \mapsto (mt, ms)$ sends them to pairs with sum $mr$. So each nonzero $r$ is the sum of $64/16 = 4$ pairs, and $\eta_0\eta_1 = 4\eta_0 + 4\eta_1 = -4$. Hence $\eta_0$ and $\eta_1$ are the roots of $x^2 + x - 4$. Numerically $\eta_0 \approx 1.562$ and $\eta_1 \approx -2.562$, which are $\frac{-1 \pm \sqrt{17}}{2}$.
:::
