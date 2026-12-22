---
title: The fast Fourier transform
---

This section evaluates a polynomial of degree less than $n$ at the $n$-th roots of unity in $O(n \log n)$ operations, and interpolates from these values with the same bound. Here $n$ is a power of 2, and the vectors are indexed from 0, as the coefficients of a polynomial are. Operations are additions and multiplications of complex numbers, each one step.

## The transform

Let $\omega = e^{2\pi i/n}$. It is a primitive $n$-th root of unity (@def:uni-primitive), and its powers $\omega^0, \omega^1, \dots, \omega^{n-1}$ are the $n$ distinct $n$-th roots of unity (@thm:uni-roots-of-unity).

::: definition def:dac-transform (The transform at the roots of unity)
Let $a = (a_0, \dots, a_{n-1})$ be a vector of complex numbers and $\omega = e^{2\pi i/n}$. The transform of $a$ is the vector $y = (y_0, \dots, y_{n-1})$ with
$$
y_k = \sum_{j=0}^{n-1} a_j \omega^{jk} = A(\omega^k) , \qquad 0 \le k < n ,
$$
where $A(x) = \sum_j a_j x^j$. It is also called the discrete Fourier transform of $a$.
:::

::: lean def:dac-transform
:::

By Horner's rule the transform takes $\Theta(n^2)$ operations. The roots of unity allow the split of @sec:dac-point-value at each level, because of the next lemma. @fig:dac-roots-of-unity shows it for $n = 8$.

::: lemma lem:dac-halving (Halving lemma)
Let $n$ be even and $\omega$ a primitive $n$-th root of unity. Then $\omega^{n/2} = -1$, and $\omega^2$ is a primitive $(n/2)$-th root of unity. So the squares of the $n$ powers $\omega^k$ are the $n/2$ powers of $\omega^2$, and $\omega^k$ and $\omega^{k + n/2} = -\omega^k$ have the same square.
:::

::: proof
The number $z = \omega^{n/2}$ has $z^2 = \omega^n = 1$, so $z = \pm 1$, and $z \ne 1$, since $\omega$ is primitive and $0 < n/2 < n$. So $z = -1$. Next, $(\omega^2)^j = 1$ exactly when $n$ divides $2j$, that is, when $n/2$ divides $j$. So $\omega^2$ is a primitive $(n/2)$-th root of unity.
:::

::: lean lem:dac-halving
:::

::: figure fig:dac-roots-of-unity {fig=d12-dac-roots-of-unity width=0.8}
Left: the eighth roots of unity $\omega^k$ with $\omega = e^{2\pi i/8}$. The opposite roots $\omega^1$ and $\omega^5 = -\omega^1$ are joined by a dashed line. Right: their squares are the fourth roots of unity $1, \omega^2, \omega^4, \omega^6$, and each fourth root is the square of two opposite eighth roots.
:::

## The algorithm

Split $A(x) = A_e(x^2) + x A_o(x^2)$, where $A_e$ has the coefficients $a_0, a_2, \dots, a_{n-2}$ and $A_o$ has $a_1, a_3, \dots, a_{n-1}$. Let $e_k = A_e(\omega^{2k})$ and $d_k = A_o(\omega^{2k})$ for $0 \le k < n/2$. These are the transforms of length $n/2$ of the two halves, with the root $\omega^2$. By @lem:dac-halving, for $0 \le k < n/2$,
$$
y_k = e_k + \omega^k d_k , \qquad y_{k + n/2} = e_k - \omega^k d_k .
$$

::: algorithm alg:dac-fft (Fast Fourier transform)
1. given $a_0, \dots, a_{n-1}$, with $n$ a power of 2, and a primitive $n$-th root of unity $\omega$
2. if $n = 1$, return $(a_0)$
3. let $e$ be the transform of $(a_0, a_2, \dots, a_{n-2})$ with the root $\omega^2$, by a call
4. let $d$ be the transform of $(a_1, a_3, \dots, a_{n-1})$ with the root $\omega^2$, by a call
5. for $k = 0$ to $n/2 - 1$
6. | let $t = \omega^k d_k$, $y_k = e_k + t$ and $y_{k+n/2} = e_k - t$
7. return $(y_0, \dots, y_{n-1})$
:::

The Go function `FFT` takes a sign $s$ and uses the root $e^{2\pi i s/n}$, so that $s = 1$ gives the transform and $s = -1$ gives the transform with $\omega^{-1}$:

