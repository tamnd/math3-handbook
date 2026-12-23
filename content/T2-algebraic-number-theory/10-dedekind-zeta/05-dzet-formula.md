---
title: The class number formula
---

We put the numbers $a_m$ of ideals of norm $m$ into a Dirichlet series. The count of the last section gives its pole, and this is the milestone of the volume.

## The zeta function of a field

::: definition def:dzet-zeta (Dedekind zeta function)
The **Dedekind zeta function** of a number field $K$ is the Dirichlet series
$$ \zeta_K(s) = \sum_{\mathfrak{a}} \frac{1}{(\operatorname{N}\mathfrak{a})^s} = \sum_{m=1}^{\infty} \frac{a_m}{m^s} , $$
where $\mathfrak{a}$ runs through the nonzero ideals of $\mathcal{O}_K$ and $a_m$ is the number of ideals of norm $m$.
:::

::: lean def:dzet-zeta
:::

By @thm:dzet-ideal-count we have $a_1 + \dots + a_m = I_K(m) \leq C'm$ for some constant $C'$. So the series converges for $\operatorname{Re} s > 1$, and it converges absolutely, because $a_m \geq 0$. For $K = \mathbb{Q}$ it is the zeta function $\zeta(s)$.

::: proposition prop:dzet-euler (Euler product) {lean="none: Mathlib has no Euler product over the prime ideals for the Dedekind zeta function, and the proof is long"}
For $\operatorname{Re} s > 1$
$$ \zeta_K(s) = \prod_{\mathfrak{p}} \frac{1}{1 - (\operatorname{N}\mathfrak{p})^{-s}} , $$
where $\mathfrak{p}$ runs through the nonzero prime ideals of $\mathcal{O}_K$. The product converges absolutely, and $\zeta_K(s) \neq 0$.
:::

