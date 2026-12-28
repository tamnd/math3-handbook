---
title: Solutions
---

## Check yourself

::: answer chk:dbak-opening
1. $\Lambda = 3\log2 - 2\log3 = \log\frac89 = -0.11778\ldots$ The quotient $\frac89$ is less than $1$, so it is on the left of $1$.
2. No. Take $\beta_1 = 1$ and $\beta_2 = \sqrt2$ with $\alpha_1 = 2$ and $\alpha_2 = 3$. The logarithms are linearly independent over $\mathbb{Q}$, as in @ex:dbak-three-logs. If the number were an algebraic $\beta$, then $-\beta \cdot 1 + \log2 + \sqrt2\log3 = 0$ would contradict @thm:dbak-homogeneous.
3. Take $\alpha = 2$ with the values $\log2$ and $\log2 + 2\pi i$. A relation $r\log2 + s(\log2 + 2\pi i) = 0$ with rational $r, s$ has the imaginary part $2\pi s = 0$, so $s = 0$ and then $r = 0$.
:::

::: answer chk:dbak-height
1. $-\frac{12}{18} = -\frac23$ in lowest terms, so $h = \log\max(2, 3) = \log3$ by @eq:dbak-height-rational.
2. From $x^2 = \frac12$ we get $2x^2 - 1$. Its roots $\pm\frac{\sqrt2}2$ are inside the unit circle, so $M = 2$ and $h = \frac12\log2$.
3. The step $\lvert P\rvert_v = 1$. If a prime number $p$ divides all coefficients, then $\lvert P\rvert_v < 1$ for the places $v$ over $p$. The finite places then give $r\log a$ plus a negative number, and the formula becomes false.
:::

::: answer chk:dbak-auxiliary
1. For $n = 3$ we have $\gamma_r(\lambda) = \lambda_r + \lambda_3\beta_r$. The vector $(1, 0, 1)$ gives $\gamma_1 = 1 + \beta_1$ and $\gamma_2 = \beta_2$, and $(0, 1, 0)$ gives $\gamma_1 = 0$ and $\gamma_2 = 1$. So
$$ \Phi(z_1, z_2) = \exp\bigl((1 + \beta_1)z_1\log\alpha_1 + \beta_2z_2\log\alpha_2\bigr) - \exp(z_2\log\alpha_2) . $$
2. For $m = (1, 0)$ each term gets the factor $\gamma_1(\lambda)$, which is $0$ for the second term. So $\varphi_m(l) = (1 + \beta_1)\alpha_1^l\alpha_3^l$. It is in $K$.
3. The equations have coefficients in $K$. Siegel's lemma over $K$ (@cor:dgsc-siegel-number-field) turns each of them into $d$ equations over $\mathbb{Q}$, and its exponent $dM/((L + 1)^n - dM)$ is at most $1$ only if there are at least $2dM$ unknowns.
:::

::: answer chk:dbak-extrapolation
1. $S_{16} = N^{1 + 16/16} = N^2$, so the exponent is $2$, and $T_{16}/N^2 = 2^{-16}$.
2. Only for an integer $l \geq 0$ is $e^{\ell(\lambda)l}$ a product of powers of the $\alpha_i$. Then $\varphi_m(l)$ is algebraic, and part 3 of @lem:dbak-values applies.
3. Then $L\rho = N^{2 - 1/(8n) + 1 + (J+2)/(8n)} = N^{3 + (J+1)/(8n)}$, but $ST$ is still about $N^{3 + J/(8n)}/2^{J+2}$. The bound for $f$ on the circle has a larger power of $N$ than the gain, so @eq:dbak-upper does not give a negative number. The step fails.
:::

::: answer chk:dbak-proof
1. We have $\ell(\mu) = \mu i\pi$ for $\mu \in \mathbb{Z}$. This is in $2\pi i\mathbb{Z}$ if and only if $\mu$ is even. So the group is $2\mathbb{Z}$, and $\tau = 2$ (or $-2$).
2. The rows for $l = 1, 2$ are $(2, 3)$ and $(4, 9)$. The determinant is $18 - 12 = 6$, and the formula gives $2 \cdot 3 \cdot (3 - 2) = 6$.
3. The many points are used when @lem:dbak-exponential separates the classes: it needs $(L + 1)^n \leq S_{J_1}$. The many derivatives are used in the step for one class: it needs the orders $ke_r$ for $k \leq L$, so $L \leq T_{J_1}$.
:::

::: answer chk:dbak-explicit
1. Only the factor $1 + \log B$ changes. It becomes $1 + 2\log B$, so the bound is multiplied by $\frac{1 + 2\log B}{1 + \log B}$. This is less than $2$.
2. Here $d = 1$ and $h(\frac{11}{10}) = \log11 = 2.3979\ldots$, while $\lvert\log1.1\rvert = 0.0953\ldots$ So $A = \log11$.
3. The numbers are multiplicatively dependent: $8 = 2^3$. For $b_1 = 3$ and $b_2 = 1$ the form $\log8 - 3\log2$ is $0$.
:::

::: answer chk:dbak-reduction
1. Solutions are excluded for $n \geq \log(Aq/\varepsilon)/\log B = \log_{10}20000 = 4.30\ldots$ So $n = 0, 1, 2, 3, 4$ remain.
2. We need $\varepsilon > 0$, and $\lVert\nu q\rVert \leq \frac12$. So $M\lVert\tau q\rVert$ must be less than $\frac12$. For the denominator $q$ of a convergent $\lVert\tau q\rVert < \frac1q$ (@thm:cfr-error), so $q > 6M$ gives $M\lVert\tau q\rVert < \frac16$.
3. In the linear form: $n \geq 13$ makes $\frac{9\lvert\psi\rvert^n}{c\sqrt5} < 0.01$. So the bracket in @eq:dbak-fibonacci is negative, $\Gamma \neq 0$, and $\lvert\Gamma\rvert < 1.01 \cdot 10^{-m}$.
:::

