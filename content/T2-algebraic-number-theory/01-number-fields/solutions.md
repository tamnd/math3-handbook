---
title: Solutions
---

## Check yourself

::: answer chk:nfld-opening
1. $(3 + \sqrt{-26})^3 = 27 + 27\sqrt{-26} - 9 \cdot 26 - 26\sqrt{-26} = -207 + \sqrt{-26}$. Its norm is $207^2 + 26 = 35^3$, so it gives $x = 35$, $y = \pm 207$.
2. $35 = 5 \cdot 7 = (3 + \sqrt{-26})(3 - \sqrt{-26})$. The norms of the four numbers are $25$, $49$, $35$ and $35$. A factor of one of them that is neither a unit nor associated to it has the norm $5$ or $7$. But $a^2 + 26b^2$ takes the values $0, 1, 4, 9, 16, 25, 26, \dots$ and is never $5$ or $7$. So all four are irreducible.
3. We need $a^2 + cb^2 = 3$. With $b = 0$ this is impossible. So $c \leq 3$, and $c = 2$ works with $1 + 2$, and $c = 3$ with $0 + 3$. For $c = 1$ we would need $a^2 + b^2 = 3$, which has no solution. The answer is $c = 2$ and $c = 3$.
:::

::: answer chk:nfld-fields
1. No. The degree of $\sqrt 2$ is $2$, and it would have to divide $3$.
2. $\theta^5 = \theta^3\theta^2 = 2\theta^2$. From $\theta^3 = 2$ we get $\theta^{-1} = \theta^2/2$.
3. The vectors of $1$ and $u = 2$ are dependent, since $u = 2 \cdot 1$. So $k = 1$, and the algorithm returns $x - 2$.
:::

::: answer chk:nfld-integers
1. $\sqrt 7/2$ has the minimal polynomial $x^2 - \tfrac74$, so it is not an integer. $(3 + \sqrt{-7})/2$ is a root of $x^2 - 3x + 4$, so it is an integer. $(1 + i)/\sqrt 2$ has the square $i$, so it is a root of $x^4 + 1$ and an integer.
2. $(1 + \sqrt{-5})(1 - \sqrt{-5}) = 6$ is in the ideal.
3. $b\theta^2 = (b\theta)\theta = (b + 3)\theta = b\theta + 3\theta = 3 + 3\theta + b$.
:::

::: answer chk:nfld-embeddings
1. The conjugates are $1 + \sqrt 2$ and $1 - \sqrt 2$. In $\mathbb{Q}(\sqrt 2, \sqrt 3)$ the four numbers $\sigma_i(1 + \sqrt 2)$ are the same two conjugates, each twice.
2. The field has degree $4$, and $i$ has no real image. So $r_1 = 0$, and the signature is $(0, 2)$.
3. $r_1 + 2r_2 = 5$ gives $(5, 0)$, $(3, 1)$ and $(1, 2)$.
:::

::: answer chk:nfld-basis
1. No. The square of $\gamma = (\sqrt 2 + \sqrt 6)/2$ is $2 + \sqrt 3$, so $\gamma$ is a root of $x^4 - 4x^2 + 1$ and an integer. Its coordinates in the list are $0, \tfrac12, 0, \tfrac12$, and they are not all in $\mathbb{Z}$.
2. $\mathcal{O}_K \cong \mathbb{Z}^3$ as a group, so the quotient has $2^3 = 8$ elements.
3. The matrix that writes $1, a + bi$ in the basis $1, i$ has the determinant $b$. So $b = \pm 1$, and $a$ is any integer.
:::

::: answer chk:nfld-house
1. The conjugates of $\gamma = (1 + \sqrt 5)/2$ are $\gamma$ and $(1 - \sqrt 5)/2 = -1/\gamma$. So the house is $\gamma$. The conjugates of $1/\gamma$ are $1/\gamma$ and $-\gamma$, so its house is $\gamma$ too.
2. The bound is $\lvert a_1 \rvert \leq 3/2$, so the list is $x - 1$, $x$, $x + 1$. All pass the test, and the algorithm returns $1, 0, -1$.
3. No. The sum of $\alpha$ and its conjugate is $\tfrac12$, and the product is $1$. The minimal polynomial $x^2 - \tfrac12x + 1$ is not in $\mathbb{Z}[x]$, so $\alpha$ is not an integer, and every root of unity is one.
:::

