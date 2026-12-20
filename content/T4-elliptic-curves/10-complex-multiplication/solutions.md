---
title: Solutions
---

## Check yourself

::: answer chk:cmul-examples
1. Since $(-x)^3 - (-x) = -(x^3 - x) = -y^2 = (-iy)^2$, the map sends $E$ to itself, with $O \mapsto O$, and it is rational. It is $[i]^3 = [-1][i] = [-i]$. 2. $\alpha = 2i$, since $2i \cdot 1 = 2i$ and $2i \cdot 2i = -4$ lie in $\Lambda_{2i}$. 3. Yes. The endomorphism $[\omega]$ is defined over $\mathbb{C}$ and is not in $\mathbb{Z}$. Its lattice is homothetic to $\Lambda_\omega$, so $\tau = \omega$ (@exr:cmul-lattice-x3-plus-1).
:::

::: answer chk:cmul-orders
1. $\beta = 3i$ gives $\operatorname{disc} = (6i)^2 = -36 = 3^2 \cdot (-4)$, so the conductor is 3. 2. No. Its norm is $(1 + 5)/4 = 3/2$, but every element of an order has integer norm by @lem:cmul-integral. 3. By @eq:cmul-end-lattice, $\operatorname{End}(E) \cong R(\Lambda)$ with $\Lambda = \varpi\mathbb{Z}[i]$. This ring contains $\mathbb{Z}[i]$, which is $\mathcal{O}_K$ for $K = \mathbb{Q}(i)$. By part 2 of @thm:cmul-orders every order of $K$ lies in $\mathcal{O}_K$, so $R(\Lambda) = \mathbb{Z}[i]$.
:::

::: answer chk:cmul-forms
1. $x \mapsto x - y$ gives $[5, -2, 1]$, the swap gives $[1, 2, 5]$, and $x \mapsto x - y$ gives $[1, 0, 4]$. 2. No: $|b| = a$ but $b < 0$. The move $x \mapsto x + y$ gives $[2, 2, 3]$, which is reduced. 3. Here $a \le \sqrt{8/3}$, so $a = 1$, $b = 0$ and $c = 2$. So $h(-8) = 1$, with the form $[1, 0, 2]$.
:::

::: answer chk:cmul-j-values
1. $\mathbb{Z}[\sqrt{-3}] = \mathcal{O}_{-12}$, so the form is $[1, 0, 3]$ with $\tau_f = \sqrt{-3}$, and $j = 54000 = 2 \cdot 30^3$. 2. Then $\operatorname{Re}\tau_f = -b/(2a)$ is $0$ or $-1/2$, so $q = e^{2\pi i\tau_f}$ is real. The coefficients of @eq:cmul-q-expansion are integers, so $j(\tau_f)$ is real. 3. Two, since $\mathbb{Z}[\sqrt{-5}] = \mathcal{O}_{-20}$, $h(-20) = 2$ and @prop:cmul-forms-curves applies.
:::

::: answer chk:cmul-integrality
1. The only primitive reduced form of discriminant $-16$ is $[1, 0, 4]$, since $[2, 0, 2]$ is not primitive. So $H_{-16}(x) = x - j(2i) = x - 287496$. 2. By @eq:cmul-h-20 the roots are $632000 \pm \sqrt{632000^2 + 681472000} = 632000 \pm 282880\sqrt5$, and $\sqrt5$ is irrational. 3. Its $j$ is rational and has degree $h(D)$ over $\mathbb{Q}$ by @thm:cmul-integrality, so $h(D) = 1$.
:::

::: answer chk:cmul-counting
1. $A + B = 9 \equiv 1 \pmod 4$, so $A = 7$ and $a_{53} = 14$. 2. The 8 points of the proof lie in $E(\mathbb{F}_p)$. 3. $19 = 5^2 - 5 \cdot 2 + 2^2$ with $5$ odd, $2$ even and $5 + 2 \equiv 1 \pmod 3$. So $a_{19} = 8$ and $\#E(\mathbb{F}_{19}) = 16 - 8 + 4 = 12$.
:::

## Exercises

