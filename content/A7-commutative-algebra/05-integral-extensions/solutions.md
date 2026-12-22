---
title: Solutions
---

## Check yourself

::: answer chk:intx-opening
1. By @eq:intx-omega, $\omega^3 = \omega^2 - \omega = -1$. Then $\omega^5 = \omega^3 \omega^2 = -(\omega - 1) = 1 - \omega$.
2. $x^2 - x - 1$, since $\bigl((1 + \sqrt 5)/2\bigr)^2 = (3 + \sqrt 5)/2 = (1 + \sqrt 5)/2 + 1$.
3. $N(2 + \omega) = 4 + 2 + 1 = 7$, and its conjugate is $2 + \bar\omega = 3 - \omega$. Indeed $(2 + \omega)(3 - \omega) = 6 + \omega - \omega^2 = 7$.
:::

::: answer chk:intx-integral
1. Here $i \cdot 1 = i$ and $i \cdot i = -1$, so $P = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and $\det(xI_2 - P) = x^2 + 1$. The trick returns $i^2 + 1 = 0$.
2. It is generated as a ring by $\tfrac12$. Finitely many elements of $\mathbb{Z}[\tfrac12]$ have a common denominator $2^N$, so their $\mathbb{Z}$-span misses $2^{-N-1}$.
3. Multiplying @eq:intx-integral-equation by $a^n$ gives $(ab)^n + a a_1 (ab)^{n-1} + \dots + a^n a_n = 0$. For $a + b$, the polynomial $f(x - a)$ is monic of degree $n$ over $A$, with the root $a + b$.
:::

::: answer chk:intx-closure
1. $(3 + \sqrt{-7})/2$ has $t = 3$ and $n = (9 + 7)/4 = 4$, so it is integral, a root of $x^2 - 3x + 4$. $(1 + \sqrt{-7})/4$ has $t = \tfrac12$, so it is not.
2. $3 \equiv 3$ and $-6 \equiv 2 \pmod 4$, so $\mathbb{Z}[\sqrt 3]$ and $\mathbb{Z}[\sqrt{-6}]$ are integrally closed. $13 \equiv 1 \pmod 4$, so $(1 + \sqrt{13})/2$ is missing from $\mathbb{Z}[\sqrt{13}]$.
3. Let $S = \mathbb{Z} \setminus p\mathbb{Z}$. The integral closure of $\mathbb{Z}[\sqrt{-3}]$ in $\mathbb{Q}(\sqrt{-3})$ is $\mathbb{Z}[\omega]$ by @prop:intx-quadratic. By part 1 of @prop:intx-normal-local, the integral closure of $S^{-1}\mathbb{Z}[\sqrt{-3}]$ in $\mathbb{Q}(\sqrt{-3})$ is $S^{-1}\mathbb{Z}[\omega]$. For $p = 3$, $2 \in S$ and $\omega = (1 + \sqrt{-3})/2$ lies in $S^{-1}\mathbb{Z}[\sqrt{-3}]$, so the two rings agree. For $p = 2$, every element of $S^{-1}\mathbb{Z}[\sqrt{-3}]$ is $(a + b\sqrt{-3})/s$ with $s$ odd, and $\omega$ is not of this form.
:::

::: answer chk:intx-going-up
1. $\mathbb{Z}[\sqrt{-5}]/(2) \cong \mathbb{F}_2[x]/(x^2 + 1) = \mathbb{F}_2[x]/((x + 1)^2)$ has one prime. So the one prime over $2$ is $(2, 1 + \sqrt{-5})$, and incomparability has nothing to check.
2. $(x - 1, y - 1)$ and $(x - 1, y + 1)$, the two points over $x = 1$ of the parabola $x = y^2$.
3. $\mathbb{Q}$ is not integral over $\mathbb{Z}$, since $\tfrac12$ is not integral. And $\dim \mathbb{Q} = 0 \ne 1 = \dim \mathbb{Z}$.
:::