::: answer chk:nfld-roots-of-unity
1. $\varphi(m)$ must divide $4$. The orders are $1, 2, 3, 4, 5, 6, 8, 10, 12$.
2. By the first answer the possible even values of $w_K$ are $2, 4, 6, 8, 10, 12$. Since $i \notin K$, $4 \nmid w_K$, and since $\sqrt{-3} \notin K$, $3 \nmid w_K$. Since $\zeta_5 \notin K$, $5 \nmid w_K$. So $w_K = 2$.
3. $9$ is odd, so $w_K = 18$.
:::

## Exercises

::: solution exr:nfld-golden
Let $\alpha = (1 + \sqrt 5)/2$. The sum and the product with its conjugate are $1$ and $(1 - 5)/4 = -1$, so $\alpha$ is a root of $x^2 - x - 1$. It is irrational, so this is its minimal polynomial, and $\alpha$ is an integer. For $\beta = (1 + \sqrt 3)/2$ the sum is $1$ and the product is $(1 - 3)/4 = -\tfrac12$. The minimal polynomial $x^2 - x - \tfrac12$ has a coefficient that is not in $\mathbb{Z}$, so $\beta$ is not an integer by @prop:nfld-minimal-polynomial.
:::

::: solution exr:nfld-inverse
Let $\theta = \sqrt[3]{2}$. From $x^3 + 1 = (x + 1)(x^2 - x + 1)$ and $\theta^3 = 2$ we get $(1 + \theta)(1 - \theta + \theta^2) = 3$. So the inverse is $\tfrac13 - \tfrac13\sqrt[3]{2} + \tfrac13\sqrt[3]{4}$.
:::

::: solution exr:nfld-signature-fourth
The polynomial $x^4 - 2$ is irreducible by Eisenstein's criterion at $2$. Its roots are $\pm\sqrt[4]{2}$ and $\pm i\sqrt[4]{2}$. So the embeddings send $\theta = \sqrt[4]{2}$ to these four numbers, that is, $u(\theta) \mapsto u(i^k\theta)$ for $k = 0, 1, 2, 3$. Two roots are real, and the other two are a complex pair. The signature is $(2, 1)$.
:::

::: solution exr:nfld-norm-six
Since $-2 \equiv 2 \pmod 4$, the integers are $a + b\sqrt{-2}$ with the norm $a^2 + 2b^2$. For $b = 0$ we need $a^2 \leq 6$, so $a = 0, \pm 1, \pm 2$. For $b = \pm 1$ we need $a^2 \leq 4$, so again $a = 0, \pm 1, \pm 2$. For $\lvert b \rvert \geq 2$ the norm is at least $8$. So there are $15$ numbers. The norm $0$ occurs once, the norms $1$, $2$ and $4$ twice each, and the norms $3$ and $6$ four times each. In the plane they form three rows of five points inside the circle of radius $\sqrt 6$.
:::

::: solution exr:nfld-minpoly
1. Let $c$ be the least common denominator of the coefficients of $m_\alpha$, written in lowest terms. Then $cm_\alpha \in \mathbb{Z}[x]$. Suppose that a prime $p$ divides all its coefficients. Then $p$ divides the leading coefficient $c$, and $(c/p)m_\alpha$ is in $\mathbb{Z}[x]$, against the choice of $c$. So $cm_\alpha$ is primitive. The polynomial $h$ is monic too, since $g$ and $m_\alpha$ are, and the same argument gives $e$.
2. By Gauss's lemma $(cm_\alpha)(eh) = ce \cdot g$ is primitive. But $ce$ divides all coefficients of $ce \cdot g$, because $g \in \mathbb{Z}[x]$. So $ce = 1$ and $c = 1$, that is, $m_\alpha \in \mathbb{Z}[x]$. The other direction of the proposition is the definition.
:::

