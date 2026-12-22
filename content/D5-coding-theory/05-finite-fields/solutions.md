---
title: Solutions
---

## Check yourself

::: answer chk:ffc-opening
1. Over $\mathbb{F}_2$ these are the two elements of $\mathbb{F}_4$ outside $\mathbb{F}_2$, which are $\alpha^5$ and $\alpha^{10}$. Over $\mathbb{F}_4$ they are the 12 elements outside $\mathbb{F}_4$.
2. In a field every nonzero element has an inverse. Modulo 256 the number 2 has none, since 2 divides 256.
3. $\varphi(255) = 128$.
:::

::: answer chk:ffc-primitive
1. There are $\varphi(15)/4 = 2$, namely $x^4 + x + 1$ and $x^4 + x^3 + 1$. The polynomial $x^4 + x^3 + x^2 + x + 1$ is irreducible and not primitive, since it divides $x^5 - 1$.
2. For $i = 4$, since $g^4 = -1$.
3. The states $1$ and $x$ have period 2, because $x^2 = 1$. The state $1 + x$ has period 1, because $x(1 + x) = x + 1$.
:::

::: answer chk:ffc-cyclotomic
1. Over $\mathbb{F}_2$ the degrees are 1 and 4. Over $\mathbb{F}_4$ they are 1, 2 and 2, since 4 has order 2 modulo 5. Over $\mathbb{F}_{11}$ all five are 1, since $11 \equiv 1 \pmod 5$.
2. Exactly when $q \equiv 1 \pmod n$. The coset of 1 has size 1 only in this case, and then all cosets do.
:::

::: answer chk:ffc-trace
1. $2^7 = 128$ over $\mathbb{F}_2$, and $16$ over $\mathbb{F}_{16}$.
2. Only for $a = 0$, by the uniqueness in @thm:ffc-trace-functionals.
3. $\operatorname{Tr}(1) = 1 + 1 = 2$, and $\operatorname{Tr}(i) = i + i^3 = i - i = 0$.
:::

::: answer chk:ffc-fourier
1. Here $\alpha = 1$, and $V = v$.
2. The first is $(n, 0, \dots, 0)$, by the sum in the proof of @thm:ffc-fourier-inverse. The second is $(1, 1, \dots, 1)$.
3. The coset of 5 modulo 15 is $\{5, 10\}$. So $V_5 = V_{20} = V_{10}^2 = V_5^4$, and $V_5$ lies in $\mathbb{F}_4$. But $\alpha^4 \ne \alpha$.
:::

::: answer chk:ffc-polynomials
1. $\deg t_4 = 10 - \deg r_3 = 6$.
2. Exactly when $f$ has no root in $\mathbb{F}_q$.
:::

::: answer chk:ffc-package
1. $2 \cdot 3 + 1 = 7$.
2. `Of` chooses a primitive polynomial, and the polynomial of AES is not primitive.
:::

## Exercises

::: solution exr:ffc-log-f8
| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $g^k$ | $1$ | $g$ | $g^2$ | $g + 1$ | $g^2 + g$ | $g^2 + g + 1$ | $g^2 + 1$ |

The product is $g^{6 + 4} = g^{10} = g^3 = g + 1$. The inverse of $g + 1 = g^3$ is $g^4 = g^2 + g$.
:::

::: solution exr:ffc-cosets-nine
The cosets are $\{0\}$, $\{1, 2, 4, 8, 7, 5\}$ and $\{3, 6\}$. So the factors have degrees 1, 6 and 2. The elements $\alpha^3$ and $\alpha^6$ are the two roots of $x^2 + x + 1$ in $\mathbb{F}_4$. From $x^9 - 1 = (x^3 - 1)(x^6 + x^3 + 1)$ we get
$$ x^9 - 1 = (x + 1)(x^2 + x + 1)(x^6 + x^3 + 1) . $$
The order of 2 modulo 9 is 6, so the least field is $\mathbb{F}_{64}$.
:::

::: solution exr:ffc-trace-f4
In $\mathbb{F}_4$ we have $\operatorname{Tr}(a) = a + a^2$. It is 0 for $0$ and $1$, and 1 for the other two elements. In $\mathbb{F}_8$ we have $\operatorname{Tr}(a) = a + a^2 + a^4$. So $\operatorname{Tr}(1) = 1$ and $\operatorname{Tr}(g) = g + g^2 + (g^2 + g) = 0$. Then $\operatorname{Tr}(g^3) = \operatorname{Tr}(g) + \operatorname{Tr}(1) = 1$. Conjugates have the same trace. So the trace is 1 for $1, g^3, g^5, g^6$ and 0 for $0, g, g^2, g^4$.
:::