::: answer chk:intx-going-down
1. The primes over $(5)$ are $(2 + i)$ and $(2 - i)$. A prime over $(5)$ contains $5 = (2 + i)(2 - i)$, so it contains $2 + i$ or $2 - i$. Both $(2 + i)$ and $(2 - i)$ lie over $(5)$, so by @prop:intx-incomparability the prime is one of them. Modulo $(x - 2, 2 - i)$ we have $i \equiv 2$, so $2 + i \equiv 4 \not\equiv 0$ in $\mathbb{F}_5$. Only $(2 - i)$ lies inside.
2. If $as = 0$ in the domain $B$, then $a = 0$ or $s = 0$. But $0 \in \mathfrak{p}'$ and $0 \in \mathfrak{q}$.
3. Yes. The base $\mathbb{Z}$ is integrally closed, and $\mathbb{Z}[\sqrt{-3}]$ is a domain. It need not be integrally closed itself. Directly: any $\mathfrak{q}$ over $(p)$ contains $(0)$, which lies over $(0)$.
:::

::: answer chk:intx-gaussian
1. The roots of $x^2 + 1$ modulo $13$ are $5$ and $8$. Then $(13, i - 5) = (3 + 2i)$, since $3 + 2 \cdot 5 = 13$ and $N(3 + 2i) = 13$. Likewise $(13, i - 8) = (13, i + 5) = (3 - 2i)$.
2. Suppose $(3) = IJ$. The ideal $(3)$ is prime and contains $IJ$, so it contains $I$, say. Also $(3) = IJ \subseteq I$, so $I = (3)$. Then $3 \in 3J$, so $1 \in J$.
3. Modulo $7$, $x^2 + 5 \equiv x^2 - 2 = (x - 3)(x + 3)$, so $g = 2$ and $f = 1$. Modulo $11$, $x^2 + 5 \equiv x^2 - 6$, and $6$ is not a square modulo $11$. So $g = 1$ and $f = 2$.
:::

::: answer chk:intx-finite
1. $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(2i) = 0$ and $\operatorname{Tr}(-4) = -8$, so $\operatorname{disc}\mathbb{Z}[2i] = -16 = 2^2 \cdot (-4)$. The index is $2$.
2. $1/2$ and $\sqrt 2/4$. For instance $\operatorname{Tr}(\sqrt 2 \cdot \sqrt 2/4) = \operatorname{Tr}(\tfrac12) = 1$.
3. Here $L = K$, and the trace from $L$ to $K$ is the identity. So $\operatorname{Tr}(\omega) = \omega \notin A$, though $\omega$ is integral over $A$. The minimal polynomial $x - \omega$ does not lie in $A[x]$, so @lem:intx-minpoly fails.
:::

## Exercises

::: solution exr:intx-sqrt2-sqrt3
Let $\alpha = \sqrt 2 + \sqrt 3$. Then $\alpha^2 = 5 + 2\sqrt 6$, so $(\alpha^2 - 5)^2 = 24$ and $\alpha^4 - 10\alpha^2 + 1 = 0$. Next, $\alpha^3 = 11\sqrt 2 + 9\sqrt 3$, so $\sqrt 2 = (\alpha^3 - 9\alpha)/2$ and $\sqrt 3 = \alpha - \sqrt 2$ lie in $\mathbb{Q}(\alpha)$. So $\mathbb{Q}(\alpha) = \mathbb{Q}(\sqrt 2, \sqrt 3)$. If $\sqrt 3 = a + b\sqrt 2$ with $a, b \in \mathbb{Q}$, then $2ab = 0$, and $a^2 = 3$ or $2b^2 = 3$, which is impossible. So $\sqrt 3 \notin \mathbb{Q}(\sqrt 2)$, the degree is $4$, and the polynomial of degree $4$ is irreducible. It is monic over $\mathbb{Z}$, so $\alpha$ is integral.
:::

::: solution exr:intx-half
Suppose $2^{-n} + a_1 2^{-n+1} + \dots + a_n = 0$ with $a_i \in \mathbb{Z}$. Multiplying by $2^n$ gives $1 + 2a_1 + 4a_2 + \dots + 2^n a_n = 0$. Modulo $2$ this says $1 \equiv 0$.
:::

