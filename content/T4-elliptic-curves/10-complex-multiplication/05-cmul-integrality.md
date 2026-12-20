---
title: j is an algebraic integer
---

This section explains why the 13 values in the table of Section 10.4 are integers, and what replaces them when $h(D) > 1$.

::: definition def:cmul-hilbert-polynomial (Hilbert class polynomial)
Let $D < 0$ with $D \equiv 0, 1 \pmod 4$. The **Hilbert class polynomial** of $D$ is
$$ H_D(x) = \prod_f \big(x - j(\tau_f)\big) , $$
the product over the $h(D)$ primitive reduced forms $f$ of discriminant $D$.
:::

So $H_D$ is monic of degree $h(D)$, and its roots are the singular moduli of discriminant $D$. For example $H_{-3}(x) = x$, $H_{-4}(x) = x - 1728$ and $H_{-7}(x) = x + 3375$.

::: theorem thm:cmul-integrality (Integrality of singular moduli)
For each $D < 0$ with $D \equiv 0, 1 \pmod 4$, the polynomial $H_D(x)$ has integer coefficients and is irreducible over $\mathbb{Q}$. So each singular modulus $j(\tau_f)$ is an algebraic integer of degree $h(D)$.
:::

We state the theorem without proof. The proof has two parts, and both are in [@cox2013, Sections 11 and 13].

