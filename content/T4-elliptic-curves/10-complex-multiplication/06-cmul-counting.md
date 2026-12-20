---
title: Counting points on a CM curve
---

Chapter 6 counted the points of $y^2 = x^3 - x$ over $\mathbb{F}_p$ for $p \equiv 3 \pmod 4$ (@prop:ecff-x3-minus-x). For $p \equiv 1 \pmod 4$ it stated Gauss's formula $a_p = 2A$ and cited the proof (@sec:ecff-supersingular). This section proves the formula with $[i]$.

## Frobenius and [i]

Let $p$ be an odd prime and $E : y^2 = x^3 - x$ over $\mathbb{F}_p$, with discriminant $64 \neq 0$. Fix $i \in \mathbb{F}_{p^2}$ with $i^2 = -1$. The formula $[i](x, y) = (-x, iy)$ defines an endomorphism of $E$ over $\overline{\mathbb{F}}_p$, and the argument of Chapter 9 gives $[i]^2 = [-1]$ and $\deg(a + b[i]) = a^2 + b^2$ (@sec:isog-endomorphisms). The relation $[i]^2 = [-1]$ is immediate from the formula, and the degree formula follows from part 1 of @thm:isog-endomorphism-classification with $t = 0$. Both hold in every characteristic other than 2. Let $\varphi(x, y) = (x^p, y^p)$ be the Frobenius endomorphism (@def:ecff-frobenius). Then
$$ \varphi[i](x, y) = \bigl((-x)^p, \ (iy)^p\bigr) = (-x^p, \ i^p y^p) . $$
Since $i^p = i \cdot (i^2)^{(p - 1)/2} = (-1)^{(p - 1)/2} i$, there are two cases.

- If $p \equiv 1 \pmod 4$, then $i^p = i$, so $i \in \mathbb{F}_p$ and $\varphi[i] = [i]\varphi$.
- If $p \equiv 3 \pmod 4$, then $i^p = -i$, so $\varphi[i] = [-i]\varphi = -[i]\varphi$.

In the second case $\varphi$ and $[i]$ do not commute, since $2[i]\varphi \neq 0$. So $E$ is supersingular by part 3 of @thm:isog-endomorphism-classification, as @prop:ecff-x3-minus-x found. In the first case the next theorem shows that $\varphi$ lies in $\mathbb{Z}[[i]]$.

