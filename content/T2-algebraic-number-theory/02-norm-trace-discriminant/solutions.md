---
title: Solutions
---

## Check yourself

::: answer chk:nrmd-opening
1. For $z = r + s\sqrt5$ the traces are $\operatorname{Tr}(z) = 2r$ and $\operatorname{Tr}(z\sqrt5) = 10s$. So $r$ is a multiple of $\tfrac12$ and $s$ of $\tfrac1{10}$, which leaves $2 \cdot 10 = 20$ numbers. The integers among them are $0$ and $\frac{1 + \sqrt5}{2}$, because $\mathcal{O}_K = \mathbb{Z}\bigl[\frac{1 + \sqrt5}{2}\bigr]$ (A7, @prop:intx-quadratic).
2. By definition $3b = 1 + \theta + \theta^2$. Subtract $b$.
3. The number $283$ is a prime, so it has no square factor larger than $1$. If the list missed an integer, a square $m^2$ with $m > 1$ would divide $283$. So the paragraph suggests that the list is a basis of $\mathcal{O}_K$. The proof is @cor:nrmd-squarefree.
:::

::: answer chk:nrmd-norm
1. In $\mathbb{Q}(\sqrt7)$ the norm is $4 - 7 = -3$ and the trace is $4$. The field $\mathbb{Q}(\sqrt7, i)$ has degree 2 over $\mathbb{Q}(\sqrt7)$, so the norm is $(-3)^2 = 9$ and the trace is $2 \cdot 4 = 8$.
2. Yes. The norm is $25 - 24 = 1$, and the inverse is $5 - 2\sqrt6$.
3. The norm is multiplicative and $\operatorname{N}(6) = 6^3$. So $\operatorname{N}(6/\alpha) = 216/6 = 36$. By @prop:nrmd-units the number $6/\alpha$ is an integer of $K$.
4. By @eq:nrmd-cubic-form, $\operatorname{N}(1 + \theta) = 1 + 2 = 3$, so $1 + \theta$ is not a unit. $\operatorname{N}(1 + \theta + \theta^2) = 1 + 2 + 4 - 6 = 1$, so this is a unit. $\operatorname{N}(1 - \theta^2) = 1 - 4 = -3$, so $1 - \theta^2$ is not a unit.
:::

::: answer chk:nrmd-basis
1. The traces are $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\sqrt{-5}) = 0$ and $\operatorname{Tr}(-5) = -10$, and the determinant is $2 \cdot (-10) - 0 = -20$. The matrix of the embeddings has the rows $(1, \sqrt{-5})$ and $(1, -\sqrt{-5})$. Its determinant is $-2\sqrt{-5}$, with the square $-20$.
2. The change of basis has determinant $1 \cdot 1 \cdot 2 = 2$. So the discriminant is $4 \cdot (-23) = -92$.
3. The area is $\sqrt{\operatorname{disc}(1, \sqrt3)} = \sqrt{12} = 2\sqrt3$.
4. No. By @eq:nrmd-change the discriminant is $5m^2$ with $m = \lvert\det P\rvert$, where $P$ is the integer matrix that expresses the basis in $1, \omega$. And $15 = 5m^2$ has no solution in $\mathbb{Z}$.
:::

::: answer chk:nrmd-polynomial
1. With $n = 3$, $a = 0$ and $b = -10$ the formula gives $(-1)^3 \cdot 27 \cdot 100 = -2700$.
2. By @eq:nrmd-norm-linear, $\operatorname{N}(2 - a) = f(2) = 5$, so $\operatorname{N}(a - 2) = (-1)^3 \cdot 5 = -5$. In the same way $\operatorname{N}(-1 - a) = f(-1) = -1$ and $\operatorname{N}(a + 1) = 1$. So $a + 1$ is a unit, by @prop:nrmd-units.
3. The powers of $a$ and the powers of $a + 5$ span the same group. Another reason is that the differences of the roots do not change.
:::

::: answer chk:nrmd-index
1. $\mathbb{Z}[2\sqrt2] = \mathbb{Z} + \mathbb{Z} \cdot 2\sqrt2$ has index $2$ in $\mathbb{Z}[\sqrt2]$, and its discriminant is $4 \cdot 8 = 32$.
2. $1125 = 3^2 \cdot 5^3$ has the square divisors $1$, $9$, $25$ and $225$. So $d_K$ is one of $1125$, $125$, $45$ and $5$.
3. With $b$ even it is the ring $\mathbb{Z}[2i]$, an order of index $2$. The set with $a$ even is not a ring with $1$, because $1$ is not in it.
4. The basis $1, 2a, 4a^2$ comes from $1, a, a^2$ by a matrix with determinant $8$. So the discriminant grows by $64$, and the index of $2a$ is $8$ times the index of $a$.
:::