::: solution exr:cmul-forms-twenty
Here $3a^2 \le 20$, so $a \in \{1, 2\}$, and $b$ is even since $b^2 \equiv -20 \pmod 4$. For $a = 1$, $b = 0$ and $c = 20/4 = 5$. For $a = 2$, $b \in \{0, 2\}$. Then $b = 0$ gives $c = 20/8$, not an integer, and $b = 2$ gives $c = 24/8 = 3$. The reduced forms are $[1, 0, 5]$ and $[2, 2, 3]$, so $h(-20) = 2$. Their roots are $\sqrt{-5} \approx 2.236i$ on the imaginary axis and $(-1 + \sqrt{-5})/2 \approx -0.5 + 1.118i$ on the left edge.
:::

::: solution exr:cmul-sqrt-minus-three
(a) With $\beta = \sqrt{-3}$, @eq:cmul-disc gives $(2\sqrt{-3})^2 = -12 = 2^2 \cdot (-3)$, so the conductor is 2. Indeed $\mathbb{Z} + 2\mathbb{Z}[\omega] = \mathbb{Z} + \mathbb{Z}(-1 + \sqrt{-3}) = \mathbb{Z}[\sqrt{-3}]$. (b) A unit has norm $x^2 + 3y^2 = 1$, so $y = 0$ and $x = \pm1$. Of the six units of $\mathbb{Z}[\omega]$ only $\pm1$ lie in $\mathcal{O}$, since $\omega \notin \mathbb{Z}[\sqrt{-3}]$. (c) $[1, 0, 3]$ has $\tau_f = \sqrt{-12}/2 = \sqrt{-3}$. For $D = -12$, $a \le 2$ and $b$ is even. For $a = 1$ we get $[1, 0, 3]$. For $a = 2$, $b = 0$ gives $c = 12/8$, and $b = 2$ gives $[2, 2, 2]$, which is not primitive. So $h(-12) = 1$.
:::

::: solution exr:cmul-j-i
The terms are $1/q \approx 535.4917$, $744$, $c_1q \approx 367.6696$, $c_2q^2 \approx 74.9561$, $c_3q^3 \approx 5.6287$, $c_4q^4 \approx 0.2462$ and $c_5q^5 \approx 0.0076$. The partial sums are $535.492$, $1279.492$, $1647.161$, $1722.117$, $1727.746$, $1727.992$ and $1728.000$. From $c_1q$ on, each term is less than a quarter of the one before, so the sum settles fast.
:::

::: solution exr:cmul-primary
For $p = 5 = 1^2 + 2^2$ the pairs are $(\pm1, \pm2)$ and $(\pm2, \pm1)$. With $B$ even we keep $(\pm1, \pm2)$. Then $A + B$ is $3$ or $-1$ for $A = 1$, and $1$ or $-3$ for $A = -1$. So $A = -1$ and $a_5 = -2$. The values of $x^3 - x$ at $x = 0, \dots, 4$ are $0, 0, 1, 4, 0$, so there are $3 + 2 + 2 = 7$ affine points and $\#E(\mathbb{F}_5) = 8 = 5 + 1 + 2$.

For $p = 17 = 1^2 + 4^2$ we keep $(\pm1, \pm4)$. Then $A + B$ is $5$ or $-3$ for $A = 1$, both $\equiv 1 \pmod 4$, and $3$ or $-5$ for $A = -1$. So $A = 1$ and $a_{17} = 2$. The value $x^3 - x$ is 0 at $x = 0, 1, 16$. It is a nonzero square at $x = 4, 5, 7, 10, 12, 13$, with values $9, 1, 13, 4, 16, 8$, and a nonsquare at the other eight $x$. So $\#E(\mathbb{F}_{17}) = 1 + 3 + 12 = 16 = 17 + 1 - 2$.
:::

::: solution exr:cmul-lean-i-four
Since $i^2 = -1$, $i^4 = (i^2)^2 = 1$, and $i^2 = -1 \neq 1$. The isomorphism @eq:cmul-end-lattice is a ring isomorphism that sends $[i]$ to $i$. So $[i]^4 = 1$ and $[i]^2 = [-1] \neq 1$, and $[i]$ has order 4.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.NormNum.Eq

example : Complex.I ^ 4 = 1 ∧ Complex.I ^ 2 ≠ 1 := by
  refine ⟨?_, ?_⟩
  · rw [show (4 : ℕ) = 2 * 2 by norm_num, pow_mul, Complex.I_sq]
    norm_num
  · rw [Complex.I_sq]
    norm_num
