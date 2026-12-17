---
title: Solutions
---

## Check yourself

::: answer chk:splf-roots
1. Over $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, so it splits. Over $\mathbb{F}_3$ it takes the values $1, 2, 2$ at $0, 1, 2$, so it has no root and does not split. Over $\mathbb{F}_5$, $2^2 = 4 = -1$, so $x^2 + 1 = (x - 2)(x - 3)$ splits.
2. Over $\mathbb{Q}$: $(x^2 - 2)(x^2 + 2)$. Over $\mathbb{Q}(\sqrt 2)$: $(x - \sqrt 2)(x + \sqrt 2)(x^2 + 2)$. Over $\mathbb{Q}(\sqrt 2, i)$: $(x - \sqrt 2)(x + \sqrt 2)(x - i\sqrt 2)(x + i\sqrt 2)$. It splits only over the last field.
3. If $f = ax^2 + bx + c$, the roots add up to $-b/a$, so the other root is $-b/a - \alpha$.
:::

::: answer chk:splf-kronecker
1. Squaring respects sums in characteristic 2, so $(\beta^2)^3 + \beta^2 + 1 = (\beta^3 + \beta + 1)^2 = 0$.
2. The irreducible factors are $x^2 - 2$ and $x^3 - 2$, so the first step has degree 2 or 3.
3. Any product of four linear factors, such as $(x - 1)(x - 2)(x - 3)(x - 4)$.
:::

::: answer chk:splf-splitting
1. $x^4 - 5x^2 + 6 = (x^2 - 2)(x^2 - 3)$, with splitting field $\mathbb{Q}(\sqrt 2, \sqrt 3)$ of degree 4.
2. $x^3 - 1 = (x - 1)(x^2 + x + 1)$ has the splitting field $\mathbb{Q}(\omega)$, and $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$ has $\mathbb{Q}(i)$. Both have degree 2.
3. No: $\pi$ is real and transcendental over $\mathbb{Q}$. Yes: $a + bi$ is a root of $x^2 - 2ax + a^2 + b^2 \in \mathbb{R}[x]$.
4. $1.532^2 = 2.347$, and $2.347 - 2 = 0.347$.
:::

::: answer chk:splf-extend
1. Four, one for each complex root of $x^4 - 2$. Two of them have image in $\mathbb{R}$, those that send $\sqrt[4]{2}$ to $\pm\sqrt[4]{2}$.
2. $f^\sigma = x^2 + ix - 1$.
3. Two: $\mathbb{F}_4 = \mathbb{F}_2(\alpha)$, and the minimal polynomial $x^2 + x + 1$ has the two roots $\alpha$ and $\alpha + 1$ in $\mathbb{F}_4$.
:::

::: answer chk:splf-unique
1. $f$ splits over $L$, and $L = K(\alpha_1, \dots, \alpha_n) \subseteq K(\alpha)(\alpha_1, \dots, \alpha_n) \subseteq L$. So $L$ is generated over $K(\alpha)$ by the roots of $f$.
2. Two: the identity and $\sqrt 2 \mapsto -\sqrt 2$. The bound $[\mathbb{Q}(\sqrt 2) : \mathbb{Q}] = 2$ is reached, though the roots of $(x^2 - 2)^2$ are not distinct. Distinct roots are enough for equality, but not needed.
3. Two: the identity and $\alpha \mapsto \alpha + 1$.
:::

::: answer chk:splf-automorphisms
1. The identity and complex conjugation $a + bi \mapsto a - bi$.
2. $\rho^2(\theta) = \omega^2\theta$, so $\rho^2(\theta^2) = \omega^4\theta^2 = \omega\sqrt[3]{4}$. And $\rho(\omega\theta) = \omega^2\theta$, so $\kappa\rho(\omega\theta) = \kappa(\omega^2\theta) = \omega\theta$.
3. No. It would send $2 = \sqrt 2 \cdot \sqrt 2$ to $2\sqrt 2 \cdot 2\sqrt 2 = 8$, but it fixes $2$.
:::