::: answer chk:dbak-uses
1. Both $n$ and $n + 1$ must be of the form $2^i3^j$. Up to $101$ these numbers are $1, 2, 3, 4, 6, 8, 9, 12, 16$, $18, 24, 27, 32, 36$, $48, 54, 64, 72, 81, 96$. The neighbors are $(1, 2)$, $(2, 3)$, $(3, 4)$ and $(8, 9)$. So $n = 1, 2, 3, 8$.
2. A polynomial with one root is $a(x - r)^k$, with $r$ rational. For $f = x^2$ and $n = 2^j$ the value $f(n) = 4^j$ has the largest prime factor $2$, which does not grow.
3. Here $x = 3$, $p = 2$, $y = 2$ and $q = 3$. Both hold: $p = 2$ divides $y = 2$, and $q = 3$ divides $x = 3$.
:::

## Exercises

::: solution exr:dbak-three-fifths
The place $5$ gives $\lvert\frac35\rvert_5 = 5$ and the term $\log5$. The place $3$ gives $\lvert\frac35\rvert_3 = \frac13$, and the infinite place gives $\frac35$. Both terms are $0$. So $h(\frac35) = \log5$.

The primitive minimal polynomial is $5x - 3$, with $M = 5\max(1, \frac35) = 5$. By @thm:dbak-height-mahler, $h = \log5$ again.
:::

::: solution exr:dbak-root-two
The primitive minimal polynomial is $x^2 - 2$, with the roots $\pm\sqrt2$. So $M = 2$ and $h(\sqrt2) = \frac12\log2$.

By part 2 of @prop:dbak-height-rules, $2h(\sqrt2) = h(2) = \log2$. This gives the same value.
:::

::: solution exr:dbak-height-zero
If $\alpha = 0$, then $h(\alpha) = 0$. If $\alpha^n = 1$ with $n \geq 1$, then $n\,h(\alpha) = h(1) = 0$ by part 2 of @prop:dbak-height-rules.

Conversely, let $\alpha \neq 0$ have degree $d$ and $h(\alpha) = 0$. All powers $\alpha^k$ with $k \geq 1$ are in $\mathbb{Q}(\alpha)$, so their degree is at most $d$, and $h(\alpha^k) = k\,h(\alpha) = 0$. By @thm:dbak-northcott there are only finitely many such numbers. So $\alpha^j = \alpha^k$ for some $j < k$, and $\alpha^{k-j} = 1$.
:::

::: solution exr:dbak-mahler-quadratic
The roots are $2 \pm \sqrt3$, that is, $3.7320\ldots$ and $0.2679\ldots$ So $M = 2 + \sqrt3 = 3.7320\ldots$ The polynomial is irreducible, because its roots are irrational. By @thm:dbak-height-mahler both roots have the height $\frac12\log(2 + \sqrt3) = 0.65847\ldots$
:::

::: solution exr:dbak-height-inverse
Let $\alpha \neq 0$ have degree $d$ and the primitive minimal polynomial $P = a_d(x - \alpha_1)\cdots(x - \alpha_d)$ with $\alpha_1 = \alpha$. No root is $0$, because $P$ is irreducible and $\alpha \neq 0$. So $a_0 = P(0) = a_d\prod(-\alpha_i) \neq 0$. The reversed polynomial is
$$ P^*(x) = x^dP\Bigl(\frac1x\Bigr) = a_d\prod_{i=1}^d(1 - \alpha_ix) = a_0\prod_{i=1}^d\Bigl(x - \frac1{\alpha_i}\Bigr) . $$
It has the coefficients of $P$ in the reverse order. So they are coprime integers, and $P^*$ has the degree $d$ and the root $\frac1\alpha$. As $\mathbb{Q}(\frac1\alpha) = \mathbb{Q}(\alpha)$, the number $\frac1\alpha$ has degree $d$. Hence $\pm P^*$ is the primitive minimal polynomial of $\frac1\alpha$. Now
$$ M(P^*) = \lvert a_0\rvert\prod_i\max\Bigl(1, \frac1{\lvert\alpha_i\rvert}\Bigr) = \lvert a_d\rvert\prod_i\lvert\alpha_i\rvert\max\Bigl(1, \frac1{\lvert\alpha_i\rvert}\Bigr) = \lvert a_d\rvert\prod_i\max(\lvert\alpha_i\rvert, 1) = M(P) . $$
By @thm:dbak-height-mahler, $h(\frac1\alpha) = \frac1d\log M(P^*) = \frac1d\log M(P) = h(\alpha)$.

In Mathlib the absolute logarithmic height is `NumberField.absLogHeight₁`. It uses the field $\mathbb{Q}(x)$ and the height `Height.mulHeight₁` on it, and it is defined for elements of any field of characteristic $0$, with the value $0$ for transcendental elements. The proof uses $\mathbb{Q}(x^{-1}) = \mathbb{Q}(x)$ and the rule `Height.mulHeight₁_inv` in this field. The first lemma moves the height from $\mathbb{Q}(x^{-1})$ to an equal field.