::: solution exr:intx-sqrt5
With $\varphi = (1 + \sqrt 5)/2$, $\varphi^2 = (3 + \sqrt 5)/2 = \varphi + 1$. The elements of $\mathbb{Z}[\sqrt 5]$ are $a + b\sqrt 5$ with integers $a, b$, and $\varphi$ has $a = b = \tfrac12$. It lies in the field of fractions $\mathbb{Q}(\sqrt 5)$ and is integral, so $\mathbb{Z}[\sqrt 5]$ is not integrally closed.
:::

::: solution exr:intx-tower
1. Write $z \in A''$ as $\sum_j a'_j y_j$ with $a'_j \in A'$, and each $a'_j = \sum_i a_{ij} x_i$ with $a_{ij} \in A$. Then $z = \sum_{i, j} a_{ij} x_i y_j$.
2. An equation @eq:intx-integral-equation with $a_i \in A$ has its coefficients in every ring $A' \supseteq A$.
3. For part 2 of the proposition, $b_l$ is integral over $A_{l-1}$ by step 2. So $A_l$ is a finite $A_{l-1}$-module by @thm:intx-integral-criteria, and step 1 with induction gives the claim. Part 4 is the same argument for $B' \subseteq B'[c]$. For $\mathbb{Z}[\sqrt 2, \sqrt 3]$, $\mathbb{Z}[\sqrt 2]$ has the generators $1, \sqrt 2$, and $\mathbb{Z}[\sqrt 2][\sqrt 3]$ the generators $1, \sqrt 3$ over it. So $1, \sqrt 2, \sqrt 3, \sqrt 6$ generate.
:::

::: solution exr:intx-ufd-normal
1. Write $a$ and $b$ as units times products of primes. Cancel each prime that occurs in both, as often as it occurs in both. This stops, since $b$ has finitely many prime factors.
2. The proof is the one of @prop:intx-ufd-normal. The ring $k[x, y]$ is a unique factorization domain by A4, @cor:pring-z-ufd, so it is integrally closed.
3. $\omega$ lies in $\mathbb{Q}(\sqrt{-3})$, is integral, and is not in $\mathbb{Z}[\sqrt{-3}]$. So $\mathbb{Z}[\sqrt{-3}]$ is not integrally closed, and by the proposition it is not a unique factorization domain. In @eq:intx-four, the elements $2$ and $1 \pm \sqrt{-3}$ have norm $4$, and no element has norm $2$, since $a^2 + 3b^2 = 2$ has no solution. So all three are irreducible. The units of $\mathbb{Z}[\sqrt{-3}]$ are $\pm 1$, since $a^2 + 3b^2 = 1$ forces $b = 0$. So $2$ is not a unit times $1 \pm \sqrt{-3}$.
:::

::: solution exr:intx-quadratic
1. Put $t = 2r$ and $w = 2s$. Then $4n = t^2 + 3w^2$, so $3w^2 \in \mathbb{Z}$, and $w \in \mathbb{Z}$ since the denominator of $w$ squared divides $3$. Now $t^2 + 3w^2 \equiv t^2 - w^2 \equiv 0 \pmod 4$, and squares are $0$ or $1$ modulo $4$, so $t \equiv w \pmod 2$. Then $x = (t - w)/2 + w\omega \in \mathbb{Z}[\omega]$.
2. As in step 1, $w \in \mathbb{Z}$ and $t^2 + 5w^2 \equiv t^2 + w^2 \equiv 0 \pmod 4$. This forces $t$ and $w$ even, so $r, s \in \mathbb{Z}$. Conversely, both rings are integral over $\mathbb{Z}$, since $\omega$ and $\sqrt{-5}$ are roots of monic integer polynomials. So each ring is the whole integral closure.
3. $N(a + b\omega) = a^2 + ab + b^2$. Since $4N = (2a + b)^2 + 3b^2$, norm $1$ forces $|b| \le 1$ and norm $3$ forces $|b| \le 2$. Trying these $b$ gives the lists. The norm $1$ gives the six units $\pm 1$, $\pm\omega$ and $\pm(1 - \omega)$. The norm $3$ gives $\pm(1 + \omega)$, $\pm(2 - \omega)$ and $\pm(1 - 2\omega)$, the six associates of $\sqrt{-3} = 2\omega - 1$.
:::