::: answer chk:splf-symmetric
1. $x^2y + xy^2 = xy(x + y) = e_1e_2$.
2. $p_1 = e_1 = 0$, $p_2 = e_1p_1 - 2e_2 = 2$, and $p_3 = e_1p_2 - e_2p_1 + 3e_3 = 3$.
3. $\operatorname{Res}(x^2 - 1, x^2 - 4) = g(1)g(-1) = (-3)(-3) = 9$.
4. No: swapping $y$ and $z$ gives $x^2 + y^2 + z^2 - xz$.
:::

## Exercises

::: solution exr:splf-x2-x-1
Over $\mathbb{Q}$ the roots are $\omega$ and $\omega^2 = \bar\omega$, so the splitting field is $\mathbb{Q}(\omega) = \mathbb{Q}(\sqrt{-3})$, of degree 2. Over $\mathbb{F}_2$ it is $\mathbb{F}_4$, of degree 2 (@ex:splf-kronecker-f2). Over $\mathbb{F}_3$, $(x - 1)^2 = x^2 - 2x + 1 = x^2 + x + 1$, since $-2 = 1$. So the polynomial splits over $\mathbb{F}_3$ with the double root 1.
:::

::: solution exr:splf-two-quadratics
The splitting field of $(x^2 - 2)(x^2 - 3)$ is $\mathbb{Q}(\sqrt 2, \sqrt 3)$, of degree 4. For $(x^2 - 2)(x^2 - 8)$ the roots are $\pm\sqrt 2$ and $\pm 2\sqrt 2$, all in $\mathbb{Q}(\sqrt 2)$, so the degree is 2. The second factor adds nothing, because $8 = 2 \cdot 2^2$ differs from 2 by a square.
:::

::: solution exr:splf-sum-squares
For $x^2 + y^2 + z^2$, the leading term $x^2$ gives $b = (2, 0, 0)$, and $x^2 + y^2 + z^2 - e_1^2 = -2e_2$. So $x^2 + y^2 + z^2 = e_1^2 - 2e_2$. For $x^2y^2 + x^2z^2 + y^2z^2$, the leading term $x^2y^2$ has $a = (2, 2, 0)$ and $b = (0, 2, 0)$. Since $e_2^2 = \sum x^2y^2 + 2xyz(x + y + z)$, the answer is $e_2^2 - 2e_1e_3$.

For $x^3 - 4x^2 + x + 6$, $e_1 = 4$ and $e_2 = 1$, so the sum of the squares of the roots is $16 - 2 = 14$. With the roots $-1, 2, 3$: $1 + 4 + 9 = 14$.
:::

::: solution exr:splf-aut-quadratic
A $\mathbb{Q}$-automorphism sends $\sqrt d$ to a root of $x^2 - d$, so to $\pm\sqrt d$. Both choices give automorphisms by @thm:splf-aut-bound, since $\mathbb{Q}(\sqrt d)$ is the splitting field of $x^2 - d$, of degree 2, with distinct roots. They are the identity and $a + b\sqrt d \mapsto a - b\sqrt d$. In the same way $\mathbb{F}_4$ is the splitting field of $x^2 + x + 1$ over $\mathbb{F}_2$, with the distinct roots $\alpha, \alpha + 1$, so $\operatorname{Aut}(\mathbb{F}_4/\mathbb{F}_2)$ has two elements. The map $\beta \mapsto \beta^2$ respects products, and sums since $2 = 0$. It is injective, and so bijective on a finite set. It sends $\alpha$ to $\alpha^2 = \alpha + 1$, so it is the element that is not the identity.
:::

