---
title: Fast multiplication of integers
---

An integer of $n$ digits in base $B$ is $x = \sum_{j<n} x_j B^j$ with digits $0 \le x_j < B$. The school method multiplies each digit of $x$ by each digit of $y$, which makes $n^2$ digit products, and then adds the rows. D1, Section 16.5, showed Karatsuba's idea and its bound by the master theorem. This section turns the idea into an algorithm on arrays of digits and counts its products exactly.

## Three products instead of four

Treat the digits as the coefficients of a polynomial: $x = a(B)$ with $a(t) = \sum_j x_j t^j$. Multiply the polynomials first, and carry at the end. The product $c = ab$ has the coefficients $c_k = \sum_{i+j=k} x_i y_j$, which can exceed $B$. The carry pass then writes $c(B)$ in base $B$ in $O(n)$ steps. In the Go package $B = 10^4$, and a coefficient fits into a word for each size that we test.

Split $a = a_0 + t^h a_1$ and $b = b_0 + t^h b_1$, where $a_0$ and $b_0$ hold the $h = \lfloor n/2 \rfloor$ low coefficients. The school method needs the four products in
$$
ab = a_0 b_0 + t^h (a_0 b_1 + a_1 b_0) + t^{2h} a_1 b_1 .
$$
The middle term is $(a_0 + a_1)(b_0 + b_1) - a_0 b_0 - a_1 b_1$, and so three products of half size suffice.

::: algorithm alg:dac-karatsuba (Karatsuba's multiplication)
1. given the coefficients of $a$ and $b$, two polynomials with $n$ coefficients each, and a size $s \ge 1$
2. if $n \le s$, return the school product of $a$ and $b$
3. let $h = \lfloor n/2 \rfloor$, and split $a = a_0 + t^h a_1$ and $b = b_0 + t^h b_1$
4. let $z_0 = a_0 b_0$ and $z_2 = a_1 b_1$, by two calls
5. let $z_1 = (a_0 + a_1)(b_0 + b_1)$, by one call
6. return $z_0 + t^h (z_1 - z_0 - z_2) + t^{2h} z_2$
:::

The halves $a_1$ and $b_1$ and the sums $a_0 + a_1$ and $b_0 + b_1$ have $n - h$ coefficients each, so each call gets two polynomials of the same length. The result $z_1 - z_0 - z_2 = a_0 b_1 + a_1 b_0$ is exact, since no carry has been made yet. Below the size $s$, the school method is faster than more calls, as the exercises measure.

```go file=examples/D12/divide/karatsuba.go region=karatsuba
func Karatsuba(a, b []int, cut int) []int {
    n := len(a)
    if n <= max(cut, 1) {
        return School(a, b)
    }
    h := n / 2
    a0, a1, b0, b1 := a[:h], a[h:], b[:h], b[h:]
    z0 := Karatsuba(a0, b0, cut)
    z2 := Karatsuba(a1, b1, cut)
    z1 := Karatsuba(addPoly(a0, a1), addPoly(b0, b1), cut)
    c := make([]int, 2*n-1)
    for i, v := range z0 { // z0 + (z1 - z0 - z2) B^h + z2 B^2h
        c[i] += v
        c[i+h] -= v
    }
    for i, v := range z2 {
        c[i+2*h] += v
        c[i+h] -= v
    }
    for i, v := range z1 {
        c[i+h] += v
    }
    return c
}
```

The **Karatsuba algorithm** is @alg:dac-karatsuba followed by the carry pass. Its cost is counted in digit products.

::: theorem thm:dac-karatsuba (Karatsuba's bound)
With $s = 1$, @alg:dac-karatsuba makes exactly $3^k = n^{\log_2 3}$ digit products for $n = 2^k$. For every $n$ it takes $\Theta(n^{\log_2 3})$ steps, and $\log_2 3 \approx 1.585$.
:::

::: proof
The algorithm is correct by strong induction on $n$, from the identity for the middle term. Let $K(n)$ be the number of digit products for $n = 2^k$. Then $K(1) = 1$ and $K(2^k) = 3K(2^{k-1})$, so $K(2^k) = 3^k$, and $3^k = 2^{k \log_2 3} = n^{\log_2 3}$. For every $n$, the steps satisfy $T(n) = T(\lfloor n/2 \rfloor) + 2T(\lceil n/2 \rceil) + \Theta(n)$, since the sums, the differences and the shifts take $\Theta(n)$ steps. This is an Akra-Bazzi recurrence with ceilings and $\sum_i a_i b_i^p = 3 \cdot 2^{-p}$. So $p = \log_2 3$, and the integral of @thm:dac-akra-bazzi is bounded, as in @ex:dac-master-case.
:::

::: lean thm:dac-karatsuba
:::

@fig:dac-karatsuba compares the two counts. At $n = 1024$ the school method makes 1,048,576 digit products and Karatsuba's method 59,049, about 18 times fewer. Each call also does additions, and these make the true cost larger than the count of products. In the Go package with $s = 32$, the method beats the school method from about 256 digits in base $10^4$.

::: figure fig:dac-karatsuba {fig=d12-dac-karatsuba width=0.7}
Digit products of the school method, $n^2$, and of Karatsuba's method, $3^k$ for $n = 2^k$, on logarithmic scales. The lines have the slopes 2 and $\log_2 3 \approx 1.585$, and at $n = 1024$ they are a factor of about 18 apart.
:::

## Beyond three products

A. L. Toom split each number into three parts in 1963 [@knuth1997, Section 4.3.3]. The parts are the coefficients of two polynomials of degree 2, whose product has degree 4. Five values of the product fix it, as @sec:dac-point-value shows, and each value is one product of numbers of size $n/3$. So $T(n) = 5T(n/3) + O(n)$, and $T(n) = \Theta(n^{\log_3 5})$ with $\log_3 5 \approx 1.465$. With $k$ parts, $2k - 1$ products give the exponent $\log_k(2k - 1)$, which tends to 1 as $k$ grows, but the cost of the additions grows with $k$.

A. Schönhage and V. Strassen multiplied in 1971 with $O(n \log n \log \log n)$ bit operations [@schonhage1971]. Their method uses the fast Fourier transform of @sec:dac-fft. D. Harvey and J. van der Hoeven reached $O(n \log n)$ bit operations in 2021 [@harvey2021]. @fig:dac-multiplication-history shows the exponents by year.

::: figure fig:dac-multiplication-history {fig=d12-dac-multiplication-history width=0.8}
The exponent of the best known method to multiply two numbers of $n$ digits, by year up to 2021. It is 2 for the school method, $\log_2 3$ for Karatsuba (1962) and $\log_3 5$ for Toom (1963). It is 1 with the factors $\log n \log \log n$ (1971) and $\log n$ (2021). The dashed curve shows the exponents $\log_k(2k - 1)$ of Toom's splitting into $k$ parts, which is drawn without dates.
:::

::: check chk:dac-karatsuba
1. Multiply $12 \cdot 34$ with the three products of Karatsuba's method in base 10.
2. How many digit products does the method make for $n = 64$ with $s = 1$? With $s = 8$, where the school method makes 64 products below the size 8?
3. Why does Karatsuba's method multiply the polynomials before it carries?
:::
