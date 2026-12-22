---
title: Fast multiplication
---

Let $a(x) = \sum_{i=0}^{r-1} a_i x^i$ and $b(x) = \sum_{j=0}^{s-1} b_j x^j$ be polynomials with $r$ and $s$ coefficients. Their product has the $r + s - 1$ coefficients
$$ c_l = \sum_{i + j = l} a_i b_j , \qquad l = 0, \dots, r + s - 2 . $$ {#eq:fagr-coefficients}
The direct way takes $rs$ multiplications. But @eq:fagr-coefficients looks like a convolution, and a transform turns a convolution into a product.

Fill the two lists up with zeros to a length $N$, and let $A_k$ and $B_k$ be their plain sums on $\mathbb{Z}/N\mathbb{Z}$. Multiply them out:
$$ A_k B_k = \sum_{i, j} a_i b_j \, \omega_N^{-(i + j)k} . $$
So the numbers $A_k B_k$ are the plain sums of the list with the entries $\sum a_i b_j$ over all $i, j$ with $i + j \equiv l \pmod N$. This is $N$ times the convolution of Section 9.3. It agrees with $c_l$ if no sum $i + j$ passes $N - 1$, that is, if $N \ge r + s - 1$. If $N$ is smaller, the last coefficients are added to the first ones.

::: corollary cor:fagr-multiplication (Multiplication by three transforms)
Let $N = 2^n \ge r + s - 1$. Then the coefficients of $a(x) b(x)$ are
$$ c_l = \frac1N \sum_{k=0}^{N-1} A_k B_k \, \omega_N^{lk} , \qquad 0 \le l \le r + s - 2 . $$ {#eq:fagr-product-coefficients}
Three radix-2 transforms and the $N$ products $A_k B_k$ compute them with $\frac{3N}{2} \log_2 N + N$ complex multiplications, and $N$ divisions by $N$. For two polynomials of degree $d \ge 1$ these are $O(d \log d)$ operations.
:::

::: proof
For $0 \le i < r$ and $0 \le j < s$ we have $i + j \le r + s - 2 < N$. So $i + j \equiv l \pmod N$ with $0 \le l < N$ means $i + j = l$, and the numbers $A_k B_k$ are the plain sums of the list $c_0, \dots, c_{r+s-2}, 0, \dots, 0$. Inversion gives @eq:fagr-product-coefficients. By @thm:fagr-fft the transforms of $a$, of $b$ and the inverse transform take $\frac N2 \log_2 N$ multiplications each. For degree $d$ we have $r = s = d + 1$, and the least power of $2$ with $N \ge 2d + 1$ satisfies $N < 2(2d + 1) \le 6d$.
:::

::: algorithm alg:fagr-multiply (Product of polynomials)
1. input: the coefficients $a_0, \dots, a_{r-1}$ and $b_0, \dots, b_{s-1}$.
2. Let $N$ be the least power of $2$ with $N \ge r + s - 1$. Fill both lists up with zeros to the length $N$.
3. Compute the transforms $A$ and $B$ by @alg:fagr-fft, and replace $A_k$ by $A_k B_k$.
4. output: the first $r + s - 1$ entries of the inverse transform of $A$.
:::

```go file=examples/N8/fft/fft.go region=multiply
size := len(a) + len(b) - 1
N := 1
for N < size {
    N *= 2
}
A, B := make([]complex128, N), make([]complex128, N)
copy(A, a)
copy(B, b)
InPlace(A)
InPlace(B)
for k := range A {
    A[k] *= B[k]
}
return Inverse(A)[:size]
```

::: example ex:fagr-multiply (A product of two polynomials and of two integers)
Let $a(x) = 1 + 2x + 3x^2$ and $b(x) = 4 + 5x + x^2$. The product has five coefficients, so $N = 8$. The inverse transform of $A_k B_k$ gives $4, 13, 23, 17, 3$ and three zeros (@fig:fagr-multiplication). With $N = 4$ the last coefficient $3$ would be added to the first one, and the result would be $7, 13, 23, 17$.

Now put $x = 10$. Then $a(10) = 321$ and $b(10) = 154$, and $a(10) b(10)$ has the "digits" $4, 13, 23, 17, 3$ from the right. Carry the tens: $4$; $13$ gives $3$ and carries $1$; $24$ gives $4$ and carries $2$; $19$ gives $9$ and carries $1$; $4$. So $321 \cdot 154 = 49434$.
:::

::: figure fig:fagr-multiplication {fig=n8-fagr-multiplication width=1.0}
The product of $1 + 2x + 3x^2$ and $4 + 5x + x^2$ with $N = 8$. Above: the coefficients of the two factors and of the product. Below: the moduli of the two transforms and of their product $A_k B_k$, whose inverse transform is the list $c_j$ above it.
:::

## Integers with 1000 digits

The digits of an integer are the coefficients of a polynomial at $x = 10$. For two integers with $1000$ digits the product polynomial has $1999$ coefficients, so $N = 2048$. The three transforms take $3 \cdot 11264 = 33792$ complex multiplications, and the products $A_k B_k$ another $2048$. The school method takes $10^6$ products of digits. At the end the program carries, as in the example.

A computer calculates the transforms with rounded numbers. The coefficients $c_l$ are integers, so rounding to the nearest integer gives them exactly as long as each error is less than $\frac12$. Here $c_l \le 81 \cdot 1000$. In our test of twenty such products all errors were below $10^{-9}$, with numbers of $53$ binary digits. The radix-2 transform is accurate in general: with good values of the powers of $\omega_N$, the relative error of the computed vector $A$ in the Euclidean norm is at most a constant times $u \log_2 N$, where $u = 2^{-53}$ is the unit of rounding [@higham2002, Section 24.1]. For much longer integers a program needs shorter digits, more precise numbers, or a transform with exact arithmetic modulo a prime.

::: check chk:fagr-multiplication
1. Which $N$ does @alg:fagr-multiply choose for two polynomials of degree $100$?
2. What does the method return for $(1 + x)(1 - x)$ if $N = 2$ is used by mistake?
3. Why must the results be rounded before the carries?
:::
