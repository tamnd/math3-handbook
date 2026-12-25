---
title: Algebraic integers
---

The numbers $i$, $\sqrt 2$ and $\omega = e^{2\pi i/3}$ are not integers, but each is a root of a polynomial with integer coefficients and leading coefficient $1$: $x^2 + 1$, $x^2 - 2$ and $x^2 + x + 1$. The number $\frac12$ is a root of $2x - 1$, and of no such polynomial. This section shows that the numbers of the first kind form a ring, that this ring contains every character value, and that its rational elements are the integers.

## Definition and examples

::: definition def:bpq-algebraic-integer (Algebraic integer)
A complex number $\alpha$ is an **algebraic integer** if $f(\alpha) = 0$ for a monic polynomial $f = x^n + a_{n-1}x^{n-1} + \dots + a_0$ with $n \ge 1$ and $a_0, \dots, a_{n-1} \in \mathbb{Z}$.
:::

::: lean def:bpq-algebraic-integer
:::

Every integer $m$ is one, a root of $x - m$. Every root of unity $\varepsilon$ with $\varepsilon^n = 1$ is one, a root of $x^n - 1$. The golden ratio $\varphi = \frac{1 + \sqrt 5}{2}$ is one, a root of $x^2 - x - 1$. Each algebraic integer is an [[algebraic-number|algebraic number]], but not each algebraic number is an algebraic integer.

For $\alpha \in \mathbb{C}$, let $\mathbb{Z}[\alpha]$ be the set of the numbers $f(\alpha)$ with $f \in \mathbb{Z}[x]$. It is the smallest subring of $\mathbb{C}$ that contains $\alpha$. Since $\omega^2 = -1 - \omega$, each power of $\omega$ is $a + b\omega$ with $a, b \in \mathbb{Z}$. So $\mathbb{Z}[\omega]$ is the set of these numbers, a lattice in the plane (@fig:bpq-lattice). The product of two lattice points is again a lattice point. For example,
$$ (2 + \omega)(1 - \omega) = 2 - \omega - \omega^2 = 3 . $$

::: figure fig:bpq-lattice {fig=a8-bpq-lattice width=0.8}
The ring $\mathbb{Z}[\omega]$, with $\omega = e^{2\pi i/3}$, as the lattice of the points $a + b\omega$ with $a, b \in \mathbb{Z}$. The points $2 + \omega$ and $1 - \omega$ have the product $3$. As a $\mathbb{Z}$-module, the ring has the basis $1, \omega$.
:::

## A test by modules

The lattice $\mathbb{Z}[\omega]$ is generated as a $\mathbb{Z}$-module by the two numbers $1$ and $\omega$. Such finite generation is the test for algebraic integers. For $\frac12$ it fails, since the powers $2^{-k}$ have growing denominators.

::: proposition prop:bpq-module-criterion (The module test)
For $\alpha \in \mathbb{C}$ the following are equivalent.

1. $\alpha$ is an algebraic integer.
2. $\mathbb{Z}[\alpha]$ is a finitely generated $\mathbb{Z}$-module.
3. There is a finitely generated $\mathbb{Z}$-submodule $M$ of $\mathbb{C}$ with $1 \in M$ and $\alpha M \subseteq M$.
:::

::: proof
(1) implies (2). Let $\alpha^n = -(a_{n-1}\alpha^{n-1} + \dots + a_0)$ with integers $a_i$. Then each power $\alpha^k$ with $k \ge n$ is an integer combination of lower powers. By induction on $k$, every $\alpha^k$ lies in the $\mathbb{Z}$-span of $1, \alpha, \dots, \alpha^{n-1}$, and so does $\mathbb{Z}[\alpha]$.

(2) implies (3). Take $M = \mathbb{Z}[\alpha]$.

(3) implies (2). Let $m_1, \dots, m_r$ generate $M$, and let $\pi: \mathbb{Z}^r \to M$ send $(c_i)$ to $\sum_i c_im_i$. Since $1 \in M$ and $\alpha M \subseteq M$, every power of $\alpha$ lies in $M$, so $\mathbb{Z}[\alpha] \subseteq M$. The preimage $N = \pi^{-1}(\mathbb{Z}[\alpha])$ is a submodule of $\mathbb{Z}^r$. It is free of finite rank by A4, @thm:snf-submodule-free, since $\mathbb{Z}$ is a principal ideal domain. The images of a basis of $N$ generate $\pi(N) = \mathbb{Z}[\alpha]$.

(2) implies (1). Let $f_1(\alpha), \dots, f_s(\alpha)$ generate $\mathbb{Z}[\alpha]$, with $f_i \in \mathbb{Z}[x]$, and let $K$ exceed the degree of each $f_i$. Then $\alpha^K = \sum_i c_if_i(\alpha)$ with integers $c_i$. So $\alpha$ is a root of $x^K - \sum_i c_if_i$, which is monic with integer coefficients.
:::

::: lean prop:bpq-module-criterion
:::