::: answer chk:nrmd-finding
1. $1 + 3 + 9 + 27 = 40$.
2. $81 = 3^4$, so only $3$ can divide the index. The number $a + 1$ is a root of $(x - 1)^3 - 3(x - 1) + 1 = x^3 - 3x^2 + 3$, which is Eisenstein at $3$. By @lem:nrmd-eisenstein, $3$ does not divide the index of $\mathbb{Z}[a + 1] = \mathbb{Z}[a]$.
3. $17 \equiv -1 \pmod 9$, with $h = 17$ and $k = 1$. The basis is $1, \theta, (1 - \theta + \theta^2)/3$, and $d_K = -3 \cdot 17^2 = -867$.
4. For squarefree $m$ with $m \not\equiv \pm1 \pmod 9$. In case 1 the index of $\theta$ is $k$, and in case 2 it is $3k$.
:::

::: answer chk:nrmd-stickelberger
1. The polynomial $x^5 - 2$ has one real root, so $r_1 = 1$ and $r_2 = 2$. The sign is positive.
2. $r_2$ is odd and $2r_2 \le 4$, so $r_2 = 1$ and $r_1 = 2$. There are two real embeddings.
3. $152 = 2^3 \cdot 19$, so the index is $1$ or $2$. Since $-38 \equiv 2 \pmod 4$, the index is odd. So it is $1$.
4. With the roots $a_1, a_2, a_3$ the sum $P + N$ is $(a_1 + a_2 + a_3)(a_1a_2 + a_1a_3 + a_2a_3) - 3a_1a_2a_3$. The first factor is $0$, and the product of the roots is $-c$. So $P + N = 3c$.
:::

::: answer chk:nrmd-composite
1. The discriminants $5$ and $13$ are coprime, and the degree is $4$ because $\sqrt{13} \notin \mathbb{Q}(\sqrt5)$. With $\omega = \frac{1 + \sqrt5}{2}$ and $\omega' = \frac{1 + \sqrt{13}}{2}$ an integral basis is $1, \omega, \omega', \omega\omega'$. The discriminant is $5^2 \cdot 13^2 = 4225$.
2. The degrees $3$ and $2$ are coprime, so the degree is $6$ (A5, @prop:fext-compositum-degree). The discriminants $-108$ and $5$ are coprime. So $d = (-108)^2 \cdot 5^3 = 1458000$.
3. The discriminants $-4$ and $12$ have the common factor $4$. The field also contains $\sqrt{-3}$, and $\mathbb{Q}(\sqrt{-3})$ has the discriminant $-3$. The subfields $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{-3})$ satisfy the hypotheses, and the discriminant is $(-4)^2 \cdot (-3)^2 = 144$.
:::

## Exercises

::: solution exr:nrmd-one-plus
With $a = b = 1$ and $c = 0$ in @eq:nrmd-cubic-form, $\operatorname{N}(1 + \theta) = 1 + 2 = 3$. The trace is $\operatorname{Tr}(1) + \operatorname{Tr}(\theta) = 3 + 0 = 3$.

The number $y = 1 + \theta$ satisfies $(y - 1)^3 = 2$, that is $y^3 - 3y^2 + 3y - 3 = 0$. This is the minimal polynomial, because $y$ generates $K$ and has degree 3. The sum of the roots is $3$, and their product is $3$.
:::

::: solution exr:nrmd-not-defined
1. The field has degree 2, so a basis has two elements, and the definition is only for a basis. The three numbers are linearly dependent: $5 = 5 \cdot 1$.
2. The matrix of traces is diagonal, with the entries $\operatorname{Tr}(1) = 2$ and $\operatorname{Tr}(75) = 150$, since $\operatorname{Tr}(5\sqrt3) = 0$. So the discriminant is $300$. Here $d_K = 12$, because $3 \equiv 3 \pmod 4$. So $300 = 5^2 \cdot 12$, and the index is $5$.
:::

::: solution exr:nrmd-cubic-formula
For $n = 3$ the sign is $(-1)^3$, and $\operatorname{disc}(x^3 + ax + b) = -(27b^2 + 4a^3) = -4a^3 - 27b^2$. In the formula of A5 for $x^3 + a'x^2 + b'x + c'$ we put $a' = 0$, $b' = a$, $c' = b$. The terms with $a'$ vanish, and $-4a^3 - 27b^2$ remains.

For $x^3 - 3x + b$ the discriminant is $108 - 27b^2 = 27(4 - b^2)$. It is positive for $b = -1$, $0$ and $1$. For $b = \pm 2$ it is $0$.
:::