```go file=examples/D12/divide/fft.go region=fft
func FFT(a []complex128, s float64) []complex128 {
    n := len(a)
    if n == 1 {
        return []complex128{a[0]}
    }
    h := n / 2
    even, odd := make([]complex128, h), make([]complex128, h)
    for j := range h {
        even[j], odd[j] = a[2*j], a[2*j+1]
    }
    ye, yo := FFT(even, s), FFT(odd, s)
    y := make([]complex128, n)
    for k := range h {
        t := cmplx.Rect(1, s*2*math.Pi*float64(k)/float64(n)) * yo[k]
        y[k], y[k+h] = ye[k]+t, ye[k]-t
    }
    return y
}
```

The **fast Fourier transform** is @alg:dac-fft, or an algorithm that computes the same values by the same splits.

::: theorem thm:dac-fft (The FFT)
For $n = 2^k$, @alg:dac-fft computes the transform of $a$ with $\frac{n}{2} \log_2 n$ multiplications by powers of $\omega$ and $n \log_2 n$ additions and subtractions. So it takes $O(n \log n)$ operations.
:::

::: proof
Correctness follows by induction on $k$ from the two formulas above. The halves are transforms with the root $\omega^2$, which is a primitive $(n/2)$-th root of unity by @lem:dac-halving. Let $M(n)$ and $S(n)$ count the multiplications and the additions. Then $M(1) = S(1) = 0$, and $M(n) = 2M(n/2) + n/2$ and $S(n) = 2S(n/2) + n$. Each level of the recursion tree does $n/2$ multiplications and $n$ additions, and there are $k = \log_2 n$ levels. So $M(n) = \frac{n}{2} \log_2 n$ and $S(n) = n \log_2 n$.
:::

::: lean thm:dac-fft
:::

## Without recursion

The leaves of the recursion tree hold the inputs in a new order. For $n = 8$, the first split puts $a_0, a_2, a_4, a_6$ to the left, and the second puts $a_0, a_4$ before $a_2, a_6$. The leaves hold $a_0, a_4, a_2, a_6, a_1, a_5, a_3, a_7$. The entry $a_j$ goes to the place whose 3 binary digits are those of $j$ in the reverse order: $a_1 = a_{001}$ goes to the place $100 = 4$. A program can permute the array into this bit-reversed order, and then combine blocks of lengths $2, 4, \dots, n$ in place, from the leaves upward. The step of line 6 on two entries is called a butterfly, after the shape of its drawing in @fig:dac-butterfly. The function `FFTIter` of the Go package does this, and @alg:dac-ntt below has the same loops.

::: figure fig:dac-butterfly {fig=d12-dac-butterfly width=0.95}
The butterfly network of the FFT for $n = 8$. The inputs enter in bit-reversed order, and three stages combine blocks of lengths 2, 4 and 8. Each butterfly multiplies its lower input by the power $\omega_m^k$ of $\omega_m = e^{2\pi i/m}$ written on it, and outputs the sum and the difference. The outputs $y_0, \dots, y_7$ come out in their natural order.
:::

## The inverse transform

::: proposition prop:dac-inverse-transform (The inverse transform)
Let $y$ be the transform of $a$ with the root $\omega$. Then
$$
a_j = \frac{1}{n} \sum_{k=0}^{n-1} y_k \omega^{-jk} , \qquad 0 \le j < n .
$$
So $a$ is $\frac{1}{n}$ times the transform of $y$ with the root $\omega^{-1}$, which is also a primitive $n$-th root of unity.
:::

::: proof
Put the definition of $y_k$ into the sum:
$$
\sum_{k=0}^{n-1} y_k \omega^{-jk} = \sum_{l=0}^{n-1} a_l \sum_{k=0}^{n-1} \omega^{(l-j)k} .
$$
The inner sum is $n$ if $n$ divides $l - j$, and 0 otherwise (@prop:uni-power-sums). For $0 \le j, l < n$, $n$ divides $l - j$ only if $l = j$. So the sum is $n a_j$.
:::

::: lean prop:dac-inverse-transform
:::

The inverse is a transform too, so the FFT computes it in $O(n \log n)$ operations.

::: theorem thm:dac-convolution (Products by the FFT)
Let $A$ and $B$ be polynomials of degree less than $n$, and let $N$ be the least power of 2 with $N \ge 2n - 1$. Pad $a$ and $b$ with zeros to length $N$, and let $\hat a$ and $\hat b$ be their transforms of length $N$. Then the coefficients of $C = AB$ are $\frac{1}{N}$ times the transform of the vector $(\hat a_k \hat b_k)_{k<N}$ with the root $\omega^{-1}$. They take $O(n \log n)$ operations.
:::

