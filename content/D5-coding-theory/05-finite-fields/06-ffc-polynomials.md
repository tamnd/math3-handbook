---
title: Polynomials in practice
---

The decoders of Chapters 7 and 8 need Euclid's algorithm, interpolation and roots over $\mathbb{F}_q$.

## Euclid's algorithm with degrees

Let $a, b \in \mathbb{F}_q[x]$ with $b \ne 0$. Start with $r_0 = a$, $s_0 = 1$, $t_0 = 0$ and $r_1 = b$, $s_1 = 0$, $t_1 = 1$. While $r_i \ne 0$, divide with remainder (@thm:pring-division) and use the same quotient in all three columns:
$$ r_{i-1} = Q_i r_i + r_{i+1} , \qquad s_{i+1} = s_{i-1} - Q_i s_i , \qquad t_{i+1} = t_{i-1} - Q_i t_i . $$ {#eq:ffc-euclid}
Here $r_{i+1} = 0$ or $\deg r_{i+1} < \deg r_i$. The algorithm ends with $r_{h+1} = 0$ for some $h \ge 1$, and $r_h$ is a greatest common divisor (@prop:ufd-euclid-gcd).

::: algorithm alg:ffc-poly (Division and Euclid's algorithm)
1. division of $a$ by $b \ne 0$: $r \leftarrow a$, $Q \leftarrow 0$
2. | while $r \ne 0$ and $\deg r \ge \deg b$: subtract the multiple $c x^e b$ that removes the leading term of $r$, and add $c x^e$ to $Q$
3. | return $Q$ and $r$
4. Euclid: write the rows $(a, 1, 0)$ and $(b, 0, 1)$
5. | while the last row $(r, s, t)$ has $r \ne 0$: divide the $r$ before it by $r$, and append the row before it minus $Q$ times the last row
6. | return the rows
:::

::: proposition prop:ffc-euclid-degrees (Degrees in Euclid's algorithm)
Let $b \ne 0$. Then $r_i = s_i a + t_i b$ for $0 \le i \le h + 1$. If also $a \ne 0$ and $\deg a \ge \deg b$, then
$$ \deg t_i + \deg r_{i-1} = \deg a \qquad \text{for } 1 \le i \le h + 1 . $$
:::

::: proof
The first claim holds for $i = 0, 1$, and @eq:ffc-euclid carries it from $i - 1$ and $i$ to $i + 1$.

For the second, $i = 1$ is clear, since $t_1 = 1$ and $r_0 = a$. Comparing leading terms in the division gives $\deg Q_i = \deg r_{i-1} - \deg r_i$. We claim that $\deg t_{i+1} = \deg t_i + \deg Q_i$ for $1 \le i \le h$. For $i = 1$ this holds, since $t_2 = -Q_1$. Let $i \ge 2$. Then $\deg Q_i \ge 1$, and by induction $\deg t_{i-1} \le \deg t_i$. So $Q_i t_i$ has a larger degree than $t_{i-1}$, and it gives the degree of $t_{i+1}$. Hence $\deg t_{i+1} + \deg r_i = \deg t_i + \deg r_{i-1}$, and all these sums are $\deg a$.
:::

If $b$ divides $a$, then $h = 1$ and the claim covers $i = 1, 2$. If $\deg b > \deg a$ with $a \ne 0$, the first step only exchanges $a$ and $b$. Then $t_2 = 0$, and the equality fails for $i = 2$. For $b = 0$ there is nothing to divide.

Stopped in the middle, the algorithm gives $r_i \equiv t_i b \pmod a$ with $r_i$ and $t_i$ of small degree. Chapter 8 decodes in this way.

::: example ex:ffc-euclid (The inverse of a byte)
Let $a = x^8 + x^4 + x^3 + x + 1$ and $b = x^6 + x^4 + x + 1$ over $\mathbb{F}_2$, the byte $\texttt{53}$. The rows are

| $i$ | $r_i$ | $t_i$ |
| --- | --- | --- |
| 0 | $x^8 + x^4 + x^3 + x + 1$ | $0$ |
| 1 | $x^6 + x^4 + x + 1$ | $1$ |
| 2 | $x^2$ | $x^2 + 1$ |
| 3 | $x + 1$ | $x^6 + x^2 + 1$ |
| 4 | $1$ | $x^7 + x^6 + x^3 + x$ |
| 5 | $0$ | $x^8 + x^4 + x^3 + x + 1$ |

Row 4 says that $t_4 b \equiv 1 \pmod a$. So the inverse of $\texttt{53}$ in the field of AES is $\texttt{CA}$. @fig:ffc-euclid shows the degrees.
:::

::: figure fig:ffc-euclid {fig=d5-ffc-euclid width=0.9}
The degrees in the run of @ex:ffc-euclid. In row $i$ the bar of $t_i$ and the bar of $r_{i-1}$ together have length 8, the degree of $a$.
:::

## Interpolation

Let $x_1, \dots, x_n$ be distinct elements of $\mathbb{F}_q$, and let $y_1, \dots, y_n \in \mathbb{F}_q$. By @prop:dual-lagrange there is one polynomial of degree less than $n$ with the values $y_i$ at the $x_i$. In the [[lagrange-basis|Lagrange basis]] it is
$$ \sum_{i=1}^{n} \frac{y_i}{P_i(x_i)}\, P_i , \qquad P_i = \prod_{j \ne i} (x - x_j) . $$ {#eq:ffc-interpolation}

The function `Interpolate` first computes $P = \prod_j (x - x_j)$ with about $n^2/2$ products. Then $P_i = P/(x - x_i)$ takes one division by a linear polynomial, with at most $n$ products. The value $P_i(x_i)$ takes $n$ more, and so does the sum. The total is $O(n^2)$ operations.

## Roots

A decoder finds a polynomial whose roots name the wrong positions. In a small field it tries all elements.

::: algorithm alg:ffc-roots (Chien search)
1. input: $f = f_0 + f_1 x + \dots + f_d x^d \ne 0$ over $\mathbb{F}_q$, and a generator $g$ of $\mathbb{F}_q^\times$
2. $w_i \leftarrow f_i$ for $i = 0, \dots, d$
3. for $k = 0, \dots, q - 2$:
4. | if $w_0 + w_1 + \dots + w_d = 0$: output the root $g^k$
5. | $w_i \leftarrow w_i g^i$ for $i = 1, \dots, d$
:::

This is the **Chien search**. At step $k$ the memory holds $w_i = f_i g^{ik}$, so the sum is $f(g^k)$. Each element costs $d$ products and $d$ sums, as with Horner's rule. The gain is in hardware, because cell $i$ always multiplies by the same constant $g^i$.

The search looks only at nonzero elements. The element 0 is a root exactly when $f_0 = 0$, and `Roots` adds this test.

::: example ex:ffc-chien (Three roots in the field with sixteen elements)
Let $f = x^3 + x^2 + \alpha^{12} x + \alpha^5$ over $\mathbb{F}_{16}$. The search finds the roots $\alpha^2$, $\alpha^7$ and $\alpha^{11}$ (@fig:ffc-chien).
:::

::: figure fig:ffc-chien {fig=d5-ffc-chien width=1}
The values $f(\alpha^k)$ of the polynomial of @ex:ffc-chien for $k = 0, \dots, 14$. The height is the logarithm of the value, and the values 0 lie on the lowest line. The three roots are marked.
:::

For a large field there is a second method. By @prop:ffld-roots-xq, $x^q - x$ is the product of $x - a$ over all $a \in \mathbb{F}_q$. So $\gcd(f, x^q - x)$ is the product of $x - a$ over the distinct roots of $f$ in $\mathbb{F}_q$. Repeated squaring finds $x^q \bmod f$ with at most $2 \log_2 q$ products modulo $f$, as in @prop:ffld-rabin. The degree of the gcd is the number of roots, although no root is known yet. Berlekamp [@berlekamp1967] factors $f$ completely.

## Faster products {#sec:ffc-link-d12 link=D12}

Term by term, the product of two polynomials of degree less than $n$ takes up to $n^2$ products in the field. Fast Fourier transforms over a finite field need far fewer. D12 uses them for the polynomials of lattice cryptography.

::: check chk:ffc-polynomials
1. Euclid's algorithm runs on $a$ of degree 10, and $r_3$ has degree 4. What is the degree of $t_4$?
2. For $f \ne 0$, when is $\gcd(f, x^q - x) = 1$?
:::