::: solution exr:splf-x4-minus-2
1. $x^4 - 2$ is irreducible by Eisenstein at 2, so $[\mathbb{Q}(\delta) : \mathbb{Q}] = 4$. The field $\mathbb{Q}(\delta)$ lies in $\mathbb{R}$ and $i$ does not, so $x^2 + 1$ is the minimal polynomial of $i$ over $\mathbb{Q}(\delta)$. By the tower law the degree is $4 \cdot 2 = 8$.
2. The roots of $x^4 - 2$ are distinct, so $\lvert\operatorname{Aut}(L/\mathbb{Q})\rvert = 8$ by @thm:splf-aut-bound. Each $\sigma$ sends $\delta$ to a root of $x^4 - 2$ and $i$ to a root of $x^2 + 1$, and these values determine $\sigma$ (@prop:splf-roots-permuted). There are $4 \cdot 2 = 8$ pairs, so each pair occurs.
3. Two corners of the square are adjacent when their ratio is $\pm i$. If $\gamma'/\gamma = \pm i$, then $\sigma(\gamma')/\sigma(\gamma) = \sigma(\pm i) = \pm i$. So $\sigma$ keeps adjacent corners adjacent, and acts as a symmetry of the square. This gives an injective homomorphism into $D_4$, a group of order 8, so it is an isomorphism. The rotation is $\delta \mapsto i\delta$, $i \mapsto i$, and complex conjugation is a reflection.
:::

::: solution exr:splf-x6-minus-1
$x^6 - 1 = (x - 1)(x + 1)(x^2 + x + 1)(x^2 - x + 1)$, with the roots $\pm 1$, $\omega, \omega^2$ and $-\omega, -\omega^2$. All lie in $\mathbb{Q}(\omega)$, and the splitting field contains $\omega$. So it is $\mathbb{Q}(\omega)$, of degree 2.

For $x^6 + 3$, let $\gamma = \sqrt[6]{3}\,e^{\pi i/6}$. Then $\gamma^6 = 3e^{\pi i} = -3$, and $\gamma^3 = \sqrt 3\, i = \sqrt{-3}$. So $\omega = (-1 + \sqrt{-3})/2$ lies in $\mathbb{Q}(\gamma)$, and so do all sixth roots of unity $\pm 1, \pm\omega, \pm\omega^2$. The roots of $x^6 + 3$ are $\gamma$ times these, so the splitting field is $\mathbb{Q}(\gamma)$. It has degree 6, since $x^6 + 3$ is irreducible by Eisenstein at 3. One root gives all six.
:::

::: solution exr:splf-aut-fourth-root
Let $\delta = \sqrt[4]{2}$. A $\mathbb{Q}$-automorphism sends $\delta$ to a root of $x^4 - 2$ in $\mathbb{Q}(\delta) \subset \mathbb{R}$, so to $\pm\delta$. By @thm:splf-extension with $\alpha' = -\delta$, there is an isomorphism $\mathbb{Q}(\delta) \to \mathbb{Q}(-\delta) = \mathbb{Q}(\delta)$ with $\delta \mapsto -\delta$. So the group has order 2. The automorphism $\delta \mapsto -\delta$ sends $a + b\delta + c\delta^2 + d\delta^3$ to $a - b\delta + c\delta^2 - d\delta^3$. So it fixes exactly $\mathbb{Q}(\delta^2) = \mathbb{Q}(\sqrt 2)$.
:::

::: solution exr:splf-f2-cubic
1. $x^3 + x + 1$ takes the value 1 at 0 and at 1, so it has no root in $\mathbb{F}_2$. A cubic with no root is irreducible, so $[L : \mathbb{F}_2] = 3$ and $L$ has $2^3 = 8$ elements. By @ex:splf-kronecker-f2 its roots $\beta$, $\beta^2$ and $\beta^4 = \beta^2 + \beta$ are distinct and lie in $L$. So $L$ is the splitting field.
2. $\phi$ respects products, and sums since $(a + b)^2 = a^2 + b^2$ in characteristic 2. It is injective, hence bijective, and it fixes 0 and 1. The group $L^\times$ has order 7, so $\gamma^7 = 1$ for $\gamma \neq 0$, and $\phi^3(\gamma) = \gamma^8 = \gamma$ for every $\gamma$. Since $\phi(\beta) = \beta^2 \neq \beta$, $\phi$ has order 3. By @thm:splf-aut-bound the group has order at most 3, so it is $\{1, \phi, \phi^2\}$.
:::