::: solution exr:nrmd-unit-test
The norm of $2 + \sqrt3$ is $4 - 3 = 1$. So it is a unit, with the inverse $2 - \sqrt3$. The norm of $1 + \sqrt3$ is $1 - 3 = -2$, so it is not a unit. Its inverse $\frac{\sqrt3 - 1}{2}$ has the norm $-\tfrac12$, so it is not an integer of the field.
:::

::: solution exr:nrmd-units
1. Let $\sigma_1, \dots, \sigma_n$ be the embeddings of $K$, where $\sigma_1$ is the inclusion $K \subset \mathbb{C}$. By @eq:nrmd-absolute, $\operatorname{N}(\alpha)/\alpha = \sigma_2(\alpha) \cdots \sigma_n(\alpha)$. Each $\sigma_i(\alpha)$ is a root of the monic integer polynomial of $\alpha$, so the product is an algebraic integer. For $n = 1$ the product is empty and equal to $1$. The left side is in $K$, because $\operatorname{N}(\alpha) \in \mathbb{Q}$ and $\alpha \in K$ is not $0$. So $\operatorname{N}(\alpha)/\alpha \in \mathcal{O}_K$.
2. Let $\alpha\beta = 1$ with $\alpha, \beta \in \mathcal{O}_K$. Then $\operatorname{N}(\alpha)\operatorname{N}(\beta) = \operatorname{N}(1) = 1$, and both factors are in $\mathbb{Z}$. So $\operatorname{N}(\alpha)$ is $1$ or $-1$.
3. Let $\operatorname{N}(\alpha) = e$ with $e = 1$ or $e = -1$. By part 1, $e/\alpha$ is in $\mathcal{O}_K$, and so is $1/\alpha = e \cdot (e/\alpha)$.
:::

::: solution exr:nrmd-biquadratic
1. The automorphism that fixes $\sqrt2$ and changes the sign of $\sqrt3$ also changes the sign of $\sqrt6$. So the trace of $\alpha$ to $\mathbb{Q}(\sqrt2)$ is $2a + 2b\sqrt2$. In the same way the traces to $\mathbb{Q}(\sqrt3)$ and $\mathbb{Q}(\sqrt6)$ are $2a + 2c\sqrt3$ and $2a + 2d\sqrt6$. They are integers of these fields by @prop:nrmd-embeddings, and the rings of integers are $\mathbb{Z}[\sqrt2]$, $\mathbb{Z}[\sqrt3]$ and $\mathbb{Z}[\sqrt6]$. So $2a, 2b, 2c, 2d \in \mathbb{Z}$.
2. Write $A = 2a$, $B = 2b$, $C = 2c$, $D = 2d$. The norm to $\mathbb{Q}(\sqrt2)$ is
$$ (a + b\sqrt2)^2 - 3(c + d\sqrt2)^2 = \tfrac14\bigl( A^2 + 2B^2 - 3C^2 - 6D^2 \bigr) + \tfrac12\bigl( AB - 3CD \bigr)\sqrt2 , $$
and it is in $\mathbb{Z}[\sqrt2]$. So $A^2 + 2B^2 - 3C^2 - 6D^2 \equiv 0 \pmod 4$ and $AB \equiv CD \pmod 2$. The first condition modulo $2$ gives $A \equiv C$. Suppose that both are odd. Then $B \equiv D \pmod 2$ by the second condition, so $2B^2 - 6D^2 \equiv 2(B^2 + D^2) \equiv 0 \pmod 4$. But $A^2 - 3C^2 \equiv 1 - 3 \equiv 2 \pmod 4$, a contradiction. So $A$ and $C$ are even, and $a, c \in \mathbb{Z}$. Then the first condition gives $2B^2 - 6D^2 \equiv 0 \pmod 4$, so $B \equiv D \pmod 2$.
3. Let $\beta = \frac{\sqrt2 + \sqrt6}{2}$. By part 2 we can write
$$ \alpha = a + c\sqrt3 + \frac{B\sqrt2 + D\sqrt6}{2} = a + \frac{B - D}{2}\sqrt2 + c\sqrt3 + D\beta $$
with integer coefficients. The four numbers $1, \sqrt2, \sqrt3, \beta$ are integers of the field, since $\beta$ is a root of $x^4 - 4x^2 + 1$. They are linearly independent over $\mathbb{Q}$. So they are an integral basis.
:::

::: solution exr:nrmd-minus-283
Modulo $2$ the polynomial is $x^4 + x + 1$. It has no root in $\mathbb{F}_2$. The only irreducible quadratic polynomial over $\mathbb{F}_2$ is $x^2 + x + 1$, and its square is $x^4 + x^2 + 1$. So $x^4 + x + 1$ is irreducible, and $x^4 - x - 1$ is irreducible over $\mathbb{Q}$ (A4, @thm:irrt-mod-p).