::: solution exr:nfld-square-root
1. $u$ is a root of the monic polynomial $x^2 - a$ over $\mathcal{O}_K$, so it is integral over $\mathcal{O}_K$. By @prop:nfld-fractions, part 3, for the field $K(u)$ in place of $K$, it is an integer: $a$ is in $\mathcal{O}_{K(u)}$.
2. $u^2 - 1 = \sqrt 2$, so $(u^2 - 1)^2 = 2$ and $u$ is a root of $x^4 - 2x^2 - 1$. The roots satisfy $x^2 = 1 \pm \sqrt 2$. For the sign $+$ they are real and irrational, and for the sign $-$ they are not real, so there is no linear factor over $\mathbb{Q}$. A quadratic factor contains the complex pair or the two real roots. The products of these roots are $\sqrt 2 - 1$ and $-1 - \sqrt 2$, which are irrational. So the polynomial is irreducible. The signature is $(2, 1)$.
3. $u$ is a root of $x^2 - a$ with $a = u^2 \in \mathcal{O}_K$, so this is part 1. For $2u$ the claim is false: $u = \tfrac12$ has $2u = 1$.
:::

::: solution exr:nfld-roots-sqrt2-i
The number $\zeta_8 = (1 + i)/\sqrt 2$ is in $K = \mathbb{Q}(\sqrt 2, i)$. Also $\zeta_8^2 = i$ and $\zeta_8 + \zeta_8^{-1} = \sqrt 2$, so $K = \mathbb{Q}(\zeta_8)$. By @ex:nfld-cyclotomic-w, $w_K = 8$, and the roots of unity are the powers of $\zeta_8$, that is, $\pm 1$, $\pm i$ and $(\pm 1 \pm i)/\sqrt 2$.
:::

::: solution exr:nfld-infinitely-many-primes
1. Let $\mathfrak{p}$ be a nonzero prime ideal. It contains a positive integer $m$ by @prop:nfld-fractions, and $m \neq 1$. The ideal is prime, so it contains a prime factor $p$ of $m$. If it contained a second prime number $q$, it would contain $1 = sp + tq$.
2. The extension $\mathbb{Z} \subseteq \mathcal{O}_K$ is integral. For each prime number $p$ there is a prime ideal $\mathfrak{p}$ of $\mathcal{O}_K$ with $\mathfrak{p} \cap \mathbb{Z} = (p)$. Different $p$ give different ideals, and there are infinitely many prime numbers.
3. $\mathcal{O}_K/\mathfrak{p}$ is a domain, and it is finite by @cor:nfld-ideal-rank. In a finite domain the multiplication by $a \neq 0$ is injective, so it is surjective, and $a$ has an inverse. So the quotient is a field.
:::

::: solution exr:nfld-subring
1. Let $\alpha \in S$. Then $\mathbb{Z}[\alpha] \subseteq S$, and $S$ is a subring of $K$ that is a finitely generated $\mathbb{Z}$-module. By A7, @thm:intx-integral-criteria, $\alpha$ is integral over $\mathbb{Z}$. The ring $\mathcal{O}_K$ itself is finitely generated by @thm:nfld-integral-basis, so it is the largest such ring.
2. Let $a_1/2^{k_1}, \dots, a_r/2^{k_r}$ be elements of $\mathbb{Z}[\tfrac12]$, and let $k$ be the largest $k_i$. Every sum of them with integer coefficients is in $2^{-k}\mathbb{Z}$. The number $2^{-k-1}$ is not.
:::

::: solution exr:nfld-denominator
1. Multiply $c\alpha^d + c_1\alpha^{d-1} + \dots + c_d = 0$ by $c^{d-1}$. This gives $(c\alpha)^d + c_1(c\alpha)^{d-1} + cc_2(c\alpha)^{d-2} + \dots + c^{d-1}c_d = 0$, a monic equation with integer coefficients.
2. The integers $k$ such that $k\alpha$ is an algebraic integer form an ideal of $\mathbb{Z}$, because $\mathcal{O}_K$ is a ring. It is generated by $m$, and it contains $c$, so $m \mid c$. The minimal polynomial of $\alpha$ is $m_\alpha = x^d + b_1x^{d-1} + \dots + b_d$ with $b_i = c_i/c$. The one of $m\alpha$ has the coefficients $m^ib_i$, and they are in $\mathbb{Z}$ by @prop:nfld-minimal-polynomial. So $m^db_i = m^{d-i}m^ib_i \in \mathbb{Z}$, that is, $c \mid m^dc_i$ for all $i$. The numbers $c, c_1, \dots, c_d$ have the greatest common divisor $1$, so $1$ is a combination of them, and $c \mid m^d$.
3. The primitive polynomial is $8x^2 - 1$, so $c = 8$. The number $m\alpha = m/\sqrt 8$ has the square $m^2/8$, and it is an integer exactly when $8 \mid m^2$. So $m = 4$, and $4\alpha = \sqrt 2$. Here $4 \mid 8$ and $8 \mid 16$.
:::