::: solution exr:splf-newton-cubes
With $p_1 = e_1$ and $p_2 = e_1^2 - 2e_2$,
$$ p_3 = e_1p_2 - e_2p_1 + 3e_3 = e_1^3 - 3e_1e_2 + 3e_3 , $$
as in @ex:splf-sum-cubes. Then
$$ p_4 = e_1p_3 - e_2p_2 + e_3p_1 - 4e_4 = e_1^4 - 4e_1^2e_2 + 4e_1e_3 + 2e_2^2 - 4e_4 . $$
For $n = 3$ put $e_4 = 0$.
:::

::: solution exr:splf-resultant-sextic
A program in the module `examples` does it:

```text
f := poly.New(-2, 0, 1)
g := symmetric.Bivariate{poly.New(-3, 0, 0, 1), poly.New(0, 0, -3), poly.New(0, 3), poly.New(-1)}
h, err := symmetric.ResultantY(f, g)
```

It prints the coefficients $1, -36, 12, -6, -6, 0, 1$ from $y^0$ to $y^6$, which is the test `TestResultantSum`. By @prop:splf-resultant-sum with $\alpha = \sqrt 2$ and $\beta = \sqrt[3]{3}$, $h$ is monic with the root $\gamma = \sqrt 2 + \sqrt[3]{3}$. By @ex:fext-sqrt2-cbrt3, $\gamma$ has degree 6 over $\mathbb{Q}$. Its minimal polynomial divides $h$ and has the same degree, so it equals $h$. This is the polynomial of @exr:fext-sqrt2-cbrt3-minpoly, and $h$ is irreducible because a minimal polynomial is. The resultant needed one determinant of size 5 for each of 7 values of $y$, and no arithmetic in $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$.
:::

::: solution exr:splf-lean-algebraic
The theorem takes the two fields as explicit arguments:

```lean
example (K L : Type*) [Field K] [Field L] [Algebra K L] [FiniteDimensional K L] :
    Algebra.IsAlgebraic K L := by
  exact Algebra.IsAlgebraic.of_finite K L
```

A splitting field is finite by @prop:splf-degree-bound, so it is an algebraic extension, as @sec:splf-splitting says.
:::

::: solution exr:splf-extension-count
Let $L_k = K(\gamma_1, \dots, \gamma_k)$, so $L_0 = K$ and $L_r = L$. We show by induction on $k$ that there are at most $[L_k : K]$ homomorphisms $L_k \to M$ that fix $K$. For $k = 0$ there is one. Each homomorphism $\rho \colon L_k \to M$ restricts to one on $L_{k-1}$. Fix $\rho_0 \colon L_{k-1} \to M$; it is an isomorphism onto its image $\rho_0(L_{k-1})$. Let $m$ be the minimal polynomial of $\gamma_k$ over $L_{k-1}$. By @thm:splf-extension, the extensions of $\rho_0$ to $L_k = L_{k-1}(\gamma_k)$ correspond to the distinct roots of $m^{\rho_0}$ in $M$. So there are at most $\deg m = [L_k : L_{k-1}]$ of them. Hence the number for $L_k$ is at most $[L_{k-1} : K][L_k : L_{k-1}] = [L_k : K]$, by the tower law.
:::

::: solution exr:splf-uniqueness-tower
1. $f$ splits over $L$, and $L = K(\alpha_1, \dots, \alpha_n) \subseteq E(\alpha_1, \dots, \alpha_n) \subseteq L$.
2. The image $\sigma(E)$ is a field between $K$ and $L$, so by part 1, $L$ is a splitting field of $f$ over $E$ and over $\sigma(E)$. Since $f$ has coefficients in $K$, $f^\sigma = f$. Now apply @thm:splf-uniqueness to the isomorphism $\sigma \colon E \to \sigma(E)$, with $L$ in both roles.
3. Here $E = \mathbb{Q}(\sqrt[3]{2})$ and $[L : E] = 2$. The roots of $x^3 - 2$ are distinct, so part 3 of @thm:splf-uniqueness gives exactly two extensions. In the notation of @prop:splf-cbrt2-s3 they are $\rho$ and $\rho\kappa$.
:::