::: solution exr:intx-field
1. If $a_n = 0$, then $b(b^{n-1} + \dots + a_{n-1}) = 0$. For $b \ne 0$ in a domain the second factor is zero, an equation of smaller degree.
2. The proof is the one of @prop:intx-field. In $k[x]/(x^2)$ the class of $x$ is a root of $T^2$, so the ring is integral over the field $k$, but $x$ is nilpotent and not a unit.
3. The proof is the one of part 2. $\mathbb{Z}[i]/(1 + i) \cong \mathbb{F}_2$, so $(1 + i)$ is maximal. It contains $2 = -i(1 + i)^2$ and not $1$, so $(1 + i) \cap \mathbb{Z} = (2)$, which is maximal as the proposition says.
:::

::: solution exr:intx-cusp
1. $A \subseteq k[x] \subseteq k(x)$, and $x = x^3/x^2$ lies in the field of fractions of $A$. So both fields are $k(x)$.
2. $x$ is a root of $T^2 - x^2 \in A[T]$, so $k[x] = A[x]$ is integral by @prop:intx-tower. It is a unique factorization domain, so integrally closed.
3. An element of $k(x)$ integral over $A$ is integral over $k[x]$, so it lies in $k[x]$. Conversely $k[x]$ is integral over $A$. So the closure is $k[x]$, which contains $x \notin A$.
:::

::: solution exr:intx-discriminant
1. $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\sqrt{-5}) = 0$ and $\operatorname{Tr}(-5) = -10$. The dual basis is $1/2$ and $-\sqrt{-5}/10$. The lattice $\mathbb{Z}\tfrac12 + \mathbb{Z}\tfrac{\sqrt{-5}}{10}$ contains $\mathbb{Z} + \mathbb{Z}\sqrt{-5}$ with index $2 \cdot 10 = 20 = \lvert -20 \rvert$.
2. Multiplication by $\sqrt 2$ has the characteristic polynomial $(x^2 - 2)^2$ on $\mathbb{Q}(\sqrt 2, \sqrt 3)$, so $\operatorname{Tr}(\sqrt 2) = 0$, and likewise for $\sqrt 3$ and $\sqrt 6$. A product of two different basis vectors is a rational multiple of $\sqrt 2$, $\sqrt 3$ or $\sqrt 6$, with trace $0$. The squares $1, 2, 3, 6$ have the traces $4, 8, 12, 24$. So the discriminant is $4 \cdot 8 \cdot 12 \cdot 24 = 9216$.
3. $y = (\sqrt 2 + \sqrt 6)/2$ has $y^2 = (8 + 4\sqrt 3)/4 = 2 + \sqrt 3$, so $(y^2 - 2)^2 = 3$ and $y^4 - 4y^2 + 1 = 0$. In the basis $1, \sqrt 2, \sqrt 3, \sqrt 6$, $y$ has the coordinates $0, \tfrac12, 0, \tfrac12$, so $y \notin \mathbb{Z}[\sqrt 2, \sqrt 3]$.
:::

::: solution exr:intx-integral-criteria
1. Let $\theta(m_i) = p_{i1} m_1 + p_{i2} m_2$ and $Q = xI_2 - P$. Its adjugate is $\begin{pmatrix} x - p_{22} & p_{12} \\ p_{21} & x - p_{11} \end{pmatrix}$, and multiplying $Q (m_1, m_2)^{\mathsf T} = 0$ by it gives $\det(Q) m_i = 0$. Here $\det Q = x^2 - (p_{11} + p_{22})x + (p_{11}p_{22} - p_{12}p_{21})$, with both lower coefficients in $I$.
2. $C = \mathbb{Z}[\sqrt[3]{2}, \sqrt 2]$ is spanned by the six products $\sqrt[3]{2}^a \sqrt 2^b$ with $a < 3$ and $b < 2$. It contains $\sqrt[3]{2} + \sqrt 2$.
3. Take $A = \mathbb{Z}$, $b = \tfrac12 \in \mathbb{Q}$ and $M = \mathbb{Z}/3$, where $\tfrac12$ acts as $2$, the inverse of $2$ modulo $3$. Then $M$ is a nonzero $\mathbb{Z}[\tfrac12]$-module, finite over $\mathbb{Z}$, but $3M = 0$, so it is not faithful.
:::