::: solution exr:nfld-roots-of-unity
1. For a prime power $p^k$ with $k \geq 1$ we have $\varphi(p^k)^2/p^k = p^{k-2}(p - 1)^2$. For odd $p$ this is at least $(p - 1)^2/p > 1$. For $p = 2$ it is $2^{k-2}$, which is at least $1$ for $k \geq 2$ and is $\tfrac12$ for $k = 1$. Both $\varphi(m)^2$ and $m$ are multiplicative, so $\varphi(m)^2/m \geq \tfrac12$.
2. Let $\zeta \in K$ have the order $m$. Then $\varphi(m) = [\mathbb{Q}(\zeta) : \mathbb{Q}]$ divides $n$, so $\sqrt{m/2} \leq n$ and $m \leq 2n^2$. So $\mu_K$ is contained in the set of roots of $x^m - 1$ for finitely many $m$, and it is finite. As a finite subgroup of $K^\times$ it is cyclic (A3, @prop:fab-field-cyclic). Its generator has the order $w_K$, so $w_K \leq 2n^2$.
3. $w_K$ is even with $\varphi(w_K) \mid 4$, so $w_K \in \{2, 4, 6, 8, 10, 12\}$. The fields $\mathbb{Q}(\zeta_8)$, $\mathbb{Q}(\zeta_{10})$ and $\mathbb{Q}(\zeta_{12})$ have degree $4$ and $w_K = 8, 10, 12$ by @ex:nfld-cyclotomic-w. The totally real field $\mathbb{Q}(\sqrt 2, \sqrt 3)$ has $w_K = 2$. The fields $\mathbb{Q}(i, \sqrt 5)$ and $\mathbb{Q}(\sqrt{-3}, \sqrt 5)$ have $w_K = 4$ and $w_K = 6$. For the first, $w_K$ is a multiple of $4$, so it is $4$, $8$ or $12$. For $8$ or $12$ the field would be $\mathbb{Q}(\zeta_8)$ or $\mathbb{Q}(\zeta_{12})$ and contain $\sqrt 2$ or $\sqrt 3$. The real numbers in $\mathbb{Q}(i, \sqrt 5)$ form the field $\mathbb{Q}(\sqrt 5)$, which contains neither. For the second, $w_K$ is $6$ or $12$, and for $12$ the field would again contain $\sqrt 3$.
:::

::: solution exr:nfld-two-cos
Let $\beta \in \mathbb{C}$ be a root of $x^2 - \alpha x + 1$ for one of the conjugates $\alpha \in \mathbb{C}$. Then $\beta \neq 0$, and $\beta$ is integral over the integers of $\mathbb{Q}(\alpha)$, so it is an algebraic integer. Let $L = \mathbb{Q}(\beta)$, which contains $\alpha = \beta + 1/\beta$. For an embedding $\sigma$ of $L$ the number $\sigma(\beta)$ is a root of $x^2 - \sigma(\alpha)x + 1$, and $\sigma(\alpha)$ is a conjugate of $\alpha$, so it is real and in $[-2, 2]$. If $\lvert \sigma(\alpha) \rvert < 2$, the two roots are a complex pair with the product $1$, so they have absolute value $1$. If $\sigma(\alpha) = \pm 2$, both roots are $\pm 1$. So all conjugates of $\beta$ have absolute value $1$. By @thm:nfld-kronecker, $\beta$ is a root of unity, $\beta = e^{\pi ir}$ with $r \in \mathbb{Q}$, and $\alpha = \beta + \overline{\beta} = 2\cos(r\pi)$.