By @eq:nrmd-trinomial with $n = 4$ and $a = b = -1$ the discriminant is $(-1)^6(256 \cdot (-1) - 27) = -283$. The number $283$ is prime, since $2, 3, 5, 7, 11, 13$ do not divide it and $17^2 = 289$. So the discriminant is squarefree, and by @cor:nrmd-squarefree $\mathcal{O}_K = \mathbb{Z}[a]$ and $d_K = -283$.

The sign is negative, so $r_2$ is odd by @prop:nrmd-sign. Since $r_1 + 2r_2 = 4$, we have $r_2 = 1$ and $r_1 = 2$. The polynomial has two real roots.
:::

::: solution exr:nrmd-sign
Order the embeddings so that $\sigma_1, \dots, \sigma_{r_1}$ are real and the others form $r_2$ pairs of complex conjugate embeddings. The entries of $\overline{S}$ are $\overline{\sigma_i(w_j)}$. So $\overline{S}$ comes from $S$ when we exchange the two rows of each pair. Each exchange changes the sign of the determinant, and $\overline{\det S} = \det\overline{S} = (-1)^{r_2}\det S$.

The number $\det S$ is not $0$, since its square is the discriminant of a basis. If $r_2$ is even, then $\det S$ is real, and its square is positive. If $r_2$ is odd, then $\overline{\det S} = -\det S$, so $\det S = iy$ with a real $y \neq 0$, and its square $-y^2$ is negative. By @prop:nrmd-square this square is $\operatorname{disc}(w_1, \dots, w_n)$. An integral basis gives the statement on $d_K$.
:::

::: solution exr:nrmd-one-minus-zeta
1. The minimal polynomial of $\zeta$ is $\Phi_5(x) = x^4 + x^3 + x^2 + x + 1$. By @eq:nrmd-norm-linear, $\operatorname{N}(1 - \zeta) = \Phi_5(1) = 5$.
2. The quotient is $1 + \zeta$, an integer of $K$. By @eq:nrmd-norm-linear, $\operatorname{N}(-1 - \zeta) = \Phi_5(-1) = 1$, and the degree is even, so $\operatorname{N}(1 + \zeta) = 1$. By @prop:nrmd-units it is a unit. From $\Phi_5(\zeta) = 0$ we get
$$ (1 + \zeta)(\zeta + \zeta^3) = \zeta + \zeta^2 + \zeta^3 + \zeta^4 = -1 , $$
so the inverse is $-\zeta - \zeta^3$.
3. By part 1, $5 = (1 - \zeta)(1 - \zeta^2)(1 - \zeta^3)(1 - \zeta^4)$. Each quotient $(1 - \zeta^j)/(1 - \zeta) = 1 + \zeta + \dots + \zeta^{j-1}$ with $1 \le j \le 4$ is an integer of $K$. Its norm is $5/5 = 1$, because $1 - \zeta^j$ is a conjugate of $1 - \zeta$. So it is a unit, and $5 = (1 - \zeta)^4u$ with a unit $u$.
:::

::: solution exr:nrmd-cube-root-12
The number $\theta' = \theta^2/2$ satisfies $\theta'^3 = 144/8 = 18$, so it is an integer of $K$. Let $\Lambda = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}\theta'$. The discriminant of $1, \theta, \theta^2$ is $-27 \cdot 144$ by @eq:nrmd-trinomial, so that of $1, \theta, \theta'$ is $-27 \cdot 144/4 = -972 = -2^2 \cdot 3^5$. Only $2$ and $3$ can divide the index of $\Lambda$.

The polynomial $x^3 - 12$ is Eisenstein at $3$, so $3$ does not divide the index of $\mathbb{Z}[\theta]$. Since $\theta^2 = 2\theta'$, the ring $\mathbb{Z}[\theta]$ is in $\Lambda$, and $3$ does not divide the index of $\Lambda$. The polynomial $x^3 - 18$ is Eisenstein at $2$, so $2$ does not divide the index of $\mathbb{Z}[\theta']$. Since $\theta'^2 = \theta^4/4 = 3\theta$, the ring $\mathbb{Z}[\theta']$ is in $\Lambda$ too, and $2$ does not divide the index of $\Lambda$. So the index is $1$. An integral basis is $1, \sqrt[3]{12}, \sqrt[3]{18}$, and $d_K = -972$.
:::

::: solution exr:nrmd-trinomial
By the proof of @prop:nrmd-power-basis, $\operatorname{disc} f = (-1)^{n(n-1)/2}\prod_i f'(a_i)$. That step uses only the factorization of $f(x)$ over $\mathbb{C}$, so $f(x)$ need not be irreducible. We must show that
$$ \prod_{i=1}^n f'(a_i) = n^nb^{n-1} + (-1)^{n-1}(n - 1)^{n-1}a^n . $$

