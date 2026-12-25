---
title: The Fourier transform over a finite field
---

In this section $F = \mathbb{F}_{q^m}$, the length $n$ divides $q^m - 1$, and $\alpha \in F$ has order $n$. The characteristic does not divide $q^m - 1$, so $n$ is invertible in $F$.

## The transform and its inverse

::: definition def:ffc-fourier (Fourier transform over a finite field)
Let $v = (v_0, \dots, v_{n-1}) \in F^n$. Its **Fourier transform over a finite field** is the word $V = (V_0, \dots, V_{n-1})$ with
$$ V_j = \sum_{i=0}^{n-1} v_i \alpha^{ij} . $$
:::

::: lean def:ffc-fourier
:::

With $v(x) = v_0 + v_1 x + \dots + v_{n-1} x^{n-1}$ this says that $V_j = v(\alpha^j)$. Since $\alpha^n = 1$, we may read the index $j$ modulo $n$.

::: theorem thm:ffc-fourier-inverse (The inverse transform)
For $i = 0, \dots, n - 1$,
$$ v_i = \frac{1}{n} \sum_{j=0}^{n-1} V_j \alpha^{-ij} . $$
So the transform is a bijection from $F^n$ to $F^n$.
:::

::: proof
The sum over $j$ is $\sum_k v_k \sum_j \alpha^{(k-i)j}$. For $k = i$ the inner sum is $n$. For $k \ne i$ let $\beta = \alpha^{k-i}$. Then $\beta \ne 1$ and $\beta^n = 1$, so the inner sum is $(\beta^n - 1)/(\beta - 1) = 0$. So the double sum is $n v_i$. The formula shows that the transform is one to one, and $F^n$ is finite.
:::

::: lean thm:ffc-fourier-inverse
:::

The [[discrete-fourier-transform|discrete Fourier transform]] of A2 has $e^{-2\pi i/N}$ in place of $\alpha$ and the factor $1/\sqrt{N}$ on both sides (@def:cip-dft). That choice makes the transform unitary. Over a finite field the whole factor goes into the inverse, and there is no rounding.

::: algorithm alg:ffc-fourier (Fourier transform over a finite field)
1. input: $v \in F^n$ and $\alpha \in F$ of order $n$
2. for $j = 0, \dots, n - 1$: $V_j \leftarrow v(\alpha^j)$, by Horner's rule
3. return $V$
:::

::: lean alg:ffc-fourier
:::

This takes about $n^2$ products and $n^2$ sums in $F$.

## Convolution

For $u, v \in F^n$ the convolution $u * v$ is the word with the entries $(u * v)_k = \sum u_i v_l$, the sum over all pairs with $i + l \equiv k \pmod n$. It holds the coefficients of $u(x) v(x)$ modulo $x^n - 1$.

::: proposition prop:ffc-convolution (Convolution becomes a product)
Let $U$, $V$ and $W$ be the transforms of $u$, $v$ and $w = u * v$. Then $W_j = U_j V_j$ for every $j$.
:::

::: proof
Since $\alpha^n = 1$, the number $\alpha^{kj}$ depends only on $k$ modulo $n$. So $W_j$ is the sum of $u_i v_l \alpha^{(i + l)j}$ over all pairs $i, l$, which is $U_j V_j$.
:::

::: lean prop:ffc-convolution
:::

## Words over the small field

The words of a code over $\mathbb{F}_q$ have transforms over the larger field $F$.

::: proposition prop:ffc-conjugate-spectrum (Conjugate values)
Let $V$ be the transform of $v \in F^n$. All letters of $v$ lie in $\mathbb{F}_q$ exactly when $V_{qj} = V_j^q$ for every $j$, with indices modulo $n$.
:::

::: proof
The map $a \mapsto a^q$ is additive, so $V_j^q = \sum_i v_i^q \alpha^{qij}$. This is the transform of the word $v' = (v_0^q, \dots, v_{n-1}^q)$ at the index $qj$. If all $v_i$ lie in $\mathbb{F}_q$, then $v' = v$ and $V_j^q = V_{qj}$. Conversely, let $V_j^q = V_{qj}$ for all $j$. Since $\gcd(q, n) = 1$, the index $qj$ runs through all residues. So $v'$ and $v$ have the same transform, and $v' = v$ by @thm:ffc-fourier-inverse. So $v_i^q = v_i$, and $v_i \in \mathbb{F}_q$.
:::

::: lean prop:ffc-conjugate-spectrum
:::

So for a word over $\mathbb{F}_q$ the value at one index determines the values on the whole cyclotomic coset. If $V_s = 0$, then $V$ is 0 on all of $K_s$.

::: example ex:ffc-spectrum (A word of length 15)
Let $q = 2$ and $\alpha$ as in @ex:ffld-f16. The word $v$ of length 15 with $v(x) = 1 + x + x^4$ has its 1s at 0, 1 and 4. Since $v(\alpha) = 0$, $V_j = 0$ for $j = 1, 2, 4, 8$. The program finds $V_j = 1$ for $j = 0, 5, 10$, $V_j = \alpha^5$ for $j = 3, 11, 12, 14$, and $V_j = \alpha^{10}$ for $j = 6, 7, 9, 13$. For instance $V_6 = V_3^2$ (@fig:ffc-fourier).
:::

::: figure fig:ffc-fourier {fig=d5-ffc-fourier width=1}
A word over $\mathbb{F}_2$ of length 15 (top) and its transform over $\mathbb{F}_{16}$ (bottom). Each line below joins the indices of one cyclotomic coset. The value at $2j$ is the square of the value at $j$.
:::

The transform also measures the weight. Continue $V$ to a periodic sequence with $V_{j+n} = V_j$ for all integers $j$. Its linear complexity is the least $L \ge 0$ for which constants $c_1, \dots, c_L \in F$ exist with $V_j = c_1 V_{j-1} + \dots + c_L V_{j-L}$ for all integers $j$.

::: proposition prop:ffc-blahut (Blahut's theorem) {lean="none: needs the theory of the shortest register of a periodic sequence, which the module does not have; the proof is long"}
Let $V$ be the transform of $v \in F^n$. The weight $\operatorname{wt}(v)$ is the linear complexity of the periodic sequence $V$.
:::

For $v = 0$ both numbers are 0. Chapter 8 proves the theorem and uses it to decode. The word of @ex:ffc-spectrum has weight 3, so its 15 values obey a recurrence with three terms.

::: check chk:ffc-fourier
1. Let $n = 1$. What is the transform of $v = (v_0)$?
2. Find the transform of the word $(1, 1, \dots, 1)$ of length $n$, and the transform of $(1, 0, \dots, 0)$.
3. A word $v \in \mathbb{F}_2^{15}$ has $V_5 = \alpha$. Why is this impossible?
:::