::: solution exr:ffc-primitive-three
Here $N = 8$, and 2 is its only prime factor. So $f$ is primitive exactly when $x^8 = 1$ and $x^4 \ne 1$ modulo $f$. There are $\varphi(8)/2 = 2$ such polynomials. Modulo $x^2 + x + 2$ we have $x^2 = 2x + 1$ and $x^4 = 4x^2 + 4x + 1 = x^2 + x + 1 = 2$. Modulo $x^2 + 2x + 2$ we have $x^2 = x + 1$ and $x^4 = x^2 + 2x + 1 = 2$. In both cases $x^8 = 4 = 1$. So these are the two. The third irreducible polynomial, $x^2 + 1$, gives $x^4 = 1$.
:::

::: solution exr:ffc-primitive-mersenne
Since $2^1 - 1$ is not prime, $m \ge 2$. Let $f$ be irreducible of degree $m$. Its roots in $\mathbb{F}_{2^m}$ are not 0 or 1, so their order divides the prime $2^m - 1$ and is not 1. So each root is a generator. For $m = 11$ there are $(2^{11} - 2)/11 = 186$ irreducible polynomials and $\varphi(23 \cdot 89)/11 = 22 \cdot 88/11 = 176$ primitive ones.
:::

::: solution exr:ffc-coset-count
Sort the residues $s$ by $d = n/\gcd(n, s)$. There are $\varphi(d)$ residues for each divisor $d$ of $n$, and they are the $s = (n/d)t$ with $t$ prime to $d$. Multiplication by $q$ keeps $d$. By @prop:ffc-coset-degree each of these residues lies in a coset of size $e_d$. So they form $\varphi(d)/e_d$ cosets.

For $n = 63$ the divisors $1, 3, 7, 9, 21, 63$ give $1/1 + 2/2 + 6/3 + 6/6 + 12/6 + 36/6 = 13$ factors.
:::

::: solution exr:ffc-trace-kernel
Let $\lambda(b) = b^q - b$. This map is $\mathbb{F}_q$-linear with kernel $\mathbb{F}_q$, so its image has dimension $m - 1$. Since $\operatorname{Tr}(b^q) = \operatorname{Tr}(b)$, the image lies in the kernel of the trace. This kernel has dimension $m - 1$ too, so the two are equal. For $q = 2$, $x^2 + x + c$ has the root $b$ exactly when $c = b^2 - b$.
:::

::: solution exr:ffc-reciprocal
The class of $x$ has the order of the polynomial, so we use roots. If $f$ is the minimal polynomial of a generator $g$, then $f^{*}$ is monic of degree $m$ with the root $g^{-1}$, which is a generator. By @eq:ffc-minpoly its minimal polynomial has degree $m$, so it is $f^{*}$. Since $(f^{*})^{*} = f$, the converse follows.

Solve @eq:ffc-recurrence for $u_t$. It becomes $f_0 u_t = -f_1 u_{t+1} - \dots - f_{m-1} u_{t+m-1} - u_{t+m}$. So the sequence read backward satisfies the recurrence of $f^{*}$.

If $f = f^{*}$, then $g^{-1} = g^{2^i}$ for some $0 \le i < m$. So $2^m - 1$ divides $2^i + 1 \le 2^{m-1} + 1$. For $m \ge 3$ this is impossible, since $2^{m-1} + 1 < 2^m - 1$. So the primitive polynomials form pairs $\{f, f^{*}\}$.
:::

::: solution exr:ffc-fourier-product
By @thm:ffc-fourier-inverse, $u_i = \frac{1}{n} \sum_k U_k \alpha^{-ik}$. So the transform of the word $(u_i v_i)$ has the entry
$$ \sum_i u_i v_i \alpha^{ij} = \frac{1}{n} \sum_k U_k \sum_i v_i \alpha^{i(j-k)} = \frac{1}{n} \sum_k U_k V_{j-k} . $$
The transform of $V$ has the entry $\sum_j V_j \alpha^{ij} = n v_{-i}$ at $i$, with indices modulo $n$.
:::

::: solution exr:ffc-m-sequence
Let $R = \mathbb{F}_2[x]/(f)$ and let $\lambda \colon R \to \mathbb{F}_2$ be the linear map with $\lambda(x^t) = u_t$ for $0 \le t < m$. The sequence $\lambda(x^t)$ satisfies @eq:ffc-recurrence too, so $\lambda(x^t) = u_t$ for all $t$. Since $u$ is not 0, $\lambda \ne 0$. In one period $x^t$ runs through all nonzero elements of $R$. The kernel of $\lambda$ has $2^{m-1}$ elements, so $\lambda$ is 1 on the other $2^{m-1}$ elements.
:::