::: solution exr:splf-symmetric-induction
For $n = 1$ every polynomial in $x_1$ is a polynomial in $e_1 = x_1$. Let $n \geq 2$. Each homogeneous part of a symmetric polynomial is symmetric, so we may take $p$ homogeneous of degree $d$, and argue by induction on $d$. The case $d = 0$ is clear.

1. A permutation of $x_1, \dots, x_{n-1}$ fixes $p$ and commutes with setting $x_n = 0$, so $\bar p$ is symmetric. The $\bar e_k$ with $k < n$ are the elementary symmetric polynomials in $n - 1$ variables, and $\bar e_n = 0$. By induction on $n$, $\bar p = \bar q(\bar e_1, \dots, \bar e_{n-1})$, and keeping only the terms of weight $d$ in $\bar q$ we may assume that $\bar q(e_1, \dots, e_{n-1})$ is homogeneous of degree $d$.
2. $r = p - \bar q(e_1, \dots, e_{n-1})$ is symmetric and homogeneous of degree $d$, and setting $x_n = 0$ gives $\bar p - \bar p = 0$. So every monomial of $r$ contains $x_n$. Since $r$ is symmetric, every monomial contains each $x_i$, so $r = e_n r'$. The polynomial $r'$ is symmetric: $e_n\,\pi r' = \pi r = r = e_n r'$, and $e_n$ is not a zero divisor.
3. $r'$ is zero or homogeneous of degree $d - n < d$, so by induction it is a polynomial in the $e_k$. Then so is $p = \bar q(e_1, \dots, e_{n-1}) + e_n r'$.
:::

::: solution exr:splf-degree-divides
We prove by induction on $n$ that for every field $K$ and every $f \in K[x]$ of degree $n$, the splitting field $L$ has $[L : K] \mid n!$. For $n = 1$, $L = K$. Let $n \geq 2$.

If $f$ is irreducible, let $\alpha \in L$ be a root. Then $[K(\alpha) : K] = n$, and $L$ is a splitting field over $K(\alpha)$ of $f/(x - \alpha)$, of degree $n - 1$. By induction $[L : K(\alpha)]$ divides $(n - 1)!$, so $[L : K]$ divides $n \cdot (n - 1)! = n!$.

If $f = gh$ with $\deg g = k$ and $1 \le k < n$, let $E \subseteq L$ be generated over $K$ by the roots of $g$. It is a splitting field of $g$, so $[E : K] \mid k!$. And $L$ is generated over $E$ by the roots of $h$, so it is a splitting field of $h$ over $E$, and $[L : E] \mid (n - k)!$. So $[L : K]$ divides $k!\,(n - k)!$, which divides $n!$ because the binomial coefficient $\binom{n}{k}$ is an integer.
:::

::: solution exr:splf-sylvester
1. Let $\gamma = \alpha_i = \beta_j$. The polynomials $u = g/(x - \gamma)$ and $v = -f/(x - \gamma)$ have degrees $n - 1$ and $m - 1$, are not both zero, and satisfy $uf + vg = 0$. The rows of $S$ are the coefficient vectors of $x^{n-1}f, \dots, f$ and $x^{m-1}g, \dots, g$. So the coefficients of $u$ and $v$ give a nonzero linear dependence among the rows, and $\det S = 0$.
2. Over $\mathbb{Q}$, $\det S$ is a polynomial in the $\alpha_i$ and $\beta_j$ that vanishes when $\alpha_i = \beta_j$. So $\alpha_i - \beta_j$ divides it, by the factor theorem in the variable $\alpha_i$. The $mn$ factors $\alpha_i - \beta_j$ are irreducible and pairwise not associate, so their product divides $\det S$.
3. The entry of $S$ in row $r$ and column $c$ is a coefficient of degree $c - r$ in the roots, for the rows of $f$, and of degree $c - (r - n)$ for the rows of $g$. So each product in the expansion of $\det S$ has degree $\sum_c c - \sum_{r < n} r - \sum_{r < m} r$, which is $mn$. The product $\prod(\alpha_i - \beta_j)$ also has degree $mn$, so $\det S = c\prod(\alpha_i - \beta_j)$ with $c$ a constant. When every $\alpha_i = 0$, $f = x^m$, and the first $n$ rows of $S$ are unit vectors. Then $\det S$ is the determinant of a triangular block with $b_0$ on the diagonal, which is $b_0^m = (-1)^{mn}(\beta_1 \cdots \beta_n)^m$. The product takes the same value, and it is not zero, so $c = 1$. For $f$ and $g$ with leading coefficients $a$ and $b$, both sides gain the factor $a^nb^m$.
:::