::: solution exr:intx-lying-over
1. For $b \in B$ with an equation @eq:intx-integral-equation and $s \in S$, divide by $s^n$, as in the proof of @prop:intx-normal-local.
2. A nonzero ring has a maximal ideal by Zorn's lemma (A4, @prop:rquo-maximal-exists). The ring $A_{\mathfrak{p}}$ is not zero, since $0 \notin A \setminus \mathfrak{p}$. It embeds in $B_{\mathfrak{p}}$ by A6, @prop:injf-localization-exact, so $B_{\mathfrak{p}} \ne 0$.
3. The proof is the one of @thm:intx-lying-over. Modulo $x - 4$ the ring becomes $k[y]/((y - 2)(y + 2))$, with the primes $(x - 4, y - 2)$ and $(x - 4, y + 2)$. Modulo $x$ it becomes $k[y]/(y^2)$, with the one prime $(x, y)$.
:::

::: solution exr:intx-normal-local
1. Divide @eq:intx-integral-equation by $s^n$.
2. This is the second half of the proof of @prop:intx-normal-local. The coefficient of $(tb)^{n-i}$ is $\alpha_i = a_i s^i t^i / s_i$, which lies in $A$ since $s_i$ divides $t$. Let $E$ be the left side, so that $uE = 0$ in $B$. Then $u^n E = (utb)^n + \sum_i u^i \alpha_i (utb)^{n - i} = 0$, a monic equation for $utb$ over $A$. The element $u$ is needed because $E = 0$ holds only in $S^{-1}B$.
3. $A_{x^2}$ contains $x = x^3/x^2$ and $1/x = x/x^2$, and every $f/x^{2j}$ lies in $k[x, 1/x]$. This ring is a localization of the integrally closed $k[x]$, so it is integrally closed by part 1 of @prop:intx-normal-local. If $\mathfrak{m}$ contains $x^2$, then $(x^3)^2 = (x^2)^3 \in \mathfrak{m}$, so $x^3 \in \mathfrak{m}$ and $\mathfrak{m} = (x^2, x^3)$. Otherwise $A_{\mathfrak{m}}$ is a localization of $A_{x^2}$, hence integrally closed.
:::

::: solution exr:intx-going-down
1. $(as)(a's') = (aa')(ss')$ with $aa' \notin \mathfrak{p}'$ and $ss' \notin \mathfrak{q}$, since both are primes, and $1 = 1 \cdot 1 \in U$. For $0$, see the answer to @chk:intx-going-down.
2. Put $h(x) = a^{-r} m_y(ax)$. It is monic, and $h(s) = a^{-r} m_y(as) = a^{-r} m_y(y) = 0$. A factorization $h = h_1 h_2$ over $K$ gives $m_y(x) = a^r h_1(x/a) h_2(x/a)$, a factorization of $m_y$ in the same degrees. So $h$ is irreducible, and it is the minimal polynomial of $s$.
3. Take $a = 1$ to see that the prime misses $B \setminus \mathfrak{q}$, and $s = 1$ to see that it misses $A \setminus \mathfrak{p}'$. In the example, $(2 + i)$ contains $5$, lies inside $(x, 2 + i)$, and contracts to $(5)$. If $as \in (2 + i)$ with $a \in \mathbb{Z}[x]$, then $a \in (2 + i) \cap \mathbb{Z}[x] = (5)$ or $s \in (2 + i) \subseteq \mathfrak{q}$. So it misses $U$.
:::

::: solution exr:intx-cusp-curve
1. Modulo $y^2 - x^3$, every $f$ is $f_0(x) + y f_1(x)$. Then $\varphi(f) = f_0(t^2) + t^3 f_1(t^2)$, where the first part has only even degrees and the second only odd degrees. So $\varphi(f) = 0$ forces $f_0 = f_1 = 0$.
2. $R$ is isomorphic to the image $k[t^2, t^3]$, a subring of $k[t]$. Its field of fractions contains $t = t^3/t^2$, the image of $y/x$, so it is $k(t)$.
3. This is @exr:intx-cusp with $t$ for $x$.
:::