::: theorem thm:cmul-gaussian-count (Gauss's formula)
Let $p \equiv 1 \pmod 4$ be a prime and $E : y^2 = x^3 - x$ over $\mathbb{F}_p$. There are integers $A$ and $B$ with
$$ p = A^2 + B^2 , \qquad B \text{ even} , \qquad A + B \equiv 1 \pmod 4 . $$
These conditions determine $A$, and $B$ up to sign. Moreover $a_p = 2A$ and $\#E(\mathbb{F}_p) = (A - 1)^2 + B^2$.
:::

::: proof
We find eight points first. The cubic $x^3 - x = x(x - 1)(x + 1)$ splits over $\mathbb{F}_p$, so $E[2] = \{O, (0, 0), (1, 0), (-1, 0)\}$ lies in $E(\mathbb{F}_p)$. For a point $P = (x, y)$ with $y \neq 0$ the tangent has slope $\lambda = (3x^2 - 1)/(2y)$, and
$$ x(2P) = \lambda^2 - 2x = \frac{(3x^2 - 1)^2 - 8x(x^3 - x)}{4y^2} = \frac{(x^2 + 1)^2}{4y^2} . $$
So $2P = (0, 0)$ exactly when $x^2 = -1$, that is $x = \pm i$. For $x = i$ we get $y^2 = i^3 - i = -2i = (1 - i)^2$, and for $x = -i$ we get $y^2 = 2i = (1 + i)^2$. So the four points $(i, \pm(1 - i))$ and $(-i, \pm(1 + i))$ have $2P = (0, 0)$, and they lie in $E(\mathbb{F}_p)$ since $i \in \mathbb{F}_p$. With $E[2]$ they form the subgroup $\{P : 2P \in \{O, (0, 0)\}\}$ of order 8. By Lagrange's theorem, $8$ divides $\#E(\mathbb{F}_p)$.

Next, $E$ is ordinary. By Hasse's bound (@thm:ecff-hasse), $|a_p| \le 2\sqrt{p} < p$. So if $p \mid a_p$ then $a_p = 0$ and $\#E(\mathbb{F}_p) = p + 1 \equiv 2 \pmod 4$, which is not a multiple of 8. Hence $p \nmid a_p$, and $E$ is ordinary by @def:ecff-supersingular.

Now we show $\varphi \in \mathbb{Z}[[i]]$. Part 3 of @thm:isog-endomorphism-classification, which we cite for curves over $\mathbb{F}_q$, says that $\operatorname{End}(E)$ is not an order in a quaternion algebra. It contains $[i]$, so by part 2 it is an order in an imaginary quadratic field $K$. The field $K$ contains $[i]$ with $[i]^2 = -1$, so $K = \mathbb{Q}([i])$, a copy of $\mathbb{Q}(i)$. By @thm:cmul-orders every order of $K$ lies in $\mathcal{O}_K$, which is $\mathbb{Z}[[i]]$ by part 1 with $d = 1$. So $\mathbb{Z}[[i]] \subseteq \operatorname{End}(E) \subseteq \mathbb{Z}[[i]]$, and $\varphi = A + B[i]$ for integers $A$ and $B$.

The degrees give the rest. By @prop:ecff-degree (a), $p = \deg\varphi = A^2 + B^2$. By @prop:ecff-degree (b) the endomorphism $1 - \varphi$ is separable, so its kernel $E(\mathbb{F}_p)$ has $\deg(1 - \varphi)$ points, as in the proof of @thm:ecff-hasse. Hence
$$ \#E(\mathbb{F}_p) = \deg\bigl((1 - A) - B[i]\bigr) = (1 - A)^2 + B^2 = p + 1 - 2A , $$ {#eq:cmul-gauss-count}
and $a_p = 2A$.

The congruences come from $8 \mid (1 - A)^2 + B^2$. Since $p$ is odd, exactly one of $A$ and $B$ is odd. If $B$ were odd and $A$ even, both $(1 - A)^2$ and $B^2$ would be $1 \pmod 8$, with sum $2 \pmod 8$. So $A$ is odd and $B$ is even. Now $(1 - A)^2$ is $0$ or $4 \pmod 8$, according as $(1 - A)/2$ is even or odd, and the same holds for $B^2$ and $B/2$. The sum is $0 \pmod 8$ exactly when $(1 - A)/2$ and $B/2$ have the same parity. That means $4 \mid 1 - A - B$, so $A + B \equiv 1 \pmod 4$.

Last, uniqueness. By @prop:sqs-r2, $r_2(p) = 4(1 + \chi(p)) = 8$. The eight pairs $(\pm A, \pm B)$ and $(\pm B, \pm A)$ are distinct, since $A$ is odd and $B \neq 0$ is even. So they are all the representations of $p$ as a sum of two squares. The condition "$B$ even" picks the four pairs $(\pm A, \pm B)$. Replacing $A$ by $-A$ changes $A + B$ by $2A \equiv 2 \pmod 4$, so the last condition fixes the sign of $A$. Replacing $B$ by $-B$ changes $A + B$ by $2B \equiv 0 \pmod 4$, so both signs of $B$ remain.
:::

The two signs of $B$ match the two choices of $i$, since replacing $i$ by $-i$ replaces $[i]$ by $-[i]$.

For the primes up to 50 the theorem gives the values below, and @fig:cmul-gaussian draws them up to 200. Each row agrees with a count of the points.

| $p$ | $(A, B)$ | $a_p = 2A$ | $\#E(\mathbb{F}_p)$ |
|---|---|---|---|
| 5 | $(-1, 2)$ | $-2$ | 8 |
| 13 | $(3, 2)$ | 6 | 8 |
| 17 | $(1, 4)$ | 2 | 16 |
| 29 | $(-5, 2)$ | $-10$ | 40 |
| 37 | $(-1, 6)$ | $-2$ | 40 |
| 41 | $(5, 4)$ | 10 | 32 |

Take $p = 13$ by hand. Since $13 = 3^2 + 2^2$, the candidates with $B$ even are $(\pm 3, \pm 2)$. The sum $A + B$ is $5$ or $1$ for $A = 3$, and $-1$ or $-5$ for $A = -3$. So $A = 3$, $a_{13} = 6$ and $\#E(\mathbb{F}_{13}) = 2^2 + 2^2 = 8$. Here $E(\mathbb{F}_{13})$ is exactly the subgroup of order 8 found in the proof.

::: figure fig:cmul-gaussian {fig=t4-cmul-gaussian width=0.8}
The Frobenius endomorphisms $\varphi = A \pm B[i]$ of $y^2 = x^3 - x$ over $\mathbb{F}_p$, drawn as the Gaussian integers $A \pm Bi$, for the 21 primes $p \equiv 1 \pmod 4$ below 200. The 42 filled dots lie on circles of radius $\sqrt{p}$, drawn for $p = 5$, $13$ and $197$. Small grey dots mark the points of $1 + (2 + 2i)\mathbb{Z}[i]$ in the window, and every filled dot is one of them.
:::

The points with $A$ odd, $B$ even and $A + B \equiv 1 \pmod 4$ are $1 + (2 + 2i)\mathbb{Z}[i]$, since $1 + (2 + 2i)(u + vi) = (1 + 2u - 2v) + (2u + 2v)i$, and conversely each such $A + Bi$ arises from the integers $u = (A + B - 1)/4$ and $v = (B - A + 1)/4$. So the theorem says $\varphi \equiv 1$ modulo $2 + 2i$, of norm 8. @exr:cmul-gaussian-factor derives this a second way, through the isogeny $2 + 2[i]$.

## The curve y^2 = x^3 + 1

The same method works for $E : y^2 = x^3 + 1$ and $[\omega]$ of @eq:cmul-omega. Here $\omega$ is a root of $x^2 + x + 1$ in $\overline{\mathbb{F}}_p$ for a prime $p \ge 5$. The relation @eq:cmul-omega-relation and the degree formula @eq:cmul-omega-degree hold over $\mathbb{F}_p$ with the same proofs. Since $\omega^p$ is a root of $x^2 + x + 1$ as well, $\varphi[\omega] = [\omega^p]\varphi$. For $p \equiv 2 \pmod 3$ the group $\mathbb{F}_p^\times$ has no element of order 3, so $\omega^p = \omega^2$. Then $\varphi$ and $[\omega]$ do not commute, and $E$ is supersingular, as @prop:ecff-x3-plus-1 found. For $p \equiv 1 \pmod 3$ we have $\omega \in \mathbb{F}_p$ and $\varphi[\omega] = [\omega]\varphi$.

::: proposition prop:cmul-eisenstein-count (Counting points on y^2 = x^3 + 1)
Let $p \equiv 1 \pmod 3$ be a prime and $E : y^2 = x^3 + 1$ over $\mathbb{F}_p$. There are integers $a$ and $b$ with
$$ p = a^2 - ab + b^2 , \qquad a \text{ odd} , \qquad b \text{ even} , \qquad a + b \equiv 1 \pmod 3 . $$
For every such pair, $a_p = 2a - b$ and $\#E(\mathbb{F}_p) = (1 - a)^2 + (1 - a)b + b^2$.
:::

::: proof
Here $p \ge 7$, so 2 and 3 are units of $\mathbb{F}_p$. We find 12 points first. The roots $-1$, $-\omega$, $-\omega^2$ of $x^3 + 1$ lie in $\mathbb{F}_p$, so $E[2] \subseteq E(\mathbb{F}_p)$. For $P = (x, y)$ with $y \neq 0$ the tangent slope is $\lambda = 3x^2/(2y)$, and
$$ x(2P) = \lambda^2 - 2x = \frac{9x^4 - 8x(x^3 + 1)}{4y^2} = \frac{x(x^3 - 8)}{4y^2} . $$
So $2P \in \{(0, 1), (0, -1)\}$ exactly when $x = 0$ or $x^3 = 8$. This gives the two points $(0, \pm 1)$ and the six points $(2\omega^k, \pm 3)$ for $k = 0, 1, 2$, since $8 + 1 = 9$. For instance, $\lambda = 2$ at $(2, 3)$, so $2(2, 3) = (0, 2 \cdot 2 - 3) = (0, 1)$. By Section 10.1, $\{O, (0, 1), (0, -1)\}$ is the kernel of $1 - [\omega]$, a subgroup of order 3. The 12 points with $2P$ in it form a subgroup of $E(\mathbb{F}_p)$, so $12$ divides $\#E(\mathbb{F}_p)$.

If $p \mid a_p$, then $a_p = 0$ by Hasse's bound, and $\#E(\mathbb{F}_p) = p + 1 \equiv 2 \pmod 3$, which is not a multiple of 12. So $E$ is ordinary. As in the proof of @thm:cmul-gaussian-count, $\operatorname{End}(E)$ is an order in $K = \mathbb{Q}([\omega])$, a copy of $\mathbb{Q}(\sqrt{-3})$. By part 1 of @thm:cmul-orders with $d = 3$, $\mathcal{O}_K = \mathbb{Z}[(1 + \sqrt{-3})/2] = \mathbb{Z}[\omega]$, since $(1 + \sqrt{-3})/2 = 1 + \omega$. Hence $\varphi = a + b[\omega]$ with integers $a$ and $b$. By @eq:cmul-omega-degree, $p = \deg\varphi = a^2 - ab + b^2$, and
$$ \#E(\mathbb{F}_p) = \deg\bigl((1 - a) - b[\omega]\bigr) = (1 - a)^2 + (1 - a)b + b^2 = p + 1 - (2a - b) . $$
So $a_p = 2a - b$ for this pair.

Write $N(x, y) = x^2 - xy + y^2$. If $x$ or $y$ is odd, then $N(x, y)$ is odd, as the three cases odd-even, even-odd and odd-odd show. Since $4$ divides $N(1 - a, -b) = \#E(\mathbb{F}_p)$, both $1 - a$ and $b$ are even. Also $N(x, y) = (x + y)^2 - 3xy \equiv (x + y)^2 \pmod 3$. Since $3$ divides $N(1 - a, -b)$, we get $3 \mid 1 - a - b$. So the pair $(a, b)$ has the three properties.

Last, let $(a', b')$ be any pair with the properties, and put $\pi = a + b\omega$ and $\alpha = a' + b'\omega$ in $\mathbb{Z}[\omega]$. Both have norm $p$. The ring $\mathbb{Z}[\omega]$ is a unique factorization domain, and 2 and $1 - \omega$ are primes of it (@exr:ufd-eisenstein-integers). An element of prime norm is irreducible, by the argument of @exr:ufd-norm-prime. So $\alpha$ divides $p = \pi\bar{\pi}$, and $\alpha = u\pi$ or $\alpha = u\bar{\pi}$ for a unit $u$. The conditions on $(a', b')$ say that $\alpha - 1$ is divisible by 2 and by $1 - \omega$, since $\omega \equiv 1 \pmod{1 - \omega}$ and $(1 - \omega) \cap \mathbb{Z} = 3\mathbb{Z}$. The same holds for $\pi$ and for $\bar{\pi} = (a - b) - b\omega$.

Suppose $\alpha = u\pi$. Then $\alpha - \pi = (u - 1)\pi$ is divisible by 2 and by $1 - \omega$. Neither prime divides $\pi$, whose norm $p$ is prime to 6. So both divide $u - 1$, and $12 \mid N(u - 1)$. For the five units $u \neq 1$, the norm of $u - 1$ is 4, 3, 1, 3 or 1. Hence $u = 1$ and $\alpha = \pi$. In the same way $\alpha = u\bar{\pi}$ forces $\alpha = \bar{\pi}$, with $2(a - b) - (-b) = 2a - b$. So every pair gives the same $a_p$.
:::

For $p = 7$, the pair $(a, b) = (-1, 2)$ has $1 + 2 + 4 = 7$, with $a$ odd, $b$ even and $a + b = 1$. The proposition gives $a_7 = -4$ and $\#E(\mathbb{F}_7) = 4 + 4 + 4 = 12$. The other pair is $(-3, -2)$, from $\bar{\pi}$. For $p = 13$ the pair $(3, 4)$ gives $a_{13} = 2$ and 12 points.

## The general pattern

For both curves, let $K$ be the field of complex multiplication. At a prime $p = \pi\bar{\pi}$ that splits in $K$ the reduced curve is ordinary with Frobenius of norm $p$, and at the other primes it is supersingular. Deuring proved this for every curve with complex multiplication by $\mathcal{O}_K$, at every prime of good reduction [@deuring1941]. We cite it from [@cox2013, Section 14].

In the split case write $\pi = (t + s\sqrt{D})/2$ with $D = d_K$. Then $\operatorname{Tr}\pi = t$ and $4p = t^2 + |D|s^2$, which is the equation of Atkin and Morain in Section 10.5. For $y^2 = x^3 - x$ we have $D = -4$, $t = 2A$ and $s = B$. The theory leaves the sign of $t$ open in general. For our two curves the points of order 2 and 3 fixed it.

::: check chk:cmul-counting
1. Find $A$ and $a_{53}$ for $y^2 = x^3 - x$ over $\mathbb{F}_{53}$, using $53 = 7^2 + 2^2$.
2. Why does @thm:cmul-gaussian-count give $\#E(\mathbb{F}_p) \ge 8$ for every $p \equiv 1 \pmod 4$?
3. For $y^2 = x^3 + 1$ over $\mathbb{F}_{19}$, find the pair $(a, b)$ with $b > 0$ and the number of points.
:::