::: proof
The vector $\hat a$ holds the values $A(\omega^k)$, $\hat b$ holds $B(\omega^k)$, and their product holds $C(\omega^k)$ for $0 \le k < N$. The degree of $C$ is at most $2n - 2 < N$, so these values are the transform of the coefficients of $C$, padded to length $N$. @prop:dac-inverse-transform gives back the coefficients. The three transforms take $O(N \log N)$ operations and the products $N$, and $N < 4n$.
:::

::: lean thm:dac-convolution
:::

The function `PolyMulFFT` of the Go package follows the theorem with `FFTIter`. Two vectors of $10^6$ entries each need about $10^{12}$ products by the convolution formula. With $N = 2^{21}$, the three transforms need about $2 \cdot 10^8$ operations.

## Exact products modulo a prime

The values of `cmplx.Rect` and the products have rounding errors. The test of the Go package finds errors below $10^{-9}$ for $n \le 1024$, against the transform by the definition. Products of integers need exact coefficients, and so rounding must stay below $\frac12$, which fails for long inputs. The cure is to compute modulo a prime $P$, in the integers modulo $P$ of F1 ([[congruence|congruences]]).

The proofs above use only three facts about $\omega$: $\omega^n = 1$, $\omega^{n/2} = -1$, and $\sum_k \omega^{jk} = 0$ for $\omega^j \ne 1$. Let $P = 998244353 = 119 \cdot 2^{23} + 1$, a prime, as a division by all numbers up to $\sqrt{P}$ confirms. Its group of units has the order $P - 1 = 2^{23} \cdot 7 \cdot 17$. A computation shows $3^{(P-1)/q} \not\equiv 1 \pmod P$ for $q = 2, 7, 17$. So 3 has the order $P - 1$ modulo $P$, and in the words of number theory 3 is a primitive root modulo $P$. For each power $m = 2^r$ with $r \le 23$, the number $\omega_m = 3^{(P-1)/m} \bmod P$ then has the order $m$ exactly. Modulo a prime, $z^2 \equiv 1$ gives $z \equiv \pm 1$, so $\omega_m^{m/2} \equiv -1$. If $\omega^j \ne 1$, then $(\omega^j - 1) \sum_k \omega^{jk} = \omega^{jn} - 1 \equiv 0$, and $\omega^j - 1$ has a [[modular-inverse|modular inverse]], so the sum is 0. The division by $n$ is the product with $n^{P-2}$, by Fermat's little theorem (@thm:fermat-little).

::: algorithm alg:dac-ntt (Transform modulo $P$)
1. given $a_0, \dots, a_{n-1}$ modulo $P$, with $n = 2^r$ and $r \le 23$
2. permute $a$ into bit-reversed order
3. for $m = 2, 4, \dots, n$
4. | let $w = 3^{(P-1)/m} \bmod P$
5. | for each block $a_b, \dots, a_{b+m-1}$ with $b = 0, m, 2m, \dots$
6. | | for $k = 0$ to $m/2 - 1$
7. | | | let $u = a_{b+k}$ and $t = w^k a_{b+k+m/2} \bmod P$
8. | | | let $a_{b+k} = (u + t) \bmod P$ and $a_{b+k+m/2} = (u - t) \bmod P$
:::

For the inverse, the program uses $w^{-1} \equiv w^{P-2}$ in line 4 and then multiplies each entry by $n^{P-2}$:

```go file=examples/D12/divide/fft.go region=ntt
func NTT(a []uint64, invert bool) {
    n := len(a)
    BitReverse(a)
    for m := 2; m <= n; m *= 2 {
        w := PowMod(G, (P-1)/uint64(m))
        if invert {
            w = PowMod(w, P-2)
        }
        for b := 0; b < n; b += m {
            x := uint64(1)
            for k := range m / 2 {
                u, t := a[b+k], x*a[b+k+m/2]%P
                a[b+k], a[b+k+m/2] = (u+t)%P, (u+P-t)%P
                x = x * w % P
            }
        }
    }
    if invert {
        inv := PowMod(uint64(n), P-2)
        for i := range a {
            a[i] = a[i] * inv % P
        }
    }
}
```

The function `MulNTT` multiplies two integers of $n$ decimal digits. Each coefficient of the product is at most $81n$, which is less than $P$ for $n < 1.2 \cdot 10^7$. So the coefficients modulo $P$ are the true ones, and a carry pass gives the digits. The length $N$ must divide $2^{23}$, so this works for numbers of up to about 4 million digits, with $O(n \log n)$ operations on words. The test of the package compares `MulNTT` with `math/big`.

::: check chk:dac-fft
1. Compute the transform of $(1, 2, 3, 4)$ with $\omega = i$.
2. Write the bit-reversed order of $a_0, \dots, a_{15}$.
3. How many complex multiplications does the FFT make for $n = 1024$, and how many does the transform by the definition make?
:::