@exr:dzet-euler asks for the proof. As for $\zeta(s)$, the product says in one line that each ideal is a product of prime ideals in one way. We collect the prime ideals over one prime number $p$. If they have the residue degrees $f_1, \dots, f_g$, then together they give the factor
$$ \prod_{i=1}^{g} \frac{1}{1 - p^{-f_is}} . $$ {#eq:dzet-local-factor}
So the function $\zeta_K$ contains the numbers $f_i$ for all primes at once. The exponents $e_i$ are not visible, but $g$ and the $f_i$ are.

## The milestone

::: theorem thm:dzet-class-number-formula (Analytic class number formula)
Let $K$ be a number field of degree $n$ and signature $(r_1, r_2)$. The function $\zeta_K$ extends to a meromorphic function on the half plane $\operatorname{Re} s > 1 - \frac1n$. Its only pole there is a simple pole at $s = 1$, and
$$ \lim_{s \to 1}\,(s - 1)\zeta_K(s) = \frac{2^{r_1}(2\pi)^{r_2}h_KR_K}{w_K\sqrt{\lvert d_K\rvert}} . $$ {#eq:dzet-class-number-formula}
This is the **analytic class number formula**.
:::

::: proof
The first $m$ coefficients of $\zeta_K$ have the sum $I_K(m)$. By @thm:dzet-ideal-count there is a constant $C$ with
$$ \lvert I_K(m) - h_K\kappa_Km\rvert \leq C\,m^{1-1/n} \qquad \text{for all } m \geq 1 . $$
Here $0 \leq 1 - \frac1n < 1$. So @thm:dzet-tauberian-easy applies with $c = h_K\kappa_K$ and $b = 1 - \frac1n$. The number $h_K\kappa_K$ is positive, and it is the right side of @eq:dzet-class-number-formula.
:::

::: lean thm:dzet-class-number-formula
:::

@fig:dzet-parts shows where each factor comes from. The left side is built from the prime ideals. The right side contains the invariants of the field from Chapters 1 to 7.

::: figure fig:dzet-parts {fig=t2-dzet-parts width=0.95}
The factors of the residue of $\zeta_K$ at $s = 1$, each with its meaning and with the chapter where it is found.
:::

::: example ex:dzet-residues (Five residues)
1. For $K = \mathbb{Q}$ we have $r_1 = 1$, $r_2 = 0$, $w_K = 2$ and $h_K = R_K = d_K = 1$. The residue is $2/2 = 1$, as it must be.
2. For an imaginary quadratic field of discriminant $d$ the residue is $\dfrac{2\pi h}{w\sqrt{\lvert d\rvert}}$. For a real one with fundamental unit $\varepsilon > 1$ it is $\dfrac{4h\log\varepsilon}{2\sqrt d} = \dfrac{2h\log\varepsilon}{\sqrt d}$.
3. For $\mathbb{Q}(\sqrt5)$ we have $\varepsilon = (1 + \sqrt5)/2$ and $h = 1$. The residue is $2\log\varepsilon/\sqrt5 = 0.4304\ldots$ (@fig:dzet-pole).
4. For $\mathbb{Q}(\sqrt{-23})$ we have $h = 3$, and the residue is $3\pi/\sqrt{23} = 1.965\ldots$.
5. For $\mathbb{Q}(\sqrt[3]7)$ we have $h = 3$ (@ex:fcls-cbrt-7), $R_K = 2.441\ldots$ (@ex:unth-pure-cubics) and $d_K = -1323$. The residue is $2\pi \cdot 3 \cdot 2.441\ldots/\sqrt{1323} = 1.265\ldots$. For $\mathbb{Q}(\sqrt[3]2)$ it is $0.8146\ldots$.
:::

::: figure fig:dzet-pole {fig=t2-dzet-pole width=0.8}
The function $\zeta_K(s)$ of $K = \mathbb{Q}(\sqrt5)$ for real $s > 1$, and the curve $0.4304/(s - 1)$ (dashed). The difference stays bounded when $s$ comes close to $1$.
:::

## What the formula can do

The formula binds the class number and the regulator together. The product $h_KR_K$ is a limit that needs no ideal class and no unit:
$$ h_KR_K = \frac{w_K\sqrt{\lvert d_K\rvert}}{2^{r_1}(2\pi)^{r_2}}\,\lim_{X \to \infty}\frac{I_K(X)}{X} . $$ {#eq:dzet-hr}
This follows from @thm:dzet-ideal-count. If we know the units of $K$, then we find $h_K$ from the splitting of the primes.

::: example ex:dzet-cbrt7-class (The class number of $\mathbb{Q}(\sqrt[3]7)$ from a count)
Suppose that we know $R_K = 2.441\ldots$ and not $h_K$. The sieve gives $I_K(10^5) = 126490$ for $K = \mathbb{Q}(\sqrt[3]7)$. So the residue is about $1.2649$, and @eq:dzet-hr gives $h_K \approx \frac{\sqrt{1323}}{2\pi R_K} \cdot 1.2649 = 2.9997$. The class number is an integer, so it should be $3$, and this agrees with Chapter 6. The computation is not a proof until we have a bound for the error at $X = 10^5$. The bound of our proof is far too weak for that.
:::

::: pitfall pit:dzet-one-number (One equation for two unknowns)
The residue gives the product $h_KR_K$ and not the two factors. For an imaginary quadratic field $R_K = 1$, and the formula finds $h_K$. For a real quadratic field the same product can come from a large class number with a small unit, or from the class number $1$ with a large unit. To separate the two we need the units from Chapter 7, or at least a multiple of $R_K$.
:::

There is also a use in the other direction. The residue is positive, whatever the field is. In the next section this gives infinitely many primes in every progression where they are possible.

::: check chk:dzet-formula
1. Compute the residue of $\zeta_K$ for $K = \mathbb{Q}(i)$ and for $K = \mathbb{Q}(\sqrt2)$.
2. Write the factor @eq:dzet-local-factor for $K = \mathbb{Q}(i)$ and $p = 2, 3, 5$.
3. Let $K$ be the field with $a^3 + a^2 - 2a - 1 = 0$. Here $d_K = 49$, $R_K = 0.525\ldots$ and $h_K = 1$. Find the residue. Why does it contain no $\pi$?
:::