1. If $b \neq 0$, then $0$ is not a root. From $a_i^n = -a\,a_i - b$ we get
$$ a_if'(a_i) = na_i^n + a\,a_i = -na\,a_i - nb + a\,a_i = -(n - 1)a\,a_i - nb . $$
2. Let $a \neq 0$ and $b \neq 0$, and put $c = (n - 1)a$. Then
$$ \prod_i a_if'(a_i) = \prod_i c\Bigl( -\frac{nb}{c} - a_i \Bigr) = c^n f\Bigl( -\frac{nb}{c} \Bigr) = (-1)^nn^nb^n - \frac{ac^n nb}{c} + c^nb . $$
Since $a/c = 1/(n - 1)$, the last two terms are $c^nb\bigl(1 - \frac{n}{n-1}\bigr) = -\frac{c^nb}{n-1} = -(n - 1)^{n-1}a^nb$. The product of the roots is $(-1)^nb$. We divide by it and get $n^nb^{n-1} - (-1)^n(n - 1)^{n-1}a^n$, as we want. For $a = 0$ the product of the numbers $-nb$ is $(-1)^nn^nb^n$, and the division gives $n^nb^{n-1}$.
3. Let $b = 0$, so $f(x) = x(x^{n-1} + a)$. One root is $0$, with $f'(0) = a$. This holds for $n = 2$ too. The other $n - 1$ roots satisfy $a_i^{n-1} = -a$, so $f'(a_i) = na_i^{n-1} + a = -(n - 1)a$. The product is $a \cdot (-1)^{n-1}(n - 1)^{n-1}a^{n-1}$, which is the formula with $b = 0$.
:::

::: solution exr:nrmd-pure-cubic
We have $\theta'^2 = \theta^4/k^2 = m\theta/k^2 = h\theta$ and $\theta\theta' = m/k = hk$ and $\theta^2 = k\theta'$. All three numbers $1, \theta, \theta'$ are integers of $K$, since $\theta'^3 = h\theta\theta' = h^2k$. They are linearly independent.