```
:::

::: solution exr:cmul-h-twenty-three
(a) Here $3a^2 \le 23$, so $a \le 2$, and $b$ is odd. For $a = 1$, $b = 1$ and $c = 24/4 = 6$. For $a = 2$, $b = \pm1$ and $c = 24/8 = 3$. Both signs are allowed, since $|b| < a < c$. So $h(-23) = 3$. (b) The roots are $\tau = (-1 + \sqrt{-23})/4$ for $[2, 1, 3]$ and $(1 + \sqrt{-23})/4 = -\bar\tau$ for $[2, -1, 3]$. Then $e^{2\pi i(-\bar\tau)}$ is the conjugate of $q = e^{2\pi i\tau}$, and the $c_n$ are real, so the two values of $j$ are conjugate. For $[1, 1, 6]$, $b = a$ and $q$ is real. (c) The sum is $-3493225.69997 + 2 \cdot 737.84998 = -3491750.00001$, which matches $-3491750$ to the digits shown.
:::

::: solution exr:cmul-omega
(a) $[\omega]^2[\omega] = [\omega]^3 = 1 = [\deg[\omega]]$, so $[\omega]^2$ is the dual by part 1 of @thm:isog-dual. By @eq:cmul-omega-relation it equals $-1 - [\omega]$. (b) By parts 1, 4 and 5 of @thm:isog-dual, $\deg(a + b[\omega])$ is $(a + b[\omega])(a + b[\omega]^2) = a^2 + ab([\omega] + [\omega]^2) + b^2[\omega]^3 = a^2 - ab + b^2$. (c) The solutions of $a^2 - ab + b^2 = 3$ are $\pm(1, -1)$, $\pm(2, 1)$ and $\pm(1, 2)$. They give $\pm(1 - [\omega])$, $\pm(2 + [\omega])$ and $\pm(1 + 2[\omega])$. Here $[\omega](1 - [\omega]) = 1 + 2[\omega]$ and $[\omega]^2(1 - [\omega]) = -2 - [\omega]$, so each is $u(1 - [\omega])$ for one of the six units $u$. A unit is an automorphism, so $\ker u(1 - [\omega]) = \ker(1 - [\omega]) = \{O, (0, \pm1)\}$ by Section 10.1.
:::

::: solution exr:cmul-a-thirteen
As in Section 10.6, $A = 3$, $a_{13} = 6$ and $\#E(\mathbb{F}_{13}) = 8$. The value $x^3 - x$ is 0 at $x = 0, 1, 12$. It is 3 at $x = 5$ and 10 at $x = 8$, both squares, since $4^2 = 16 \equiv 3$ and $6^2 = 36 \equiv 10$. At the other eight $x$ it is a nonsquare. So $E(\mathbb{F}_{13})$ is $O$, $(0, 0)$, $(1, 0)$, $(12, 0)$, $(5, \pm4)$ and $(8, \pm6)$, eight points. Here $i = 5$, since $5^2 = 25 \equiv -1$. So $(5, \pm4)$ is $(i, \pm(1 - i))$ and $(8, \pm6)$ is $(-i, \pm(1 + i))$. These four have $2P = (0, 0)$ by the proof, and the others are in $E[2]$.
:::

::: solution exr:cmul-lattice-x3-plus-1
(a) For $y^2 = x^3 + ax + b$, $c_4 = -48a$ and $c_6 = -864b$. With $a = 0$ and $b = 1$, @thm:ctor-j-agree gives $g_2 = 0$ and $g_3 = -864/216 = -4$. (b) By @eq:ell-scaling, $g_2(\omega\Lambda) = \omega^{-4} \cdot 0 = 0$ and $g_3(\omega\Lambda) = \omega^{-6}g_3(\Lambda) = g_3(\Lambda)$. By @thm:ctor-j-agree exactly one lattice has these invariants, so $\omega\Lambda = \Lambda$. (c) Since $\omega c \in \Lambda$, the lattice $c(\mathbb{Z} + \mathbb{Z}\omega)$ lies in $\Lambda$. Let $\mu \in \Lambda$, and choose $\nu \in \mathbb{Z}[\omega]$ with $|\mu/c - \nu| \le 1/\sqrt3$. Then $\mu - \nu c \in \Lambda$ and $|\mu - \nu c| \le |c|/\sqrt3 < |c|$. By the choice of $c$, $\mu = \nu c$.
:::

::: solution exr:cmul-seven-isogeny
(a) $x_0^2 = (49 - 14\sqrt{-7} - 7)/4 = (21 - 7\sqrt{-7})/2$ and $7x_0 = (-49 + 7\sqrt{-7})/2$. So $x_0^2 + 7x_0 + 14 = -14 + 14 = 0$. Then $A = -21/2 + (3/2)\sqrt{-7}$ and $B = (63 - 21\sqrt{-7})/2 - 35 = -7/2 - (21/2)\sqrt{-7}$. (b) $A' = 21 - 3\sqrt{-7}$. Since $A^2 = (189 - 63\sqrt{-7})/2$ and $4B = -14 - 42\sqrt{-7}$, we get $B' = 217/2 + (21/2)\sqrt{-7} = (7/2)(31 + 3\sqrt{-7})$. (c) We have $A'^2 = 378 - 126\sqrt{-7}$, so
$$ A'^2 - 3B' = \tfrac{105}{2}(1 - 3\sqrt{-7}) , \qquad A'^2 - 4B' = 16B = -56(1 + 3\sqrt{-7}) . $$
Next $(1 - 3\sqrt{-7})^3 = -188 + 180\sqrt{-7}$, and $(31 + 3\sqrt{-7})^2(1 + 3\sqrt{-7}) = (898 + 186\sqrt{-7})(1 + 3\sqrt{-7}) = 16(-188 + 180\sqrt{-7})$. So the formula $j = 256(A'^2 - 3B')^3/(B'^2(A'^2 - 4B'))$ of the proof gives
$$ j = \frac{256 \cdot 105^3/8}{(49/4) \cdot 16 \cdot (-56)} = -\frac{37044000}{10976} = -3375 . $$
:::

::: solution exr:cmul-compute
(a) `J` returns $-262537412640768000.000\ldots$, with the first 40 decimals 0. This equals $-640320^3$. The imaginary part is about $10^{-61}$, a rounding error, since $b = a$ makes $q$ real. (b) There are 50 discriminants in the range, and all 50 calls succeed at 200 bits, with the same output as at 400 bits. The largest degree is $h(-95) = 8$. The largest coefficient is the constant term of $H_{-95}$, which is $107789694576540010002976771996177148681640625 \approx 1.08 \cdot 10^{44}$, which has 147 bits. (c) For $D = -95$, `Hilbert` fails at 128 bits and succeeds at 160.
:::

::: solution exr:cmul-reduced-unique-proof
(a) If $|x| \ge |y|$, then $f(x, y) \ge ax^2 - |b||x||y| + cy^2 \ge (a - |b|)x^2 + cy^2 \ge (a - |b| + c)y^2$, since $a \ge |b|$. The case $|y| \ge |x|$ is the same with $c \ge |b|$.

(b) At coprime $(x, y)$: if $y = 0$, then $x = \pm1$ and $f = a$. If $x = 0$, then $f = c \ge a$. If $xy \ne 0$, then (a) gives $f \ge a - |b| + c \ge c \ge a$. So $a$ is the least value.

(c) Let $g$ have columns $(p, r)$ and $(q, s)$. Then $a' = f(p, r)$ and $c' = f(q, s)$, and $g$ permutes the coprime pairs. So $f$ and $f'$ take the same values there, and $a' = a$ by (b). Suppose $a < c$. By (b) the value $a$ occurs only at $\pm(1, 0)$, so $(p, r) = \pm(1, 0)$. Then $g = \pm\begin{pmatrix} 1 & q \\ 0 & 1 \end{pmatrix}$, and $f'$ has middle coefficient $b' = b + 2aq$. Both $b$ and $b'$ lie in $(-a, a]$, so $|2aq| < 2a$, $q = 0$ and $f' = f$. If $a' < c'$, the same argument with $f = f' \circ g^{-1}$ gives $f = f'$. Otherwise $a = c$ and $a' = c'$. Then $b^2 = D + 4a^2 = b'^2$, and $b, b' \ge 0$ by @def:cmul-reduced, so again $f' = f$.
:::

::: solution exr:cmul-orders-proof
Let $\alpha = x + y\sqrt{-d}$ with $\operatorname{Tr}\alpha = 2x \in \mathbb{Z}$ and $N(\alpha) = x^2 + dy^2 \in \mathbb{Z}$. Put $u = 2x$. Then $4dy^2 = 4N(\alpha) - u^2 \in \mathbb{Z}$. If $y = r/s$ in lowest terms, then $s^2 \mid 4d$, and $s \mid 2$ since $d$ is squarefree. So $y = v/2$ with $v \in \mathbb{Z}$, and $u^2 + dv^2 \equiv 0 \pmod 4$. Squares are 0 or $1 \pmod 4$.

If $d \equiv 1 \pmod 4$, then $u^2 + v^2 \equiv 0$ forces $u$ and $v$ even. If $d \equiv 2 \pmod 4$, then $u$ is even, then $2v^2 \equiv 0 \pmod 4$, so $v$ is even. In both cases $-d \equiv 2, 3 \pmod 4$ and $\alpha \in \mathbb{Z}[\sqrt{-d}]$. If $d \equiv 3 \pmod 4$, then $u^2 - v^2 \equiv 0$, so $u \equiv v \pmod 2$ and $\alpha = (u - v)/2 + v(1 + \sqrt{-d})/2$. Conversely, $\sqrt{-d}$ has trace 0 and norm $d$, and $(1 + \sqrt{-d})/2$ has trace 1 and norm $(1 + d)/4 \in \mathbb{Z}$ when $d \equiv 3 \pmod 4$. Each generator $\beta$ satisfies $\beta^2 = \operatorname{Tr}(\beta)\beta - N(\beta)$, so $\mathbb{Z} + \mathbb{Z}\beta$ is closed under multiplication. Sums and products of its elements again have integer trace and norm. So $\mathcal{O}_K = \mathbb{Z} + \mathbb{Z}\beta$ is an order. By @eq:cmul-disc its discriminant is $(2\sqrt{-d})^2 = -4d$ or $(\sqrt{-d})^2 = -d$.
:::

::: solution exr:cmul-gaussian-factor
(a) $(1 + [i])(0, 0) = (0, 0) + (0, 0) = O$. Since $\deg(1 + [i]) = 2$, its kernel has at most 2 points by @thm:isog-kernel-degree, so it is $\{O, (0, 0)\}$. (b) $P \in \ker(2 + 2[i])$ exactly when $2P \in \ker(1 + [i])$, which defines $H$. Since $\#H = 8 = \deg(2 + 2[i])$, the map is separable by @thm:isog-kernel-degree. (c) $H \subseteq E(\mathbb{F}_p) = \ker(1 - \varphi)$, and $1 - \varphi \neq 0$. By @lem:isog-factor, $1 - \varphi = \lambda(2 + 2[i])$ with $\lambda \in \operatorname{End}(E) = \mathbb{Z}[[i]]$. Write $\lambda = u + v[i]$. Then $\varphi = 1 - (2u - 2v) - (2u + 2v)[i]$, so $A = 1 - 2u + 2v$ is odd, $B = -2u - 2v$ is even, and $A + B = 1 - 4u \equiv 1 \pmod 4$.
:::

::: solution exr:cmul-real-boundary
(a) The series $g_2 = 60\sum\lambda^{-4}$ and $g_3 = 140\sum\lambda^{-6}$ over $\lambda \neq 0$ give conjugate values on $\bar{\Lambda} = \{\bar\lambda : \lambda \in \Lambda\}$. So $j(\bar\Lambda) = \overline{j(\Lambda)}$ by @eq:ell-j. Since $\bar\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\bar\tau = \Lambda_{-\bar\tau}$, $j(-\bar\tau) = \overline{j(\tau)}$. (b) It suffices that $j(-\bar\tau) = j(\tau)$. On the imaginary axis $-\bar\tau = \tau$. On the edges $\operatorname{Re}\tau = \mp1/2$ we have $-\bar\tau = \tau \pm 1$. On the arc $\bar\tau = 1/\tau$, so $-\bar\tau = -1/\tau = S\tau$. In each case $-\bar\tau$ is equivalent to $\tau$. (c) If $j(\tau)$ is real, then $j(-\bar\tau) = j(\tau)$, so $-\bar\tau = g\tau$ for some $g$ by @thm:ell-uniformization. Both points lie in $F$. If they are equal, $\tau$ lies on the imaginary axis. Otherwise, by the second claim of @prop:ell-fundamental-domain, $\tau$ lies on the boundary of $F$.
:::

::: solution exr:cmul-eisenstein-proof
(a) The 12 points are the $P$ with $2P \in \ker(1 - [\omega])$, which is $\ker 2(1 - [\omega])$. Its degree is $4 \cdot 3 = 12$, equal to the number of kernel points, so it is separable by @thm:isog-kernel-degree. (b) The kernel lies in $E(\mathbb{F}_p) = \ker(1 - \varphi)$. By @lem:isog-factor, $1 - \varphi = 2(1 - [\omega])\lambda$ with $\lambda \in \operatorname{End}(E) = \mathbb{Z}[[\omega]]$. (c) Then $1 - \varphi = (1 - a) - b[\omega]$ is divisible by 2, so $a$ is odd and $b$ is even. It is also divisible by $1 - \omega$. Since $\omega \equiv 1 \pmod{1 - \omega}$, the integer $1 - a - b$ is divisible by $1 - \omega$. Taking norms, $3 \mid (1 - a - b)^2$, so $a + b \equiv 1 \pmod 3$.
:::

::: solution exr:cmul-gauss1801
(a) Gauss's $ax^2 + 2bxy + cy^2$ is our $[a, 2b, c]$, with discriminant $4b^2 - 4ac = 4(b^2 - ac) = -4n$. The condition $\gcd(a, 2b, c) = 1$ is our primitivity. (b) If $B^2 - 4ac = -4n$, then $B^2 \equiv 0 \pmod 4$, so $B$ is even. Equivalence is by $\mathrm{SL}_2(\mathbb{Z})$ in both settings, so the class counts agree. (c) The values $D = -4n$ in @eq:cmul-class-one-list are $-4, -8, -12, -16, -28$, so $n = 1, 2, 3, 4, 7$, with the forms $x^2 + ny^2$. The list covers $|D| \le 400$. Gauss also counted forms such as $2x^2 + 2xy + 2y^2$, with $\gcd(a, b, c) = 1$ in his notation but $\gcd(a, 2b, c) = 2$, which our count leaves out.
:::

::: solution exr:cmul-heegner1952
(a) Let $m = x^2 + x + k$ be composite with $0 \le x \le k - 2$, and $\ell$ its least prime factor. Then $\ell^2 \le m \le k^2 - 2k + 2 < k^2$, so $\ell \le k - 1$. The form $f = [\ell, 2x + 1, m/\ell]$ has discriminant $(2x + 1)^2 - 4m = 1 - 4k = -p$. A prime dividing all three coefficients would have its square dividing $p$, so $f$ is primitive, and $f(1, 0) = \ell$. The form $[1, 1, k]$ has $x^2 + xy + ky^2 = (x + y/2)^2 + (k - 1/4)y^2$. Its values are squares when $y = 0$, and at least $k - 1/4$ otherwise. So it does not take the prime value $\ell$. Equivalent forms take the same values, so $h(-p) \ge 2$.

(b) If $h(-p) > 1$, there is a reduced form $[a, b, c]$ with $a \ge 2$, since $a = 1$ forces $[1, 1, k]$. Here $b$ is odd, so put $x = (|b| - 1)/2$. Then $4(x^2 + x + k) = b^2 + p = 4ac$, and $x^2 + x + k = ac$ is composite since $c \ge a \ge 2$. Also $3a^2 \le p$ gives $x \le (a - 1)/2 \le k - 2$, as $p \ge 11$ here.

(c) By @thm:cmul-class-one and @eq:cmul-class-one-list, $h(-p) = 1$ for the primes $p = 7, 11, 19, 43, 67, 163$ only, so $k = 2, 3, 5, 11, 17, 41$. For $k = 41$ the values from $x = 0$ to $39$ run $41, 43, 47, 53, \dots, 1601$, all prime. At $x = 40$ the value is $41^2$.
:::