```lean
import Mathlib.NumberTheory.Height.NumberField

open NumberField IntermediateField

theorem absMulHeight₁_eq_of_adjoin_eq {K : Type*} [Field K] [CharZero K] (x y : K)
    (hx : IsIntegral ℚ x) (F : IntermediateField ℚ K) [NumberField F]
    (hF : ℚ⟮x⟯ = F) (hy : y ∈ F) (hyx : y = x) :
    absMulHeight₁ x =
      (Height.mulHeight₁ (⟨y, hy⟩ : F)) ^ (Module.finrank ℚ F : ℝ)⁻¹ := by
  subst hF
  subst hyx
  unfold absMulHeight₁
  rw [dite_eq_left_of_eq_true (eq_true hx)]
  rfl

theorem absLogHeight₁_inv {K : Type*} [Field K] [CharZero K] (x : K) :
    absLogHeight₁ x⁻¹ = absLogHeight₁ x := by
  unfold absLogHeight₁
  congr 1
  by_cases hx : IsIntegral ℚ x
  · have : FiniteDimensional ℚ ℚ⟮x⟯ := adjoin.finiteDimensional hx
    have : NumberField ℚ⟮x⟯ := {}
    have hmem : x ∈ ℚ⟮x⟯ := mem_adjoin_simple_self ℚ x
    have hF : ℚ⟮x⁻¹⟯ = ℚ⟮x⟯ := by
      apply le_antisymm
      · rw [adjoin_simple_le_iff]
        exact inv_mem hmem
      · rw [adjoin_simple_le_iff]
        have h := inv_mem (mem_adjoin_simple_self ℚ x⁻¹)
        rwa [inv_inv] at h
    rw [absMulHeight₁_eq_of_adjoin_eq x⁻¹ x⁻¹ hx.inv ℚ⟮x⟯ hF (inv_mem hmem) rfl,
      absMulHeight₁_eq_of_adjoin_eq x x hx ℚ⟮x⟯ rfl hmem rfl]
    congr 1
    exact Height.mulHeight₁_inv (⟨x, hmem⟩ : ℚ⟮x⟯)
  · have hx' : ¬ IsIntegral ℚ x⁻¹ := fun h => hx (by simpa using h.inv)
    unfold absMulHeight₁
    rw [dite_eq_right_of_eq_false (eq_false hx), dite_eq_right_of_eq_false (eq_false hx')]
```
:::

::: solution exr:dbak-largest-coefficient
(1) Write $P = a_d(x - \alpha_1)\cdots(x - \alpha_d)$. The coefficient of $x^{d-k}$ is $\pm a_d$ times the sum of the $\binom dk$ products of $k$ roots. A product of $k$ roots has an absolute value of at most $\prod_i\max(1, \lvert\alpha_i\rvert)$. So the coefficient is at most $\binom dkM(P) \leq \binom{d}{\lfloor d/2\rfloor}M(P)$ in absolute value. For $P = (x + 1)^d$ we have $M(P) = 1$, and the coefficient of $x^{\lfloor d/2\rfloor}$ is $\binom{d}{\lfloor d/2\rfloor}$. So equality holds.

(2) Let $\lvert a\rvert = 1$. With $w = z/a$ we have $\lvert z - a\rvert = \lvert w - 1\rvert$, and $w$ runs over the unit circle with $z$. So the mean is
$$ I = \int_0^1\log\lvert e^{2\pi it} - 1\rvert\,dt = \int_0^1\log(2\sin\pi t)\,dt . $$
The integral exists: for $0 < t \leq \frac12$ we have $\sin\pi t \geq 2t$, so the integrand lies between $\log4t$ and $\log2$, and the other half is the same by the symmetry $t \mapsto 1 - t$. From $2\sin\pi t = 2\sin\frac{\pi t}2 \cdot 2\cos\frac{\pi t}2$,
$$ I = \int_0^1\log\Bigl(2\sin\frac{\pi t}2\Bigr)dt + \int_0^1\log\Bigl(2\cos\frac{\pi t}2\Bigr)dt . $$
With $t = 2u$ the first integral is $2\int_0^{1/2}\log(2\sin\pi u)\,du = I$, by the symmetry. With $t = 1 - s$ the second one becomes the first one. So $I = 2I$, and $I = 0$.

Now the mean of $\log\lvert z - a\rvert$ is $\log\max(1, \lvert a\rvert)$ for every $a$. Add over the roots of $P$: this proves @eq:dbak-jensen. On the unit circle $\lvert P(z)\rvert \leq \sum_j\lvert a_j\rvert = L(P)$. So the mean of $\log\lvert P\rvert$ is at most $\log L(P)$, that is, $M(P) \leq L(P)$.
:::

::: solution exr:dbak-height-sum
Let $\sigma = \alpha_1 + \dots + \alpha_k$, and let $K$ of degree $m$ contain all $\alpha_i$. For a finite place $v$ the ultrametric inequality gives $\lvert\sigma\rvert_v \leq \max_i\lvert\alpha_i\rvert_v$, so $\max(1, \lvert\sigma\rvert_v) \leq \prod_i\max(1, \lvert\alpha_i\rvert_v)$. For an embedding $\tau$ of $K$,
$$ \lvert\tau(\sigma)\rvert \leq k\max_i\lvert\tau(\alpha_i)\rvert \leq k\prod_i\max(1, \lvert\tau(\alpha_i)\rvert) . $$
So in @eq:dbak-infinite-part each of the $m$ embeddings gives at most $\log k$ more than the sum of the terms of the $\alpha_i$. Divide by $m$.

The number $\log k$ cannot be smaller. For $\alpha_1 = \dots = \alpha_k = 1$ the left side is $h(k) = \log k$, and $h(1) = 0$.
:::