## Sums and products

::: theorem thm:bpq-ring (Algebraic integers form a ring)
If $\alpha$ and $\beta$ are algebraic integers, then so are $\alpha + \beta$, $\alpha\beta$ and $-\alpha$. So the algebraic integers form a subring of $\mathbb{C}$.
:::

::: proof
Let $\alpha$ and $\beta$ be roots of monic polynomials in $\mathbb{Z}[x]$ of degrees $n$ and $m$. Let $M$ be the $\mathbb{Z}$-span of the $nm$ numbers $\alpha^i\beta^j$ with $0 \le i < n$ and $0 \le j < m$. Then $1 \in M$. As in the proof of @prop:bpq-module-criterion, $\alpha^n$ is an integer combination of $1, \dots, \alpha^{n-1}$, so $\alpha M \subseteq M$. In the same way $\beta M \subseteq M$. So $(\alpha + \beta)M \subseteq M$ and $\alpha\beta M \subseteq M$, and part 3 of @prop:bpq-module-criterion applies to $\alpha + \beta$ and to $\alpha\beta$. Finally $-\alpha$ is a root of $(-1)^nf(-x)$ if $\alpha$ is a root of $f$.
:::

::: lean thm:bpq-ring
:::

The proof gives no polynomial. For $\sqrt 2 + \sqrt 3$, squaring twice gives $(x^2 - 5)^2 = 24$, so it is a root of $x^4 - 10x^2 + 1$.

## Rational algebraic integers

::: proposition prop:bpq-rational (Rational algebraic integers)
Let $\alpha$ be an algebraic integer.

1. The monic polynomial $m \in \mathbb{Q}[x]$ of least degree with $m(\alpha) = 0$ has integer coefficients.
2. If $\alpha$ is rational, then $\alpha \in \mathbb{Z}$.
:::

::: proof
1. Let $f \in \mathbb{Z}[x]$ be monic with $f(\alpha) = 0$. Then $m$ divides $f$ in $\mathbb{Q}[x]$, say $f = mh$ with $h$ monic. Choose positive rationals $c$ and $d$ such that $cm$ and $dh$ lie in $\mathbb{Z}[x]$ and are primitive, that is, their coefficients have no common prime factor. By Gauss's lemma (A4, @thm:pring-gauss-lemma), $cd\,f = (cm)(dh)$ is primitive. Write $cd = u/v$ in lowest terms. Then $v$ divides each coefficient of $uf$, and so divides $u$, since $f$ is monic. So $v = 1$, and $u = 1$ since $uf$ is primitive. Now $cd = 1$, and $c$ and $d$ are the leading coefficients of $cm$ and $dh$, positive integers. So $c = 1$ and $m = cm \in \mathbb{Z}[x]$.
2. For rational $\alpha$, $m = x - \alpha$. By part 1, $\alpha \in \mathbb{Z}$.
:::

::: lean prop:bpq-rational
:::

So a rational number that is a root of a monic integer polynomial is an integer, and $\frac12$ is not an algebraic integer.

## Character values

::: proposition prop:bpq-character-values (Character values are algebraic integers)
Let $\chi$ be a character of $G$. Each value $\chi(g)$ is an algebraic integer. If $\chi(g)$ is rational, then it is an integer.
:::

::: proof
By part 2 of @prop:chor-basic, $\chi(g)$ is a sum of roots of unity. Each root of unity is an algebraic integer, and so is the sum by @thm:bpq-ring. The second claim is part 2 of @prop:bpq-rational.
:::

::: lean prop:bpq-character-values
:::

The value $\varphi$ of a character of degree $3$ of $A_5$ (@thm:ctab-a5) is an algebraic integer that is not rational. A character of degree $2$ at an element of order $5$ takes the value $\varepsilon_1 + \varepsilon_2$ for two fifth roots of unity. @fig:bpq-sums shows the $15$ possible values. Their moduli are $2$, $\varphi$ and $\varphi - 1$.

::: figure fig:bpq-sums {fig=a8-bpq-sums width=0.7}
The $15$ sums $\zeta^a + \zeta^b$ with $0 \le a \le b \le 4$ and $\zeta = e^{2\pi i/5}$, and the unit circle. The five numbers $2\zeta^a$ lie on the circle of radius $2$. The five sums $\zeta^a + \zeta^{a+1}$ lie on the circle of radius $\varphi \approx 1.618$, and the five sums $\zeta^a + \zeta^{a+2}$ on the circle of radius $\varphi - 1 \approx 0.618$. All $15$ are algebraic integers.
:::

::: check chk:bpq-integers
1. Find a monic polynomial in $\mathbb{Z}[x]$ with the root $\sqrt 2 + i$.
2. Is $\frac{3 + \sqrt 5}{2}$ an algebraic integer? Is $\frac{1 + \sqrt 3}{2}$?
3. A character value $\chi(g)$ satisfies $2\chi(g) = 3$. Why is this impossible?
:::