::: solution exr:ffc-repeated-roots
In characteristic $p$ we have $x^n - 1 = (x^{n'} - 1)^{p^a}$. Let $s$ be the number of cyclotomic cosets of $q$ modulo $n'$. By @thm:ffc-xn-factor, $x^{n'} - 1$ is a product of $s$ distinct irreducible polynomials, so each occurs in $x^n - 1$ exactly $p^a$ times. By unique factorization a monic divisor has an exponent from $0$ to $p^a$ for each of them. So there are $(p^a + 1)^s$ divisors. For $n = 14 = 2 \cdot 7$ and $q = 2$ we have $s = 3$. So $x^{14} - 1 = (x + 1)^2 (x^3 + x + 1)^2 (x^3 + x^2 + 1)^2$, with $3^3 = 27$ divisors.
:::

::: solution exr:ffc-dual-power-basis
Let $\alpha_j = \alpha^{q^j}$ for $0 \le j < m$ be the roots of $f$. They are distinct, so $f'(\alpha_j) = \prod_{l \ne j} (\alpha_j - \alpha_l) \ne 0$. For $0 \le k < m$ consider
$$ P(x) = \sum_{j=0}^{m-1} \frac{\alpha_j^k}{f'(\alpha_j)} \cdot \frac{f(x)}{x - \alpha_j} . $$
Its degree is less than $m$, and at $\alpha_j$ it has the value $\alpha_j^k$. By @prop:dual-lagrange, $P = x^k$.

The map $a \mapsto a^{q^j}$ fixes the coefficients of $f$. So it sends $b_i$ to the coefficient of $x^i$ in $f(x)/(x - \alpha_j)$, and it sends $\alpha^k b_i/f'(\alpha)$ to the coefficient of $x^i$ in the summand $j$. Hence $\operatorname{Tr}(\alpha^k b_i/f'(\alpha))$ is the coefficient of $x^i$ in $x^k$. It is 1 for $i = k$ and else 0.

For $\mathbb{F}_4$ we have $f = x^2 + x + 1$, $f' = 1$ and $f(x)/(x - \alpha) = x + \alpha + 1$. The dual basis is $\alpha + 1, 1$, as in @ex:ffc-dual-f4.
:::

::: solution exr:ffc-idempotents
Let $V$ be the transform of $v$ in the field $\mathbb{F}_{2^m}$, with $m$ the order of 2 modulo $n$. By @prop:ffc-convolution and @thm:ffc-fourier-inverse, $v * v = v$ means $V_j^2 = V_j$ for all $j$, so all $V_j$ are 0 or 1. By @prop:ffc-conjugate-spectrum, $v$ is a word over $\mathbb{F}_2$ exactly when $V_{2j} = V_j^2$. For values 0 and 1 this says that $V$ is constant on each coset. So there are $2^s$ choices.

For the words themselves, $v(x)^2 = v(x^2)$ over $\mathbb{F}_2$. So $v * v = v$ says that $v_{2i} = v_i$ for all $i$, and $v$ is constant on the cosets too. For $n = 7$ these are the 8 sums of the words with 1s at $\{0\}$, at $\{1, 2, 4\}$ and at $\{3, 5, 6\}$.
:::

::: hint exr:ffc-zech-large
1. In characteristic 2, $1 + (1 + g^i) = g^i$ gives the first rule, and $(1 + g^i)^2 = 1 + g^{2i}$ the second. For the third, divide $1 + g^i$ by $g^i$.
2. We have $g^{10} = g^4 + 1$ and $g^8 = g^3 \cdot g^5 = g^5 + g^3 = g^3 + g^2 + 1$. So $g^{18} = (g^4 + 1)(g^3 + g^2 + 1) = g + 1$. By doubling, the 30 residues $i \ne 0$ form the six cosets of $1, 3, 5, 7, 11, 15$, and one value in each is enough. The value $Z(1) = 18$ gives $Z(18) = 1$ in the coset of 5 and $Z(30) = 17$ in that of 15. Then $Z(17) = 30$ is in the coset of 3, $Z(14) = Z(17) - 17 = 13$ in that of 7, and $Z(13) = 14$ in that of 11. Since $17 \equiv 2^4 \cdot 3$, $Z(3) = 2 Z(17) = 60 \equiv 29$.
3. The numbers of classes are 6, 8 and 31.
:::

::: solution exr:ffc-degree-eight
`TestDegreeEight` in `examples/D5/gf` goes through the 256 monic polynomials of degree 8, keeps those with `Irreducible`, and counts the values of `OrderOfX`. The orders are 255 for 16 polynomials, 85 for 8, 51 for 4 and 17 for 2. For each of these orders $d$ the count is $\varphi(d)/8$, since 2 has order 8 modulo $d$.
:::

::: solution exr:ffc-lean-pow-card
```lean
import Mathlib.FieldTheory.Finite.Basic

/-- Every element of a finite field with q elements satisfies a ^ q = a. -/
example {K : Type*} [Field K] [Fintype K] (a : K) : a ^ Fintype.card K = a :=
  FiniteField.pow_card a

/-- The same from a ^ (q - 1) = 1 for a ≠ 0. -/
example {K : Type*} [Field K] [Fintype K] (a : K) : a ^ Fintype.card K = a := by
  rcases eq_or_ne a 0 with rfl | ha
  · exact zero_pow Fintype.card_ne_zero
  · have h : Fintype.card K = Fintype.card K - 1 + 1 :=
      (Nat.sub_add_cancel Fintype.card_pos).symm
    rw [h, pow_succ, FiniteField.pow_card_sub_one_eq_one a ha, one_mul]
```
:::