::: solution exr:dbak-degree-one
The numbers of degree $1$ are the rational numbers. By @eq:dbak-height-rational the condition for $\frac pq$ in lowest terms is $\lvert p\rvert \leq 10$ and $q \leq 10$. The positive ones are the fractions $\frac pq$ with $1 \leq p, q \leq 10$ and $\gcd(p, q) = 1$. For $\max(p, q) = k$ there are $\Phi(k)$ fractions with $p = k$ and $\Phi(k)$ with $q = k$, where $\Phi$ is Euler's function, and $\frac11$ is counted twice. So there are
$$ 2(\Phi(1) + \dots + \Phi(10)) - 1 = 2 \cdot 32 - 1 = 63 $$
positive numbers. With the $63$ negative ones and $0$ there are $127$.
:::

::: solution exr:dbak-trivial
The number $2^a$ is even and $3^b$ is odd, so $\lvert2^a - 3^b\rvert \geq 1$. Divide by $3^b$: with $\Lambda = a\log2 - b\log3$ we get $\lvert e^\Lambda - 1\rvert \geq 3^{-b}$.

Suppose that $\lvert\Lambda\rvert \leq \frac12 3^{-b}$. Then $\lvert\Lambda\rvert \leq \frac16$, and $\lvert e^x - 1\rvert \leq \lvert x\rvert e^{\lvert x\rvert}$ gives
$$ \lvert e^\Lambda - 1\rvert \leq \frac12 3^{-b}e^{1/6} < 0.6 \cdot 3^{-b} . $$
This contradicts the first inequality. So $\lvert\Lambda\rvert > \frac12 3^{-b}$.
:::

::: solution exr:dbak-integral
Partial fractions give
$$ \frac1{1 + x^3} = \frac{1}{3(1 + x)} - \frac{2x - 1}{6(x^2 - x + 1)} + \frac{1}{2(x^2 - x + 1)} . $$
On $[0, 1]$ the first term gives $\frac13\log2$. The second one gives $-\frac16\log(x^2 - x + 1)$, which is $0$ at both ends. With $x^2 - x + 1 = (x - \frac12)^2 + \frac34$ the third term gives
$$ \frac12 \cdot \frac2{\sqrt3}\Bigl[\arctan\frac{2x - 1}{\sqrt3}\Bigr]_0^1 = \frac1{\sqrt3} \cdot \frac\pi3 = \frac{\pi\sqrt3}9 . $$
So the integral is $\frac13\log2 + \frac{\pi\sqrt3}9 = 0.835649\ldots$ Take $\log(-1) = i\pi$. Then $\pi = -i\log(-1)$, and the integral is
$$ \frac13\log2 - \frac{i\sqrt3}9\log(-1) , $$
a linear form in logarithms with algebraic coefficients. It is positive, so it is not $0$. By @cor:dbak-products it is transcendental.
:::

::: solution exr:dbak-pi-log-two
With $\log(-1) = i\pi$ we have $\pi + \log2 = -i\log(-1) + 1 \cdot \log2$. The coefficients $-i$ and $1$ are algebraic, and the number is positive. By @cor:dbak-products it is transcendental.
:::

::: solution exr:dbak-reduction-fails
For an integer $k$ and a real $x$ we have $\lVert kx\rVert \leq \lvert k\rvert\lVert x\rVert$: if $x = p + e$ with an integer $p$ and $\lvert e\rvert = \lVert x\rVert$, then $kx = kp + ke$. Adding the integer $aq$ does not change the distance. So
$$ \lVert\nu q\rVert = \lVert aq + b\tau q\rVert = \lVert b\tau q\rVert \leq \lvert b\rvert\lVert\tau q\rVert \leq M\lVert\tau q\rVert , $$
and $\varepsilon \leq 0$.

If $-M \leq b \leq 0$, then $n = -b$ and $m = a$ give $n\tau - m + \nu = -b\tau - a + a + b\tau = 0$. This is a true solution with $0 \leq n \leq M$, for every $A$ and $B$. No lemma can exclude it.
:::

::: solution exr:dbak-powers-diverge
By @thm:dbak-quantitative (stated) with $\alpha_1 = 2$, $\alpha_2 = 3$ and the real logarithms there is a computable $C > 0$ with $\lvert\Lambda\rvert > B^{-C}$ for $\Lambda = a\log2 - b\log3 \neq 0$ and $\max(a, b) \leq B$. If $a = 0$ or $b = 0$, then $\lvert2^a - 3^b\rvert$ is $3^b - 1$ or $2^a - 1$, and the claim is true. So let $a, b \geq 1$ and $B = \max(a, b) \geq 2$. Then $\Lambda \neq 0$.

Let $X = \max(2^a, 3^b)$. The smaller power is $Xe^{-\lvert\Lambda\rvert}$, so $\lvert2^a - 3^b\rvert = X(1 - e^{-\lvert\Lambda\rvert})$. For $0 < x \leq 1$ we have $1 - e^{-x} \geq x - \frac{x^2}2 \geq \frac x2$, and for $x > 1$ we have $1 - e^{-x} > \frac12$. Also $X \geq 2^B$. Hence
$$ \lvert2^a - 3^b\rvert \geq \frac12 X\min(1, \lvert\Lambda\rvert) > \frac12 2^BB^{-C} . $$
The right side tends to $\infty$ with $B$. The result is effective: for a given $K$ we can compute $B_0$ with $\lvert2^a - 3^b\rvert > K$ for $\max(a, b) \geq B_0$.
:::