::: solution exr:splf-lagrange
1. The 3-cycle $\alpha_1 \to \alpha_2 \to \alpha_3 \to \alpha_1$ sends $t$ to $\alpha_2 + \omega\alpha_3 + \omega^2\alpha_1 = \omega^2 t$, and $t'$ to $\omega t'$. The swap of $\alpha_2$ and $\alpha_3$ exchanges $t$ and $t'$. These generate $S_3$, so each permutation sends $t$ to $\omega^k t$ or $\omega^k t'$, and $t^3$ to $t^3$ or $t'^3$.
2. Expanding with $\omega + \omega^2 = -1$ gives $tt' = \sum\alpha_i^2 - \sum_{i<j}\alpha_i\alpha_j = p_2 - e_2 = e_1^2 - 3e_2 = -3p$. Since $e_1 = 0$, $t + t' = 2\alpha_1 - \alpha_2 - \alpha_3 = 3\alpha_1$. So
$$ t^3 + t'^3 = (t + t')^3 - 3tt'(t + t') = 27\alpha_1^3 + 27p\alpha_1 = 27(\alpha_1^3 + p\alpha_1) = -27q . $$
3. $t^3$ and $t'^3$ have the sum $-27q$ and the product $(tt')^3 = -27p^3$. So they are the roots of $z^2 + 27qz - 27p^3$, and $\alpha_1 = (t + t')/3$ with $t = \sqrt[3]{t^3}$ and $t' = -3p/t$. Lagrange's insight was that the expression $t^3$ takes only two values under $S_3$, so it satisfies a quadratic over $K$. Chapter 8 makes this the method of solution by radicals.
:::

::: solution exr:splf-newton-arithmetica
1. The sum is $p_m - e_1p_{m-1} + \dots + (-1)^ne_np_{m-n} = 0$, with $p_0 = n$. For $m = n$ the last term is $(-1)^n n\,e_n$, and for $m > n$ the terms with $e_k$, $k > n$, are zero. This is the identity for $p_m$.
2. Setting $x_{m+1} = \dots = x_n = 0$ turns each $e_k$ and $p_k$ into the same polynomial in $x_1, \dots, x_m$, and $e_k$ into 0 for $k > m$. So $P$ becomes the identity for $p_m$ in $m$ variables, which is 0 by part 1 with $n = m$.
3. Let $P \neq 0$ be symmetric of degree $m < n$, and $c\,x^a$ a term with $c \neq 0$. At most $m$ variables occur in $x^a$. A permutation moves them into $x_1, \dots, x_m$, and $P$ has the permuted term with the same coefficient $c$. Setting $x_{m+1}, \dots, x_n$ to 0 keeps that term, so the result is not 0.
4. With $e = (6, 11, 6)$ and $p_2, p_3, p_4 = 14, 36, 98$: $p_5 = 6 \cdot 98 - 11 \cdot 36 + 6 \cdot 14 = 276$ and $p_6 = 6 \cdot 276 - 11 \cdot 98 + 6 \cdot 36 = 794$. Directly, $1 + 32 + 243 = 276$ and $1 + 64 + 729 = 794$.
:::