Conversely, let $\alpha = 2\cos(r\pi) = \beta + \beta^{-1}$ with $\beta = e^{\pi ir}$. Both summands are roots of unity, so $\alpha$ is an algebraic integer. An embedding of $\mathbb{Q}(\beta)$ sends $\beta$ to a root of unity $\eta$, and $\alpha$ to $\eta + \eta^{-1} = 2\operatorname{Re}\eta \in [-2, 2]$.
:::

::: solution exr:nfld-plastic
1. A rational root would be $\pm 1$, and $f(1) = f(-1) = -1$. So the cubic $f$ is irreducible. The derivative $3x^2 - 1$ vanishes at $\pm 1/\sqrt 3$. The local maximum is at $-1/\sqrt 3$, with the value $\tfrac{2}{3\sqrt 3} - 1 < 0$. So $f$ is negative on $(-\infty, 1/\sqrt 3]$, and it increases after that. There is one real root $\rho$, and $f(1) = -1 < 0 < 5 = f(2)$ gives $1 < \rho < 2$. In fact $\rho \approx 1.3247$.
2. The other roots are a pair $\eta, \overline{\eta}$. The product of the three roots is $1$, so $\lvert \eta \rvert^2 = 1/\rho < 1$.
3. $t_k = \rho^k + \eta^k + \overline{\eta}^k$ is the trace of an integer of $\mathbb{Q}(\rho)$, so it is in $\mathbb{Z}$ (A7, @lem:intx-trace-integral). The distance from $\rho^k$ to $t_k$ is at most $2\lvert \eta \rvert^k = 2\rho^{-k/2}$, and it tends to $0$.
:::

::: solution exr:nfld-resultant-sum
1. Let $\alpha_i$ and $\beta_j$ be the roots of $f$ and $g$. By A5, @prop:splf-resultant-sum, $h(y) = \prod_{i,j}(y - \alpha_i - \beta_j)$ is monic of degree $\deg f \cdot \deg g$, with the root $\alpha + \beta$. Its coefficients are polynomials over $\mathbb{Z}$ in the $\alpha_i$ and $\beta_j$, symmetric in the $\alpha_i$ and in the $\beta_j$. The theorem on symmetric polynomials holds over the ring $\mathbb{Z}$ (A5, @thm:splf-symmetric-fundamental). So each coefficient is a polynomial over $\mathbb{Z}$ in the coefficients of $f$ and $g$, and these are in $\mathbb{Z}$ by @prop:nfld-minimal-polynomial. This argument does not use that $\mathcal{O}_K$ is a ring.
2. If $y = \sqrt 2 + \sqrt[3]{2}$, then $(y - \sqrt 2)^3 = 2$, that is, $y^3 + 6y - 2 = \sqrt 2(3y^2 + 2)$. The product of this equation with its conjugate under $\sqrt 2 \mapsto -\sqrt 2$ is $(y^3 + 6y - 2)^2 - 2(3y^2 + 2)^2 = 0$. So
$$ h(y) = y^6 - 6y^4 - 4y^3 + 12y^2 - 24y - 4 . $$
3. Take $\prod_{i,j}(y - \alpha_i\beta_j)$. It is monic and has the root $\alpha\beta$. Its coefficients are symmetric in the $\alpha_i$ and in the $\beta_j$, and polynomials in them over $\mathbb{Z}$, so part 1 applies word for word.
:::