1. The traces of $\theta$ and $\theta'$ are $0$. So the matrix of the traces of products is
$$ \begin{pmatrix} 3 & 0 & 0 \\ 0 & 0 & 3hk \\ 0 & 3hk & 0 \end{pmatrix} , \qquad \text{with determinant } -27h^2k^2 . $$
2. The formulas above show that $\Lambda$ is a ring, so it contains $\mathbb{Z}[\theta]$ and $\mathbb{Z}[\theta']$. Let $p \mid h$. Then $p \nmid k$, and $p$ divides $hk^2$ exactly once. So $x^3 - hk^2$ is Eisenstein at $p$, and $p$ does not divide $[\mathcal{O}_K : \mathbb{Z}[\theta]]$ by @lem:nrmd-eisenstein. The index of $\Lambda$ is a divisor of this one. If $p \mid k$, the same argument holds for $\theta'$ and $x^3 - h^2k$.
3. We have $(x + m)^3 - m = x^3 + 3mx^2 + 3m^2x + (m^3 - m)$. The prime $3$ divides the three lower coefficients, since $m^3 \equiv m \pmod 3$. If $3 \nmid m$, then $m^3 \equiv 1$ or $-1 \pmod 9$, according to $m \equiv 1$ or $-1 \pmod 3$. So $9 \mid m^3 - m$ exactly when $m \equiv \pm1 \pmod 9$. In all other cases the polynomial is Eisenstein at $3$.

   *Case 1.* Let $m \not\equiv \pm1 \pmod 9$. The primes that can divide the index of $\Lambda$ are $3$ and those of $hk$. If $3 \mid m$, then part 2 excludes all of them. If $3 \nmid m$, then the polynomial of $\theta - m$ is Eisenstein at $3$, so $3$ does not divide the index of $\mathbb{Z}[\theta - m] = \mathbb{Z}[\theta]$. So the index is $1$, and $d_K = -27h^2k^2$.
4. *Case 2.* Let $m \equiv \varepsilon \pmod 9$. Then $\eta^3 = \varepsilon m \equiv 1 \pmod 9$, and $t$ is an integer. Put $u = \eta - 1$, so that $(1 + u)^3 = 1 + 9t$, that is $u^3 + 3u^2 + 3u = 9t$. With $u^2 = 3\nu$ this becomes $3\nu u + 9\nu + 3u = 9t$, or $u(\nu + 1) = 3(t - \nu)$. The square of this equation is $3\nu(\nu + 1)^2 = 9(t - \nu)^2$. We divide by $3$ and collect:
$$ \nu^3 + 2\nu^2 + \nu = 3t^2 - 6t\nu + 3\nu^2 , \qquad \nu^3 - \nu^2 + (1 + 6t)\nu - 3t^2 = 0 . $$
So $\nu$ is an integer of $K$, and so is
$$ k(\nu + \eta) = \frac{k(1 + \eta + \eta^2)}{3} = \frac{k + \varepsilon k\theta + k^2\theta'}{3} , $$
since $\eta^2 = \theta^2 = k\theta'$. Now $3 \nmid k$, so $k^2 - 1$ is divisible by $3$. We subtract $\frac{k^2 - 1}{3}\theta'$ and find the integer
$$ \beta = \frac{k + \varepsilon k\theta + \theta'}{3} . $$
The lattice $\Lambda'$ with the basis $1, \theta, \beta$ contains $\theta' = 3\beta - k - \varepsilon k\theta$, so it contains $\Lambda$. The change from $1, \theta, \theta'$ to $1, \theta, \beta$ has determinant $\tfrac13$, so $\operatorname{disc}(1, \theta, \beta) = -27h^2k^2/9 = -3h^2k^2$. The primes of $hk$ do not divide the index of $\Lambda'$, because it divides the index of $\Lambda$. The prime $3$ does not divide it, because $3 \nmid hk$ and so $9 \nmid 3h^2k^2$. So the index is $1$. This is part 2 of the proposition, since $\theta' = \theta^2/k$.
:::

::: solution exr:nrmd-no-sum
1. Write $a = p + yi$ and $b = q + z\omega$ with rational $p, y, q, z$. Then $\alpha = (p + q) + yi + z\omega$. Its coordinates in the integral basis $1, i, \omega, i\omega$ are $p + q$, $y$, $z$ and $0$. So they are integers.
2. The conjugates of $\alpha$ come from the signs of $i$ and $\sqrt5$. Their six differences are, up to sign, $2yi$ twice, $z\sqrt5$ twice, and $z\sqrt5 + 2yi$ and $z\sqrt5 - 2yi$ once each. The product of the last two is $5z^2 + 4y^2$. So the discriminant is
$$ (2yi)^4 (z\sqrt5)^4 (4y^2 + 5z^2)^2 = 16y^4 \cdot 25z^4 \cdot (4y^2 + 5z^2)^2 = 400\,\bigl(y^2z^2(4y^2 + 5z^2)\bigr)^2 . $$
If $y = 0$ or $z = 0$, then it is $0$ and $\alpha$ does not generate $M$. Otherwise $y^2 \ge 1$ and $z^2 \ge 1$, and by @thm:nrmd-index the index of $\alpha$ is $y^2z^2(4y^2 + 5z^2) \ge 9$. In both cases $\mathcal{O}_M \neq \mathbb{Z}[\alpha]$.
3. For $\gamma = i\omega$ we have $\gamma^2 = -\omega^2 = -\omega - 1$. The number $\omega + 1$ is a root of $x^2 - 3x + 1$, so $\gamma$ is a root of $x^4 + 3x^2 + 1$. The powers are $1$, $\gamma = i\omega$, $\gamma^2 = -1 - \omega$ and $\gamma^3 = -i\omega^3 = -i(2\omega + 1) = -i - 2i\omega$. They give $\omega = -1 - \gamma^2$ and $i = -\gamma^3 - 2\gamma$. So the integral basis $1, i, \omega, i\omega$ is in $\mathbb{Z}[\gamma]$, and $\mathcal{O}_M = \mathbb{Z}[\gamma]$.
:::

::: solution exr:nrmd-81
1. The numbers $1$ and $-1$ are not roots, so $f(x)$ is irreducible. By @eq:nrmd-trinomial its discriminant is $-(27 - 108) = 81 = 3^4$. The number $a + 1$ is a root of $f(x - 1) = x^3 - 3x^2 + 3$, which is Eisenstein at $3$. By @lem:nrmd-eisenstein the prime $3$ does not divide the index of $\mathbb{Z}[a + 1] = \mathbb{Z}[a]$, and no other prime can divide it. So $\mathcal{O}_K = \mathbb{Z}[a]$ and $d_K = 81$.
2. Let $c = a^2 - 2$. From $a^3 = 3a - 1$ we get $a^4 = 3a^2 - a$. So
$$ c^2 = a^4 - 4a^2 + 4 = -a^2 - a + 4 , \qquad c^3 = c \cdot c^2 = -a^4 - a^3 + 6a^2 + 2a - 8 = 3a^2 - 7 . $$
Hence $c^3 - 3c + 1 = 3a^2 - 7 - 3a^2 + 6 + 1 = 0$. The numbers $a$ and $c$ are different, since $1, a, a^2$ are linearly independent. The sum of the roots is $0$, so the third root is $-a - c = 2 - a - a^2$. All three roots are in $K$. So $K$ is the splitting field of $f(x)$, and it is a Galois extension of $\mathbb{Q}$ (A5, @thm:ftgt-galois-equiv).
3. If $K$ is Galois of degree $3$, then the group is cyclic of order $3$. Let $w_1, w_2, w_3$ be an integral basis and $D = \det(\sigma_i(w_j))$, where the $\sigma_i$ are the elements of the group. Each $\tau$ in the group permutes the $\sigma_i$ by a permutation of order $1$ or $3$, which is even. So $\tau(D) = D$ for all $\tau$, and $D \in \mathbb{Q}$. It is also an algebraic integer, so $D \in \mathbb{Z}$, and $d_K = D^2$.
:::

::: solution exr:nrmd-zeta-9
The degree is $6$, and we differentiate $(x^3 - 1)\Phi_9(x) = x^9 - 1$ and put $x = \zeta$. This gives $(\zeta^3 - 1)\Phi_9'(\zeta) = 9\zeta^8$. Now we take norms. $\operatorname{N}(9) = 9^6 = 3^{12}$. $\operatorname{N}(\zeta) = \Phi_9(0) = 1$, because the degree is even. The number $\zeta^3$ is a primitive cube root of unity. Its field $\mathbb{Q}(\zeta^3)$ has degree $2$, and there $\zeta^3 - 1$ has the norm $\Phi_3(1) = 3$. So by the tower formula of @prop:nrmd-embeddings its norm from $\mathbb{Q}(\zeta)$ is $3^3$. Hence
$$ \operatorname{N}\bigl(\Phi_9'(\zeta)\bigr) = \frac{3^{12}}{3^3} = 3^9 = 19683 . $$
The sign in @eq:nrmd-power-basis is $(-1)^{6 \cdot 5/2} = -1$. So the discriminant is $-19683$.

Only $3$ can divide the index. The polynomial
$$ \Phi_9(x + 1) = (x + 1)^6 + (x + 1)^3 + 1 = x^6 + 6x^5 + 15x^4 + 21x^3 + 18x^2 + 9x + 3 $$
is Eisenstein at $3$, and $\zeta - 1$ is a root. By @lem:nrmd-eisenstein the index is $1$.
:::

::: solution exr:nrmd-many-monogenic
1. Let $q_1, \dots, q_s$ be the primes that divide $n$, and $Q = q_1^2 \cdots q_s^2$. By the Chinese remainder theorem the conditions $m \equiv 1 + q_i \pmod{q_i^2}$ are one condition $m \equiv c \pmod Q$. Take the numbers $c + jQ$ with $1 \le j \le T$. They are not divisible by any $q_i$. If one of them is not squarefree, it is divisible by $p^2$ for a prime $p \nmid Q$ with $p^2 \le c + TQ$. For one $p$ there are at most $T/p^2 + 1$ such $j$. So the number of values $j$ with $c + jQ$ not squarefree is at most
$$ T\sum_p \frac{1}{p^2} + \sqrt{c + TQ} . $$
For odd $p = 2i + 1$ we have $\frac{1}{p^2} < \frac{1}{4i(i + 1)}$, and $\sum_{i \ge 1}\frac{1}{i(i + 1)} = 1$. So the sum over all primes is less than $\tfrac14 + \tfrac14 = \tfrac12$. At least $\tfrac12T - \sqrt{c + TQ}$ of the numbers are squarefree, and this grows without bound with $T$.
2. Let $\theta = \sqrt[n]{m}$ and $L = \mathbb{Q}(\theta)$. For a prime $p \mid m$ the polynomial $x^n - m$ is Eisenstein at $p$, since $m$ is squarefree. So it is irreducible, $[L : \mathbb{Q}] = n$, and $p$ does not divide the index of $\theta$. By @eq:nrmd-trinomial with $a = 0$ and $b = -m$ the discriminant of $\mathbb{Z}[\theta]$ is $\pm n^nm^{n-1}$. So only the primes $q \mid n$ remain.
3. Let $n = q^el$ with $e \ge 1$ and $q \nmid l$. Put $y = \theta^l$ and $E = \mathbb{Q}(y)$. Then $y$ is a root of $x^{q^e} - m$, which is irreducible by part 2 with $q^e$ in place of $n$. So $[E : \mathbb{Q}] = q^e$ and $[L : E] = l$.

   *The prime $q$ and $\mathbb{Z}[y]$.* The number $y - m$ is a root of $(x + m)^{q^e} - m$. The coefficients of $x^j$ with $0 < j < q^e$ are divisible by $q$. The last coefficient is $m^{q^e} - m$. From $m \equiv 1 \pmod q$ we get $m^q \equiv 1 \pmod{q^2}$, so $m^{q^e} \equiv 1$ and $m^{q^e} - m \equiv -q \pmod{q^2}$. So the polynomial is Eisenstein at $q$, and $q$ does not divide $[\mathcal{O}_E : \mathbb{Z}[y]]$.

   *The step to $L$.* Suppose that $q$ divides the index of $\theta$. By @prop:nrmd-test there is an integer $z = \frac1q\sum_{i=0}^{n-1} c_i\theta^i$ of $L$ with $0 \le c_i < q$, not all $0$. We collect the powers of $y = \theta^l$ and write
$$ z = \sum_{j=0}^{l-1} e_j\theta^j , \qquad e_j \in E , \quad qe_j \in \mathbb{Z}[y] . $$
The minimal polynomial of $\theta$ over $E$ is $x^l - y$. The embeddings of $L$ that fix $E$ multiply $\theta$ by the $l$-th roots of unity. So $\operatorname{Tr}_{L/E}(\theta^i) = 0$ when $l \nmid i$. This gives $\operatorname{Tr}_{L/E}(z) = le_0$, and $\operatorname{Tr}_{L/E}(z\theta^{l-j}) = lye_j$ for $1 \le j < l$. These traces are in $\mathcal{O}_E$ by @prop:nrmd-embeddings. We multiply by $y$ or by $y^{q^e - 1}$ as needed, and use $y^{q^e} = m$. So $lme_j \in \mathcal{O}_E$ for all $j$. Since $q \nmid lm$, there are integers $u, v$ with $ulm + vq = 1$, and $e_j = u(lme_j) + v(qe_j)$ is in $\mathcal{O}_E$. But $e_j$ is $\frac1q$ times a sum of powers of $y$ with coefficients from the list $c_0, \dots, c_{n-1}$. By @prop:nrmd-test and the first step these coefficients are all $0$. This holds for all $j$, a contradiction.

So $\mathcal{O}_L = \mathbb{Z}[\theta]$ and $\lvert d_L\rvert = n^nm^{n-1}$. Different values of $m$ give different discriminants, because $n \ge 2$. So the fields are different, and there are infinitely many.
:::

::: solution exr:nrmd-all-cubics
There are $121$ polynomials, and $33$ of them have a root in $\mathbb{Z}$. For the other $88$ the program finds the index $1$ in $74$ cases, the index $2$ in $12$ cases and the index $3$ in $2$ cases. The change from $x$ to $-x$ replaces $b$ by $-b$ and does not change the field. The cases with $b > 0$ and index larger than $1$ are in the table. An integral basis is $1, a, z$ in each row, where $a$ is a root.

| polynomial | $\operatorname{disc}\mathbb{Z}[a]$ | index | $z$ | $d_K$ |
| --- | --- | --- | --- | --- |
| $x^3 - 4x + 4$ | $-176$ | $2$ | $a^2/2$ | $-44$ |
| $x^3 - x + 4$ | $-428$ | $2$ | $(a + a^2)/2$ | $-107$ |
| $x^3 + 4$ | $-432$ | $2$ | $a^2/2$ | $-108$ |
| $x^3 + 2x + 4$ | $-464$ | $2$ | $a^2/2$ | $-116$ |
| $x^3 + 3x + 5$ | $-783$ | $3$ | $(1 + a + a^2)/3$ | $-87$ |
| $x^3 + 4x + 4$ | $-688$ | $2$ | $a^2/2$ | $-172$ |
| $x^3 + 5x + 2$ | $-608$ | $2$ | $(a + a^2)/2$ | $-152$ |

There are $42$ different discriminants, from $-1175$ to $473$. The positive ones are $81$, $148$, $229$, $257$ and $473$, and these fields have three real embeddings. All $42$ numbers are $0$ or $1$ modulo $4$. They are the points of @fig:nrmd-stickelberger. The test `TestCubics` of the example program makes the same count.
:::

::: solution exr:nrmd-lean
The matrix has entries in a type with a decision procedure for equality, and the statement has no variables. So the kernel can compute both sides.

```lean
import Mathlib

example :
    (Matrix.of fun i j : Fin 3 =>
      Matrix.trace ((!![0, 0, 2; 1, 0, 0; 0, 1, 0] :
        Matrix (Fin 3) (Fin 3) ℤ) ^ (i.val + j.val))).det = -108 := by
  decide
```

The traces are $3$, $0$, $0$, $6$ and $0$ for the exponents $0$ to $4$. So the matrix has the entry $3$ in the first corner, and the entries $6$ in the places $(1, 2)$ and $(2, 1)$ when the counting starts with $0$.
:::