1. For each $m \ge 2$ the *modular polynomial* $\Phi_m(X, Y) \in \mathbb{Z}[X, Y]$ vanishes at $(j(\tau'), j(\tau))$ whenever $\Lambda_{\tau'}$ is homothetic to a sublattice of $\Lambda_\tau$ of index $m$ with cyclic quotient. A suitable $\alpha \in \mathcal{O}_D$ of norm $m$, not a square, gives such a sublattice $\alpha\Lambda_{\tau_f}$. So $j(\tau_f)$ is a root of $\Phi_m(X, X)$, whose leading coefficient is $\pm1$, and is an algebraic integer.
2. The second part is class field theory. The numbers $j(\tau_f)$, for the $h(D)$ reduced forms $f$, are the conjugates of one of them over $\mathbb{Q}$. So $H_D$ is the minimal polynomial of $j(\tau_f)$ over $\mathbb{Q}$. Its coefficients are rational and algebraic integers, hence integers.

With @prop:cmul-forms-curves the theorem answers the opening question of Section 10.1. Let $E$ be a CM curve with an equation over $\mathbb{Q}$ and $\operatorname{End}(E) \cong \mathcal{O}_D$. Then $j(E)$ is rational and is a root of the irreducible $H_D$, so $h(D) = 1$. Conversely $h(D) = 1$ gives a rational $j$. With @thm:cmul-class-one, the rational singular moduli are exactly the 13 integers of the table in Section 10.4.

## Two class polynomials of degree 2

For $D = -15$ the bound $3a^2 \le 15$ gives $a \le 2$, and $b$ is odd. The reduced forms are $[1, 1, 4]$ and $[2, 1, 2]$, so $h(-15) = 2$. The form $[2, -1, 2]$ fails the sign condition for $a = c$. Their roots are $(-1 + \sqrt{-15})/2$ and $(-1 + \sqrt{-15})/4$, and @alg:cmul-j gives
$$ j\Big(\frac{-1 + \sqrt{-15}}{2}\Big) \approx -191657.8328 , \qquad j\Big(\frac{-1 + \sqrt{-15}}{4}\Big) \approx 632.8328 . $$
Their sum is $-191025.0000$ and their product is $-121287375.0000$ to the digits shown. So
$$ H_{-15}(x) = x^2 + 191025x - 121287375 , $$ {#eq:cmul-h-15}
with roots $(-191025 \pm 85995\sqrt5)/2$, since $191025^2 + 4 \cdot 121287375 = 5 \cdot 85995^2$. In the same way the forms $[1, 0, 5]$ and $[2, 2, 3]$ of Section 10.3 give $j(\sqrt{-5}) \approx 1264538.9095$ and $j((-1 + \sqrt{-5})/2) \approx -538.9095$, and
$$ H_{-20}(x) = x^2 - 1264000x - 681472000 , $$ {#eq:cmul-h-20}
with roots $632000 \pm 282880\sqrt5$. Both polynomials are irreducible, as their roots are irrational.

All these roots are real, as @exr:cmul-real-boundary explains.

## Computing H_D

::: algorithm alg:cmul-hilbert (The Hilbert class polynomial)
Input: a discriminant $D < 0$ with $D \equiv 0, 1 \pmod 4$; a precision in bits.
1. $P \gets 1$, a polynomial with complex coefficients
2. for each primitive reduced form $f$ of discriminant $D$:
3. | $P \gets P \cdot (x - j(\tau_f))$, with $j(\tau_f)$ by @alg:cmul-j
4. round each coefficient of $P$ to the nearest integer
5. if a coefficient was more than $1/4$ from that integer: fail
6. return $P$
:::

By @eq:cmul-q-tau, $|j(\tau_f)|$ is about $e^{\pi\sqrt{|D|}/a}$, so the largest coefficient of $H_D$ has about $(\pi\sqrt{|D|}/\ln 2)\sum_f 1/a$ bits. The precision must exceed this. For $D = -23$ the sum is $1 + 1/2 + 1/2 = 2$, which gives about 44 bits. The function `Hilbert` of `examples/T4/cm` implements the algorithm and returns an error when the rounding fails. It gets the forms from `ReducedForms`, which runs over $3a^2 \le |D|$ as in @prop:cmul-h-small and keeps the primitive reduced ones. It finds
$$ H_{-23}(x) = x^3 + 3491750x^2 - 5151296875x + 12771880859375 . $$

## The number e^(pi sqrt 163)

::: proposition prop:cmul-163 (A near integer)
Assume @thm:cmul-integrality, and let $\tau = (-1 + \sqrt{-163})/2$. Then $j(\tau)$ is an integer, and
$$ e^{\pi\sqrt{163}} = 744 - j(\tau) - \varepsilon , \qquad 0 < \varepsilon < 10^{-12} . $$
:::

::: proof
Since $h(-163) = 1$, $H_{-163}(x) = x - j(\tau)$ has integer coefficients, so $j(\tau) \in \mathbb{Z}$. Put $x = e^{-\pi\sqrt{163}}$. Then $q = e^{-\pi i}x = -x$, and @eq:cmul-q-expansion gives
$$ e^{\pi\sqrt{163}} = \frac{1}{x} = 744 - j(\tau) - 196884x + R , \qquad R = \sum_{n \ge 2} c_n(-x)^n . $$
Here $\pi\sqrt{163} > 40.1$, so $x < 3.9 \cdot 10^{-18}$ and $196884x < 7.7 \cdot 10^{-13}$. To bound $R$, use $j(i) = 1728$ with $q = e^{-2\pi}$. It gives $\sum_{n \ge 1} c_ne^{-2\pi n} = 1728 - e^{2\pi} - 744 < 449$. Since $x < e^{-2\pi}$, we have $x^n \le x^2e^{-2\pi(n - 2)}$ for $n \ge 2$, and so
$$ |R| \le x^2e^{4\pi}\sum_{n \ge 2} c_ne^{-2\pi n} < 449 \cdot e^{4\pi} \cdot x^2 < 2 \cdot 10^{-27} . $$
So $\varepsilon = 196884x - R$ lies strictly between 0 and $10^{-12}$.
:::

The proposition does not name the integer. A computation to 20 digits does, and so does `J` (@fig:cmul-q-series):
$$ e^{\pi\sqrt{163}} = 262537412640768743.99999999999925\ldots , \qquad j(\tau) = -640320^3 . $$

::: figure fig:cmul-q-series {fig=t4-cmul-q-series width=0.85}
The partial sums $S_n = 1/q + 744 + c_1q + \cdots + c_nq^n$ of @eq:cmul-q-expansion at $\tau = (1 + \sqrt{-163})/2$, with $S_{-1} = 1/q$. The plot shows the error $|S_n - j(\tau)|$ on a log scale for $n = -1, 0, 1, \dots, 5$. It falls from about 744 for $S_{-1}$ to $7.5 \cdot 10^{-13}$ for $S_0$, and then by 15 or more orders of magnitude with each term.
:::

## Back to cryptography

Chapter 7 promised that the curves of Atkin and Morain come from class polynomials [@atkin1993]. Given a prime $p$, they write $4p = t^2 + |D|s^2$ with integers $t$ and $s$, for a discriminant $D < -4$ with small $h(D)$. Then $H_D$ has a root $j_0$ modulo $p$, and a curve over $\mathbb{F}_p$ with j-invariant $j_0$ has $p + 1 - t$ or $p + 1 + t$ points. This rests on Deuring's theory [@deuring1941], which Section 10.6 proves in two cases.

For $p = 11$ and $D = -7$ we have $44 = 4^2 + 7 \cdot 2^2$, so $t = 4$. The class polynomial $H_{-7}(x) = x + 3375$ has the root $j_0 = -3375 \equiv 2 \pmod{11}$. The curve $y^2 = x^3 + 9x + 1$ over $\mathbb{F}_{11}$ has $j = 6912 \cdot 9^3/(4 \cdot 9^3 + 27) \equiv 2$. It has $8 = 11 + 1 - 4$ points, and its quadratic twist has $16 = 11 + 1 + 4$.

::: check chk:cmul-integrality
1. Find $H_{-16}(x)$.
2. Why are the roots of $H_{-20}$ not rational?
3. A curve over $\mathbb{Q}$ has complex multiplication by $\mathcal{O}_D$. What is $h(D)$?
:::