::: solution exr:intx-going-down-fails
1. $y \in A$ and $x^2 - x \in A$, and $x$ is a root of $T^2 - T - (x^2 - x)$. So $B = A[x]$ is integral. An $f \in \mathfrak{p}'$ vanishes on the line $x + y = 1$, so $f(1, 0) = 0$. Since $f \in A$, also $f(0, 0) = f(1, 0) = 0$, so $f \in \mathfrak{p}$. The element $x^2 - x$ lies in $\mathfrak{p}$, but putting $y = 1 - x$ leaves it as $x^2 - x \neq 0$, so it is not in $(x + y - 1)B$.
2. $g = (x + y - 1)(y - x)$ has $g(0, y) = y(y - 1) = g(1, y)$, so $g \in \mathfrak{p}' \subseteq \mathfrak{q}'$. Now $x + y - 1 \notin \mathfrak{q}$, since its value at the origin is $-1$. So $x + y - 1 \notin \mathfrak{q}'$, and $y - x \in \mathfrak{q}'$.
3. $f(0, y) = 0 = f(1, y)$, so $f \in A$. It lies in $(y - x)B \subseteq \mathfrak{q}'$, so $f \in \mathfrak{q}' \cap A = \mathfrak{p}' \subseteq (x + y - 1)B$. But $f(x, 1 - x) = x(x - 1)(1 - 2x) \ne 0$. So no such $\mathfrak{q}'$ exists.
:::

::: solution exr:intx-cohen-seidenberg
1. Given $\mathfrak{q}_0$ over $\mathfrak{p}_0$, @thm:intx-going-up gives $\mathfrak{q}_1 \supseteq \mathfrak{q}_0$ over $\mathfrak{p}_1$, and induction continues. For going down, let $A \subseteq B$ be an integral extension of domains with $A$ integrally closed. Let $\mathfrak{p}_0 \subseteq \dots \subseteq \mathfrak{p}_n$ be a chain of primes of $A$, and $\mathfrak{q}_n$ a prime over $\mathfrak{p}_n$. Then there are primes $\mathfrak{q}_0 \subseteq \dots \subseteq \mathfrak{q}_n$ with $\mathfrak{q}_i$ over $\mathfrak{p}_i$. Start from $\mathfrak{q}_n$ and apply @thm:intx-going-down $n$ times.
2. $\mathfrak{p} \subseteq \mathfrak{p}B \cap A$. If $a \in \mathfrak{p}B \cap A$, @lem:intx-ideal-integral gives $a^n = -(a_1 a^{n-1} + \dots + a_n)$ with $a_i \in \mathfrak{p}$, so $a^n \in \mathfrak{p}$ and $a \in \mathfrak{p}$.
3. Put $S = A \setminus \mathfrak{p}$. By part 2, $\mathfrak{p}B$ misses $S$, and Zorn's lemma gives $\mathfrak{q}$. If $b, b' \notin \mathfrak{q}$, then $\mathfrak{q} + bB$ and $\mathfrak{q} + b'B$ meet $S$, in $s$ and $s'$. Then $ss' \in \mathfrak{q} + bb'B$, so $bb' \notin \mathfrak{q}$. So $\mathfrak{q}$ is prime. It contains $\mathfrak{p}$ and misses $S$, so $\mathfrak{q} \cap A = \mathfrak{p}$.
:::

::: solution exr:intx-compute
The prime $2$ is ramified, with the root $1$. The split primes are $5$, $13$, $17$ and $29$, with the roots $2, 3$, then $5, 8$, then $4, 13$, then $12, 17$. These are the primes below $30$ that are $\equiv 1 \pmod 4$. The inert primes are $3$, $7$, $11$, $19$ and $23$. For the smaller roots, $(5, i - 2) = (2 - i)$, $(13, i - 5) = (3 + 2i)$, $(17, i - 4) = (4 - i)$ and $(29, i - 12) = (5 + 2i)$. In each case $a + br \equiv 0 \pmod p$ and $a^2 + b^2 = p$.
:::

::: solution exr:intx-lean
The library proves the statement as the instance `UniqueFactorizationMonoid.instIsIntegrallyClosed`.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsDomain R] [UniqueFactorizationMonoid R] :
    IsIntegrallyClosed R := by
  exact UniqueFactorizationMonoid.instIsIntegrallyClosed
```
:::