::: solution exr:dbak-constant-shape
Part 3 of @prop:dbak-height-rules gives $\log\lvert\alpha\rvert \geq -d\,h(\alpha)$. Apply it also to $\frac1\alpha$, with $h(\frac1\alpha) = h(\alpha)$: then $\log\lvert\alpha\rvert \leq d\,h(\alpha)$. So $\lvert\log\alpha_n\rvert \leq d\,h(\alpha_n)$, and we can take
$$ A_n = \max(d\,h(\alpha_n), 0.16) \leq d\max(1, h(\alpha_n)) . $$
The other $A_i$ are fixed. So @eq:dbak-matveev gives the claim with
$$ C = 1.4 \cdot 30^{n+3} \cdot n^{4.5} \cdot d^3(1 + \log d)A_1\cdots A_{n-1} , $$
which does not depend on $\alpha_n$ and the $b_i$.

For $\alpha_n = \alpha^k$ and $b_n = 1$ the height is $h(\alpha^k) = k\,h(\alpha)$, and the bound has the factor $k$. For $\alpha_n = \alpha$ and $b_n = k$ the factor is $\max(1, h(\alpha))$, and $k$ enters only through $1 + \log B$ with $B \geq k$. For large $k$ the second reading is much better: $\log k$ in place of $k$.
:::

::: solution exr:dbak-nonreciprocal
Let $a_d$ be the leading coefficient and $a_0 = P(0)$. Then $M(P) \geq \lvert a_d\rvert$. As in the solution of @exr:dbak-height-inverse, $M(P^*) = M(P)$, and $P^*$ has the leading coefficient $a_0$, so $M(P) \geq \lvert a_0\rvert$. If $\lvert a_d\rvert \geq 2$ or $\lvert a_0\rvert \geq 2$, then $M(P) \geq 2 > \frac{\sqrt5}2$. So let $\lvert a_d\rvert = \lvert a_0\rvert = 1$. Replacing $P$ by $-P$ changes nothing, so let $a_d = 1$. Then $P = \prod(x - \alpha_i)$, $P^*(z) = \prod(1 - \alpha_iz)$ and $\prod\lvert\alpha_i\rvert = 1$.

*The power series.* $P^*$ has integer coefficients and $P^*(0) = 1$. So $1/P^*$ is a power series with integer coefficients, and so is $f = a_0P/P^*$. Its constant term is $a_0^2 = 1$. If $f = 1$, then $P^* = a_0P = \pm P$, which is excluded. So $f = 1 + a_kz^k + \dots$ with $k \geq 1$ and an integer $a_k \neq 0$.

*The quotient.* The roots come in conjugate pairs, because $P$ is real. So a product of the factors $1 - \alpha_iz$ over a set of roots that is closed under conjugation does not change if $\alpha_i$ is replaced by $\overline{\alpha_i}$. For $\lvert\alpha\rvert = 1$ we have $1 - \alpha z = -\alpha(z - \overline\alpha)$, so the roots on the circle give a constant $\kappa = \prod(-\alpha_i)$ with $\lvert\kappa\rvert = 1$ in $P^*/P$. Put
$$ g(z) = \frac{a_0}\kappa\prod_{\lvert\alpha_i\rvert < 1}\frac{z - \alpha_i}{1 - \overline{\alpha_i}z}, \qquad h(z) = \prod_{\lvert\alpha_i\rvert > 1}\frac{1 - \overline{\alpha_i}z}{z - \alpha_i} . $$
Then $f = g/h$ near $0$. Both functions are holomorphic in a disk of radius larger than $1$, and on the unit circle $\lvert1 - \overline\alpha z\rvert = \lvert\overline z - \overline\alpha\rvert = \lvert z - \alpha\rvert$, so $\lvert g\rvert = \lvert h\rvert = 1$ there. At $0$,
$$ \lvert g(0)\rvert = \prod_{\lvert\alpha_i\rvert < 1}\lvert\alpha_i\rvert = \prod_{\lvert\alpha_i\rvert > 1}\frac1{\lvert\alpha_i\rvert} = \lvert h(0)\rvert = \frac1{M(P)} , $$
because $\prod\lvert\alpha_i\rvert = 1$.

*The coefficients.* Write $g = \sum g_jz^j$ and $h = \sum h_jz^j$. From $g = fh$ we get $g_j = h_j$ for $j < k$ and $g_k = h_k + a_kh_0$. As $\lvert a_k\rvert \geq 1$, $\lvert g_k - h_k\rvert \geq \lvert h_0\rvert = \frac1M$, so one of $\lvert g_k\rvert, \lvert h_k\rvert$ is at least $\frac1{2M}$. For this function $u$, Parseval's formula gives
$$ \lvert u_0\rvert^2 + \lvert u_k\rvert^2 \leq \sum_j\lvert u_j\rvert^2 = \int_0^1\lvert u(e^{2\pi it})\rvert^2\,dt = 1 . $$
So $\frac1{M^2} + \frac1{4M^2} \leq 1$, and $M(P) \geq \frac{\sqrt5}2$.
:::

