---
title: The functional equation
---

For $\zeta(s)$ the rule $\theta(\frac1t) = \sqrt t \, \theta(t)$ gives $\xi(s) = \xi(1 - s)$. The table compares two values of a completed function $\xi(s, \chi)$, which we define below, at $s = 0.3 + 2i$.

| $\chi$ | $\xi(s, \chi)$ | $\xi(1 - s, \bar\chi)$ | quotient |
|---|---|---|---|
| $\chi_5$ | $0.68635 - 0.04483 i$ | $0.68635 - 0.04483 i$ | $1$ |
| modulo $5$, $\chi(2) = i$ | $1.08861 + 0.23748 i$ | $1.05088 - 0.37031 i$ | $0.85065 + 0.52573 i$ |

The second quotient has the absolute value $1$, and it is the Gauss sum of Section 4.5 divided by $i\sqrt5$. In this section we see how the Gauss sum gets there.

## A theta function for a character

An even character can be put into $\sum \chi(n) e^{-\pi n^2 t}$. For an odd character this sum is $0$, since the terms for $n$ and $-n$ cancel. A factor $n$ repairs this. In Sections 4.7 to 4.9 the letter $a$ is the *parity* of $\chi$:
$$ a = 0 \ \text{ if } \chi(-1) = 1 , \qquad a = 1 \ \text{ if } \chi(-1) = -1 . $$ {#eq:anch-parity}
For a primitive character $\chi$ modulo $q > 1$ and $t > 0$ let
$$ \theta(t, \chi) = \sum_{n \in \mathbb{Z}} n^a \chi(n) \, e^{-\pi n^2 t/q} , \qquad W(\chi) = \frac{g(\chi)}{i^a \sqrt q} . $$ {#eq:anch-theta}
The number $W(\chi)$ is the **root number of a character** $\chi$.

::: lemma lem:anch-theta (Theta function of a character)
Let $\chi$ be a primitive character modulo $q > 1$ with the parity $a$. Then for all $t > 0$
$$ \theta(t, \chi) = W(\chi) \, t^{-\frac12 - a} \, \theta\Big( \frac1t, \bar\chi \Big) , $$ {#eq:anch-theta-rule}
and $|W(\chi)| = 1$, $W(\chi) W(\bar\chi) = 1$.
:::

::: proof
The statements about $W$ are @eq:anch-gauss-size: $W(\chi) W(\bar\chi) = \frac{\chi(-1) q}{i^{2a} q} = 1$.

For the rule, sort the integers by their class: $n = qm + r$ with $1 \le r \le q$. Then $n = q(m + \frac rq)$ and
$$ \theta(t, \chi) = q^a \sum_{r = 1}^q \chi(r) \sum_{m \in \mathbb{Z}} \Big( m + \frac rq \Big)^a e^{-\pi (m + r/q)^2 \, qt} . $$
Apply @cor:anzf-theta-shift with $qt$ in place of $t$ and the shift $\frac rq$. For $a = 0$ use @eq:anzf-theta-shift, and for $a = 1$ use @eq:anzf-theta-shift-odd. In both cases the inner sum is
$$ (-i)^a (qt)^{-\frac12 - a} \sum_{m \in \mathbb{Z}} m^a e^{-\pi m^2/(qt)} \, e\Big( \frac{mr}{q} \Big) . $$
Now add over $r$. By @eq:anch-gauss-shift, $\sum_r \chi(r) e(\frac{mr}{q}) = \bar\chi(m) g(\chi)$ for *every* integer $m$. So
$$ \theta(t, \chi) = q^a (-i)^a (qt)^{-\frac12 - a} g(\chi) \sum_{m \in \mathbb{Z}} m^a \bar\chi(m) e^{-\pi m^2/(qt)} = \frac{g(\chi)}{i^a \sqrt q} \, t^{-\frac12 - a} \, \theta\Big( \frac1t, \bar\chi \Big) . $$
:::

The proof needs @eq:anch-gauss-shift also for $\gcd(m, q) > 1$, and this is where $\chi$ must be primitive.

## The equation

::: theorem thm:anch-functional-equation (Functional equation)
Let $\chi$ be a primitive character modulo $q > 1$ with the parity $a$. The function
$$ \xi(s, \chi) = \Big( \frac q\pi \Big)^{\frac{s + a}{2}} \Gamma\Big( \frac{s + a}{2} \Big) L(s, \chi) $$ {#eq:anch-xi}
extends to an entire function, and for all $s$
$$ \xi(s, \chi) = W(\chi) \, \xi(1 - s, \bar\chi) . $$ {#eq:anch-functional-equation}
:::

::: proof
We write $\xi$ as an integral of $\theta$, cut the integral at $1$, and turn the part near $0$ into one near $\infty$.

*Step 1: an integral for $\sigma > 1$.* The substitution $v = \frac{\pi n^2 t}{q}$ gives, for $n \ge 1$,
$$ \int_0^\infty e^{-\pi n^2 t/q} \, t^{\frac{s + a}{2} - 1} \, dt = \Big( \frac q\pi \Big)^{\frac{s + a}{2}} \Gamma\Big( \frac{s + a}{2} \Big) \, n^{-s - a} . $$
Multiply by $n^a \chi(n)$ and add over $n \ge 1$. The sum and the integral can be exchanged, because the same computation with absolute values gives a finite result for $\sigma > 1$. The terms for $n$ and $-n$ in $\theta(t, \chi)$ are equal, and the term for $n = 0$ is $0$, since $\chi(0) = 0$. So
$$ \xi(s, \chi) = \frac12 \int_0^\infty \theta(t, \chi) \, t^{\frac{s + a}{2} - 1} \, dt . $$

*Step 2: the part near 0.* In the integral over $[0, 1]$ put $t = \frac1u$ and use @eq:anch-theta-rule at $\frac1u$, that is $\theta(\frac1u, \chi) = W(\chi) u^{\frac12 + a} \theta(u, \bar\chi)$. The exponent of $u$ becomes $\frac12 + a - \frac{s + a}{2} - 1 = \frac{1 - s + a}{2} - 1$. Hence
$$ 2 \xi(s, \chi) = \int_1^\infty \Big( \theta(u, \chi) \, u^{\frac{s + a}{2} - 1} + W(\chi) \, \theta(u, \bar\chi) \, u^{\frac{1 - s + a}{2} - 1} \Big) du . $$ {#eq:anch-xi-integral}

*Step 3: all $s$.* For $u \ge 1$ we have $|\theta(u, \chi)| \le C e^{-\pi u/q}$, with a constant $C$ that depends on $q$. So the integral converges for every $s$, locally uniformly. By @prop:cif-integral-holomorphic and @thm:cif-weierstrass it is an entire function, and it extends $\xi(s, \chi)$.

*Step 4: the symmetry.* Replace $s$ by $1 - s$ and $\chi$ by $\bar\chi$ in @eq:anch-xi-integral. The parity stays the same. The two terms under the integral become $\theta(u, \bar\chi) u^{\frac{1 - s + a}{2} - 1}$ and $W(\bar\chi) \theta(u, \chi) u^{\frac{s + a}{2} - 1}$. Multiply by $W(\chi)$ and use $W(\chi) W(\bar\chi) = 1$. The result is the integral for $2 \xi(s, \chi)$.
:::

The proof has no pole, because $\chi(0) = 0$ removes the term $n = 0$ that makes the poles of $\zeta$. It also proves the continuation of $L(s, \chi)$ a second time.

::: corollary cor:anch-real-root-number (Real characters)
For every fundamental discriminant $D$ we have $W(\chi_D) = 1$, so $\xi(s, \chi_D) = \xi(1 - s, \chi_D)$.
:::

::: proof
By @thm:anch-real-characters the parity is $0$ for $D > 0$ and $1$ for $D < 0$. By @cor:anch-real-gauss, $g(\chi_D) = i^a \sqrt{|D|}$.
:::

::: example ex:anch-xi-zero (A check with known values)
Let $\chi = \chi_{-4}$, so $a = 1$. Then $\xi(1, \chi) = \frac4\pi \Gamma(1) L(1, \chi) = \frac4\pi \cdot \frac\pi4 = 1$. On the other side $\xi(0, \chi) = \big( \frac4\pi \big)^{1/2} \Gamma(\frac12) L(0, \chi) = \frac{2}{\sqrt\pi} \cdot \sqrt\pi \cdot \frac12 = 1$.
:::

In terms of $L$, the functional equation is
$$ L(s, \chi) = W(\chi) \Big( \frac q\pi \Big)^{\frac12 - s} \frac{\Gamma\big( \frac{1 - s + a}{2} \big)}{\Gamma\big( \frac{s + a}{2} \big)} \, L(1 - s, \bar\chi) . $$ {#eq:anch-l-asymmetric}
Let $a_0 < b_0$. By @cor:anzf-gamma-size the factor before $L(1 - s, \bar\chi)$ has the absolute value
$$ \Big( \frac{q |t|}{2\pi} \Big)^{\frac12 - \sigma} \Big( 1 + O\Big( \frac{1}{|t|} \Big) \Big) \qquad (a_0 \le \sigma \le b_0 , \ |t| \ge 2) , $$ {#eq:anch-factor-size}
with a constant that depends only on $a_0$ and $b_0$. This is the size of $X(s)$ in @prop:anzf-factor-size with $q|t|$ in place of $|t|$. So the modulus acts like a larger height.

::: pitfall pit:anch-conjugate (Two different functions)
The functional equation joins $L(s, \chi)$ and $L(s, \bar\chi)$. For a complex character these are two functions, and the equation says nothing about a symmetry of one of them under $s \mapsto 1 - s$. The symmetry of one function is $\overline{L(\bar s, \chi)} = L(s, \bar\chi)$ put into the equation:
$$ \xi(s, \chi) = W(\chi) \, \overline{\xi(1 - \bar s, \chi)} . $$ {#eq:anch-xi-reflection}
The map $s \mapsto 1 - \bar s$ is the reflection in the line $\sigma = \frac12$.
:::

::: check chk:anch-functional
1. Suppose that a real primitive character had $W(\chi) = -1$. What would follow for $\theta(1, \chi)$ and for $L(\frac12, \chi)$?
2. Find $L(0, \chi_{-3})$ from $L(1, \chi_{-3}) = \frac{\pi}{3\sqrt3}$ and the functional equation.
3. Where does the proof fail for the character modulo $8$ that is induced from $\chi_{-4}$?
:::