::: solution exr:nfld-smallest-house
1. The polynomial $x^n - 2$ is irreducible by Eisenstein's criterion, and its roots have absolute value $2^{1/n}$. So there is an integer of degree $n$ with the house $2^{1/n} > 1$. By @thm:nfld-bounded there are finitely many integers of degree $n$ with house at most $2^{1/n}$. The smallest house greater than $1$ among them is $M_n$.
2. For $n = 1$ the houses are $0, 1, 2, \dots$, so $M_1 = 2$. Let $\alpha$ have degree $2$, the conjugate $\alpha'$ and the house $H > 1$. If $\lvert \alpha\alpha' \rvert \geq 2$, then $H^2 \geq 2$. Otherwise $\alpha\alpha' = \pm 1$, since it is a nonzero integer. A complex pair would have $\lvert \alpha \rvert^2 = 1$, so $\alpha$ and $\alpha'$ are real with the absolute values $H$ and $1/H$. The rational integer $\lvert \alpha + \alpha' \rvert$ is $H + 1/H$ or $H - 1/H$. In the first case it is greater than $2$, so it is at least $3$, and $H > 2$. In the second case it is positive, so $H \geq 1 + 1/H$ and $H \geq (1 + \sqrt 5)/2 > \sqrt 2$. So $M_2 \geq \sqrt 2$, and part 1 gives equality.
3. We have $(1 + 1/n)^n \geq 2$, so $M_n \leq 2^{1/n} \leq 1 + 1/n$. Dimitrov's bound and $e^t \geq 1 + t$ give $M_n \geq 2^{1/(4n)} \geq 1 + (\log 2)/(4n)$. So $n(M_n - 1)$ lies between $(\log 2)/4$ and $1$. The proof of the lower bound is beyond this book.
4. @alg:nfld-bounded with $B = 3/2$ shows $M_3 \approx 1.1510$, for the roots of $x^3 + x^2 - 1$ and $x^3 - x^2 + 1$. This is less than $2^{1/3} \approx 1.2599$. If $\rho$ is the real root of $x^3 - x - 1$, then $1/\rho$ is a root of $x^3 + x^2 - 1$, and the house is $\sqrt\rho$.
:::

::: solution exr:nfld-four-squares
1. For a real embedding $\sigma$, $\sigma(\sum \beta_i^2) = \sum \sigma(\beta_i)^2 \geq 0$. The value is not $0$, because the sum is not $0$ and $\sigma$ is injective.
2. The conjugates $2 \pm \sqrt 2$ are positive. A square $(a + b\sqrt 2)^2 = a^2 + 2b^2 + 2ab\sqrt 2$ with $a, b \in \mathbb{Z}$ has an even coefficient of $\sqrt 2$, and so has a sum of squares. The coefficient of $2 + \sqrt 2$ is $1$. In $\mathbb{Q}(\sqrt 2)$ we have
$$ \Bigl(\frac{\sqrt 2}{2}\Bigr)^2 + \Bigl(\frac{2 + \sqrt 2}{2}\Bigr)^2 = \frac{2 + 6 + 4\sqrt 2}{4} = 2 + \sqrt 2 . $$
3. The one embedding of $\mathbb{Q}$ is real, so a totally positive element is a positive fraction $a/b = ab/b^2$ with $a, b \geq 1$. By Lagrange's theorem $ab = \sum_{i=1}^4 c_i^2$ with integers $c_i$, so $a/b = \sum_i (c_i/b)^2$.
4. $\mathbb{Q}(i)$ has no real embedding, so the condition is empty, and the theorem says that every element is a sum of four squares. Here two are enough: $z = \bigl(\tfrac{z+1}{2}\bigr)^2 - \bigl(\tfrac{z-1}{2}\bigr)^2 = \bigl(\tfrac{z+1}{2}\bigr)^2 + \bigl(\tfrac{i(z-1)}{2}\bigr)^2$. The general theorem is in Siegel's paper.
:::

::: solution exr:nfld-compute
The function `Bounded` of the example program finds $3$ polynomials of degree $1$, $9$ of degree $2$ and $28$ of degree $3$. So there are $3 + 18 + 84 = 105$ integers, one of them $0$. In degree $3$ the bounds are $\lvert a_1 \rvert \leq 4$, $\lvert a_2 \rvert \leq 6$ and $\lvert a_3 \rvert \leq 3$, and the program tests $9 \cdot 13 \cdot 7 = 819$ polynomials. No integer of degree $3$ has the house $1$, which agrees with @thm:nfld-kronecker: no $m$ has $\varphi(m) = 3$. The smallest house greater than $1$ is about $1.1510$, for the roots of $x^3 + x^2 - 1$ and $x^3 - x^2 + 1$.
:::

::: solution exr:nfld-lean
```lean
import Mathlib.NumberTheory.NumberField.Basic

open NumberField in
example (x : 𝓞 ℚ) : ∃ n : ℤ, (x : ℚ) = n := by
  obtain ⟨n, hn⟩ := IsIntegrallyClosed.isIntegral_iff.mp x.isIntegral_coe
  exact ⟨n, by simpa using hn.symm⟩
```

The first line turns integrality over $\mathbb{Z}$ into an integer `n` with the image `x` in $\mathbb{Q}$. The second line rewrites that image as the usual cast of `n`.
:::