::: solution exr:dbak-alternating
*The equation.* Let $N$ have $m \geq 2$ digits $abab\dots$ with $a \neq b$ and $a \geq 1$, and let $w = 10a + b$. If $m$ is even, then $N = w\frac{10^m - 1}{99}$. If $m$ is odd, then $N = 10w\frac{10^{m-1} - 1}{99} + a$. In both cases
$$ 99N = w \cdot 10^m - w', \qquad w' = w \ (m \text{ even}), \quad w' = 10b + a \ (m \text{ odd}) . $$
Let $F_n = N$. With $\sqrt5F_n = \varphi^n - \psi^n$ we get
$$ \Gamma = \varphi^n10^{-m}\frac{99}{w\sqrt5} - 1 = 10^{-m}\Bigl(\frac{99\psi^n}{w\sqrt5} - \frac{w'}w\Bigr) . $$
For $n \geq 8$ we have $\frac{99}{\sqrt5}\varphi^{-8} = 0.942\ldots < 1 \leq w'$, so $\Gamma \neq 0$. The quotient $\frac{w'}w$ is at most $\frac{91}{19}$, so $\lvert\Gamma\rvert < 5 \cdot 10^{-m}$. From $10^m > F_n > (\varphi^n - 1)/\sqrt5$ we get $\lvert\Gamma\rvert < 12\varphi^{-n}$ for $n \geq 20$.

*First bound.* Take $K = \mathbb{Q}(\sqrt5)$, $d = 2$, the numbers $\varphi$, $10$ and $\frac{99}{w\sqrt5}$, and the exponents $n$, $-m$ and $1$, with $B = n$. As in @ex:dbak-fibonacci, $A_1 = \log\varphi$ and $A_2 = 2\log10$. The square of the third number is $\frac{9801}{5w^2}$. Here $9801 = 3^4 \cdot 11^2$, and the largest denominator is $5 \cdot 98^2 = 48020$, which is coprime to $9801$. So $2h \leq \log48020$, and $A_3 = \log48020$ is allowed by the inequality $\lvert\log\alpha\rvert \leq d\,h(\alpha)$ of @exr:dbak-constant-shape. @thm:dbak-matveev with $n = 3$ gives the constant $C = 2.3164\ldots \cdot 10^{13}$ and
$$ n\log\varphi - \log12 < C(1 + \log n) . $$
For $n = 2 \cdot 10^{15}$ the left side is $9.62 \cdot 10^{14}$ and the right side is $8.39 \cdot 10^{14}$. So $n < 2 \cdot 10^{15}$.

*Reduction.* As $\lvert\Gamma\rvert < 0.005$, the number $\Lambda = \log(1 + \Gamma)$ satisfies $\lvert\Lambda\rvert < 12.1\varphi^{-n}$. After division by $\log10$,
$$ \lvert n\tau - m + \nu\rvert < 6\varphi^{-n}, \qquad \tau = \frac{\log\varphi}{\log10}, \quad \nu = \frac{\log(99/(w\sqrt5))}{\log10} . $$
For each of the $81$ numbers $w$ the function `TwoDigits` of the package uses @lem:dbak-reduction with $M = 2 \cdot 10^{15}$, $A = 6$, $B = \varphi$ and the first convergent with $q > 6M$, and the next one if $\varepsilon \leq 0$. The largest bound is $n \leq 99$.

*Table.* The function `Alternating` tests $F_n$ for $n \leq 99$. The Fibonacci numbers with at least two digits of the form $abab\dots$, $a \neq b$, are $13$, $21$, $34$ and $89$.
:::

::: solution exr:dbak-two-logs
*Reduction to one form.* If $b_2 = 0$, then $\lvert\Lambda\rvert = \lvert b_1\rvert\lvert\log\alpha_1\rvert \geq \lvert\log\alpha_1\rvert > 0$, since $\alpha_1 \neq 1$. The case $b_1 = 0$ is the same. So let $b_1, b_2 \neq 0$, and put $\beta = \frac{b_1}{b_2}$ and $\Lambda_0 = \beta\log\alpha_1 - \log\alpha_2$. Then $\lvert\Lambda\rvert = \lvert b_2\rvert\lvert\Lambda_0\rvert \geq \lvert\Lambda_0\rvert$, and it is enough to bound $\lvert\Lambda_0\rvert$ from below. If $\lvert\Lambda_0\rvert > 1$ there is nothing to prove. So let $\lvert\Lambda_0\rvert \leq 1$. Then $\lvert\beta\rvert \leq (1 + \lvert\log\alpha_2\rvert)/\lvert\log\alpha_1\rvert$.

Let $K = \mathbb{Q}(\alpha_1, \alpha_2)$ with degree $d$, and let $D \geq 1$ be an integer with $D\alpha_1$ and $D\alpha_2$ algebraic integers. In this solution $c \geq 1$ stands for a number that depends only on $\alpha_1$ and $\alpha_2$. It does not depend on $b_1$, $b_2$, $B$ or $N$. The bound for $\beta$ is $\lvert\beta\rvert \leq c$. The denominator of $\beta$ is at most $B$.

*Parameters.* Let $N$ be a large integer with $\log B \leq N$. Let $L = \lfloor N^{15/8}\rfloor$, $J_1 = 80$, $S_J = N^{1 + J/16}$ and $T_J = N^2/2^J$, as in @sec:dbak-extrapolation for $n = 2$. We show: if $\lvert\Lambda_0\rvert \leq \exp(-N^{17/2})$, then there is a contradiction.

*The functions.* For $\lambda = (\lambda_1, \lambda_2)$ with $0 \leq \lambda_i \leq L$ put $\gamma(\lambda) = \lambda_1 + \lambda_2\beta$. Take integers $p(\lambda)$ and put, for integers $m \geq 0$,
$$ \varphi_m(z) = \sum_\lambda p(\lambda)\gamma(\lambda)^me^{\gamma(\lambda)z\log\alpha_1}, \qquad \psi_m(l) = \sum_\lambda p(\lambda)\gamma(\lambda)^m\alpha_1^{\lambda_1l}\alpha_2^{\lambda_2l} . $$
The function $\varphi_m$ is entire with $\varphi_m' = \log\alpha_1 \cdot \varphi_{m+1}$. The number $\psi_m(l)$ is in $K$ for integers $l \geq 0$. As $\beta\log\alpha_1 = \log\alpha_2 + \Lambda_0$,
$$ \varphi_m(l) - \psi_m(l) = \sum_\lambda p(\lambda)\gamma(\lambda)^m\alpha_1^{\lambda_1l}\alpha_2^{\lambda_2l}\bigl(e^{\lambda_2l\Lambda_0} - 1\bigr) . $$

*Estimates.* Let $\lvert p(\lambda)\rvert \leq e^{cN^3}$, $m \leq N^2$ and $l \leq N^6$. We have $\lvert\gamma(\lambda)\rvert \leq cL$, so $\lvert\gamma(\lambda)^m\rvert \leq e^{cN^3}$, and as in @lem:dbak-values:

1. $\lvert\varphi_m(z)\rvert \leq \exp(c(N^3 + L\lvert z\rvert))$ for all $z$.
2. $b_2^mD^{2Ll}\psi_m(l)$ is an algebraic integer, and its conjugates are at most $\exp(c(N^3 + Ll))$. The factor $b_2^m$ is at most $B^{N^2} \leq e^{N^3}$. By @lem:dgsc-liouville, either $\psi_m(l) = 0$ or $\lvert\psi_m(l)\rvert \geq \exp(-c(N^3 + Ll))$.
3. $\lvert\lambda_2l\Lambda_0\rvert \leq LN^6\lvert\Lambda_0\rvert \leq 1$, and $\lvert e^x - 1\rvert \leq 2\lvert x\rvert$ for $\lvert x\rvert \leq 1$. So $\lvert\varphi_m(l) - \psi_m(l)\rvert \leq \delta$ with $\delta = \exp(cN^{63/8})\lvert\Lambda_0\rvert$, because $Ll \leq N^{63/8}$.

*The auxiliary function.* The equations $\psi_m(l) = 0$ for $0 \leq m \leq N^2$ and $1 \leq l \leq N$ are at most $2N^3$ linear equations over $K$ in the $(L + 1)^2 > N^{15/4}$ unknowns $p(\lambda)$. After multiplication by $b_2^mD^{2LN}$ their coefficients are algebraic integers with houses at most $\exp(cN^3)$. For large $N$ we have $N^{15/4} \geq 4dN^3$, and @cor:dgsc-siegel-number-field gives integers $p(\lambda)$, not all zero, with $\lvert p(\lambda)\rvert \leq e^{cN^3}$.

*Extrapolation.* We show by induction on $J \leq J_1$ that $\psi_m(l) = 0$ for $m \leq T_J$ and $1 \leq l \leq S_J$. For $J = 0$ this is the choice of the $p(\lambda)$. Let $J < J_1$, let $m \leq T_{J+1}$ and $S_J < l \leq S_{J+1}$, and put $f = \varphi_m$, $S = \lfloor S_J\rfloor$, $T = \lfloor T_{J+1}\rfloor + 1$ and $E(z) = \prod_{k=1}^S(z - k)^T$. For $j < T$ we have $m + j \leq T_J$, so by the hypothesis and estimate 3
$$ \lvert f^{(j)}(k)\rvert = \lvert\log\alpha_1\rvert^j\lvert\varphi_{m+j}(k)\rvert \leq c^j\delta \qquad (1 \leq k \leq S) . $$
Now the maximum principle is replaced by the residue theorem. Let $\rho = N^{1 + (J+2)/16} \geq 2S_{J+1}$. The function $f(z)/((z - l)E(z))$ has poles at $l$ and at $1, \dots, S$ inside the circle $\lvert z\rvert = \rho$. So
$$ \frac{f(l)}{E(l)} = \frac1{2\pi i}\oint_{\lvert z\rvert = \rho}\frac{f(z)\,dz}{(z - l)E(z)} - \sum_{k=1}^S\frac1{2\pi i}\oint_{\lvert z - k\rvert = 1/2}\frac{f(z)\,dz}{(z - l)E(z)} . $$
Near $k$ write $f = P_k + R_k$, where $P_k$ is the Taylor polynomial of degree less than $T$ at $k$. Then $R_k/((z - l)E)$ is holomorphic in the disk $\lvert z - k\rvert \leq \frac12$, so only $P_k$ contributes to the small integral. On this circle $\lvert P_k\rvert \leq Tc^T\delta$, $\lvert z - l\rvert \geq \frac12$ and $\lvert E(z)\rvert \geq 2^{-ST}$. So the small integral is at most $Tc^T2^{ST}\delta$. On the large circle $\lvert E(l)/E(z)\rvert \leq (2N^{-1/16})^{ST}$ as in @eq:dbak-ratio, and $\lvert z - l\rvert \geq \frac\rho2$. With $\lvert E(l)\rvert \leq S_{J+1}^{ST}$ we get
$$ \lvert f(l)\rvert \leq 2\bigl(2N^{-1/16}\bigr)^{ST}\max_{\lvert z\rvert = \rho}\lvert f(z)\rvert + S_{J+1}^{ST}STc^T2^{ST}\delta . $$
Let $X = N^{3 + J/16}$. As in @sec:dbak-extrapolation, $ST \geq X/2^{J+2}$, $L\rho \leq X$, and estimate 1 gives $\max\lvert f\rvert \leq e^{cX}$. In the first term $(2N^{-1/16})^{ST} \leq \exp(-c'X\log N)$ with a constant $c' > 0$. As $ST \leq N^8$ and $S_{J+1} \leq N^6$, the second term is at most $\exp(cN^8\log N)\delta$. So
$$ \lvert\psi_m(l)\rvert \leq \lvert f(l)\rvert + \delta \leq 2\exp(cX - c'X\log N) + \exp(cN^8\log N)\delta . $$
On the other side $N^3 + Ll \leq N^3 + LS_{J+1} \leq 2X$. So a nonzero $\psi_m(l)$ satisfies $\lvert\psi_m(l)\rvert \geq \exp(-2cX)$, by estimate 2. For large $N$ the first term is less than half of this, because $\log N$ grows. Also $\exp(cN^8\log N)\delta \leq \exp(cN^8\log N + cN^{63/8} - N^{17/2})$, and for large $N$ this is less than $e^{-N^8}$. As $X \leq N^{127/16}$, this is less than half of $\exp(-2cX)$ for large $N$. So $\psi_m(l) = 0$.

*The end.* After $J_1 = 80$ steps, $\psi_0(l) = 0$ for $1 \leq l \leq S_{80} = N^6$. The numbers $a_\lambda = \alpha_1^{\lambda_1}\alpha_2^{\lambda_2}$ are distinct, because $\alpha_1$ and $\alpha_2$ are multiplicatively independent, and they are not $0$. As $\psi_0(l) = \sum_\lambda p(\lambda)a_\lambda^l$ and $(L + 1)^2 \leq N^6$, @lem:dbak-exponential with constant polynomials gives $p(\lambda) = 0$ for all $\lambda$. This contradicts the choice of the $p(\lambda)$.

*The constant.* Let $N_0$ be a computable number such that all conditions "for large $N$" above hold for $N \geq N_0$. Take $N = \max(N_0, \lceil\log B\rceil)$. Then $\lvert\Lambda_0\rvert > \exp(-N^{17/2})$. As $\log B \geq \log3 > 1$, we have $N \leq (N_0 + 2)\log B$, so
$$ \lvert\Lambda\rvert \geq \lvert\Lambda_0\rvert > \exp\bigl(-(N_0 + 2)^{17/2}(\log B)^{17/2}\bigr) \geq e^{-C(\log B)^9} $$
for each $C \geq (N_0 + 2)^{17/2}$. If $b_1 = 0$ or $b_2 = 0$, then $\lvert\Lambda\rvert$ is at least the smaller of the $\lvert\log\alpha_i\rvert$. So take for $C$ the largest of $(N_0 + 2)^{17/2}$ and the two numbers $\bigl\lvert\log\lvert\log\alpha_i\rvert\bigr\rvert$. The proof gives the exponent $\frac{17}2$, and fewer steps would give a smaller one.
:::

::: solution exr:dbak-near-powers
Let $0 < \lvert2^a - 3^b\rvert < 100$. If $a = 0$, then $3^b - 1 < 100$ and $b \leq 4$. If $b = 0$, then $2^a - 1 < 100$ and $a \leq 6$. So let $a, b \geq 1$, and first let $b \geq 6$.

*The linear form.* Let $\Lambda = b\log3 - a\log2$ and $X = \max(2^a, 3^b)$. As in the solution of @exr:dbak-powers-diverge, $X(1 - e^{-\lvert\Lambda\rvert}) < 100$, so $1 - e^{-\lvert\Lambda\rvert} < 100 \cdot 3^{-b} \leq 0.138$. Then $\lvert\Lambda\rvert < 0.149$, and $1 - e^{-x} \geq x(1 - \frac x2) \geq 0.92x$ for $0 \leq x \leq 0.149$ gives
$$ \lvert\Lambda\rvert < 120 \cdot 3^{-b} . $$

*First bound.* In @thm:dbak-two-logs take $\alpha_1 = 2$, $\alpha_2 = 3$, $b_1 = a$, $b_2 = b$ and $d = 1$. Then $a_1 = 1$ and $a_2 = \log3$, and
$$ \log\lvert\Lambda\rvert \geq -24.34\log3\,\bigl(\max(\log b' + 0.14, 21)\bigr)^2, \qquad b' = \frac a{\log3} + b . $$
From $\lvert\Lambda\rvert < 0.149$ and $b \geq 6$ we get $a < 1.63b$, so $b' < 2.5b$. If $\log b' + 0.14 \leq 21$, then $b\log3 < \log120 + 24.34\log3 \cdot 441$, so $b < 10739$. Otherwise $b > e^{20.8}/2.5 > 4 \cdot 10^8$, and then $b\log3$ is much larger than $26.8(\log(2.5b) + 0.14)^2$. This is impossible. So $b < 11000$.

*Reduction.* The convergents of $\frac{\log3}{\log2}$ have the denominators $1, 1, 2, 5, 12, 41, 53, 306, 665, 15601, \dots$ For $1 \leq q < 15601$, $\lvert q\frac{\log3}{\log2} - p\rvert \geq \lvert665\frac{\log3}{\log2} - 1054\rvert$ for all integers $p$, by @thm:cfr-best-approximation. So for $b < 15601$
$$ \lvert\Lambda\rvert \geq \lvert665\log3 - 1054\log2\rvert = 4.365\ldots \cdot 10^{-5} . $$
Together with $\lvert\Lambda\rvert < 120 \cdot 3^{-b}$ this gives $3^b < 2.75 \cdot 10^6$, so $b \leq 13$.

*Table.* For $b \leq 13$ and $2^a < 3^{13} + 100$ the program `NearPowers` lists all pairs. There are $36$ pairs $(a, b)$:

| $b$ | $a$ with $0 < \lvert2^a - 3^b\rvert < 100$ |
| --- | --- |
| $0$ | $1, 2, 3, 4, 5, 6$ |
| $1$ | $0, 1, 2, 3, 4, 5, 6$ |
| $2$ | $0, 1, 2, 3, 4, 5, 6$ |
| $3$ | $0, 1, 2, 3, 4, 5, 6$ |
| $4$ | $0, 1, 2, 3, 4, 5, 6, 7$ |
| $5$ | $8$ |

No $b$ from $6$ to $13$ occurs. The largest powers are $2^8 - 3^5 = 13$.
:::
