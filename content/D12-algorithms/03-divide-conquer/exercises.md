---
title: Exercises
---

::: exercise exr:dac-tree-draw {level=1}
Draw the first three levels of the recursion tree of $T(n) = 3T(n/4) + n$ for $n = 4^k$, with the size of each node and the sum of each level. Which level dominates, and what is the order of $T(n)$?
:::

::: exercise exr:dac-exponents {level=1}
Find the exponent $p$ of @thm:dac-akra-bazzi and the order of $T(x)$ for each recurrence. (Put $z = 2^{-p}$.)

1. $T(x) = T(x/2) + 2T(x/4) + x$.
2. $T(x) = 4T(x/2) + T(x/4) + x$.
3. $T(x) = 2T(x/2) + 8T(x/4) + x^2$.
:::

::: exercise exr:dac-karatsuba-hand {level=1}
Multiply $1234 \cdot 5678$ by Karatsuba's method in base 10, with one split into halves of two digits and the school method for the three products. Check the result.
:::

::: exercise exr:dac-transform-4 {level=1}
Compute the transform of $(2, -1, 0, 1)$ with $\omega = i$, once by the definition and once by the two halves of @alg:dac-fft.
:::

::: exercise exr:dac-count-run {level=2}
Run @alg:dac-count-inversions on $6, 3, 8, 1, 5, 2, 7, 4$. Write the count of each merge, and check the total against a count of all pairs.
:::

::: exercise exr:dac-n-log-n {level=2}
Solve $T(x) = 2T(x/2) + x \ln x$ by @thm:dac-akra-bazzi. Then find the same order from the level sums of the recursion tree for $n = 2^k$.
:::

::: exercise exr:dac-closest-line {level=2}
Points $x_1, \dots, x_n$ lie on a line. Show that a closest pair is a pair of neighbours in the sorted order, and so it takes $O(n \log n)$ steps. In @alg:dac-closest-pair for points on the $x$ axis, how many points can the strip hold with $y$ at most $y_p + \delta$?
:::

::: exercise exr:dac-inverse-4 {level=2}
Find the vector $a$ of length 4 whose transform with $\omega = i$ is $(0, 4, 0, 0)$, by @prop:dac-inverse-transform. Then check your answer by the definition.
:::

::: exercise exr:dac-product-values {level=2}
Multiply $A(x) = x^3 + 1$ and $B(x) = x^3 - 1$ by their values at $x = 0, \pm 1, \pm 2, \pm 3$. Show that $x^6 - 1$ has the products as its values, and explain why no other polynomial of degree at most 6 has them.
:::

::: exercise exr:dac-akra-power {level=3}
Let $g(x) = x^c$ with $c \ge 0$ in the proof of @thm:dac-akra-bazzi. Show that $E(x) = d x^c$ with $d = (1 - \sum_i a_i b_i^c)/(c - p)$ if $c \ne p$, and $d = \sum_i a_i b_i^p \ln(1/b_i)$ if $c = p$. Show that $d > 0$ in all cases, and complete the induction of the proof with these constants.
:::

::: exercise exr:dac-seven-points {level=3}
1. Change line 8 of @alg:dac-closest-pair so that it tests the next seven points $s_{i+1}, \dots, s_{i+7}$ of the strip, or fewer at the end. Prove that the algorithm stays correct.
2. Many points can have $x = x_m$. Why does the algorithm split by the position $m$ in the order by $x$, and not into the points with $x < x_m$ and $x \ge x_m$?
:::

::: exercise exr:dac-toom-3 {level=3}
Split two numbers of $n$ digits into three parts, the coefficients of two polynomials $a(t)$ and $b(t)$ of degree 2. Compute $c = ab$ from the five products $a(0)b(0)$, $a(1)b(1)$, $a(-1)b(-1)$, $a(2)b(2)$ and $a_2 b_2$, the product of the leading coefficients. Write the five coefficients of $c$ as combinations of these products, and show that the method takes $\Theta(n^{\log_3 5})$ steps.
:::

::: exercise exr:dac-padding {level=3}
1. To multiply two polynomials of degree less than $n$, @thm:dac-convolution pads to a power of 2. Show that $N < 4n$, and that the padding costs at most a constant factor.
2. For $n = 3^k$, split the coefficients by their index modulo 3, and show that the transform takes $O(n \log n)$ operations by three calls of length $n/3$.
3. Padding $a$ with zeros to length $N$ does not give the transform of length $n$. Which values does it give?
:::

::: exercise exr:dac-real-transform {level=3}
Let $a$ be a real vector and $y$ its transform. Show that $y_{n-k} = \overline{y_k}$ for $0 < k < n$. Let $a$ and $b$ be two real vectors, and let $Y$ be the transform of $c = a + ib$. Show that the transform of $a$ is $(Y_k + \overline{Y_{n-k}})/2$, and find the transform of $b$. So one complex transform gives two real ones.
:::

::: exercise exr:dac-akra-sum {level=4 source=akra1998}
Akra and Bazzi stated their bound with the integral of @thm:dac-akra-bazzi [@akra1998]. The library of Lean uses the sum $\sum_{1 \le u < x} g(u)/u^{p+1}$ over the integers instead. Show that for $g$ of polynomial growth both forms give the same order of growth. Then solve $T(x) = T(x/2) + T(x/3) + x^2$ in both forms.
:::

::: exercise exr:dac-gauss-split {level=4 source=heideman1984}
J. W. Cooley and J. W. Tukey [@cooley1965] split a transform of length $n = r_1 r_2$ into transforms of lengths $r_1$ and $r_2$. M. T. Heideman, D. H. Johnson and C. S. Burrus found the idea in a note of Gauss from about 1805 [@heideman1984]. Write $j = j_1 + r_1 j_2$ and $k = k_2 + r_2 k_1$ with $0 \le j_1, k_1 < r_1$ and $0 \le j_2, k_2 < r_2$. Show that $y_k$ follows from $r_1$ transforms of length $r_2$, then $n$ products by powers of $\omega$, then $r_2$ transforms of length $r_1$. Count the operations for $n = 12$ by the definitions of the small transforms, and compare with $144$.
:::

::: exercise exr:dac-binary-carry {level=4 source=karatsuba1962}
Karatsuba and Ofman [@karatsuba1962] multiplied true numbers, not polynomials. In base 2, let $x = x_1 2^h + x_0$ and $y = y_1 2^h + y_0$ with $x_0, y_0 < 2^h$. The sums $x_0 + x_1$ and $y_0 + y_1$ can have $h + 1$ bits. Write $x_0 + x_1 = \alpha 2^h + u$ with $\alpha \in \{0, 1\}$ and $u < 2^h$, and the same for $y$. Show that $(x_0 + x_1)(y_0 + y_1)$ needs one product of numbers of $h$ bits and $O(h)$ further bit operations. Deduce that two numbers of $n$ bits multiply in $O(n^{\log_2 3})$ bit operations.
:::

::: exercise exr:dac-crossover {level=2 compute=true}
Run the benchmark `BenchmarkMul` of `examples/D12/divide` for the school method and for `Karatsuba` with the sizes $s = 1$ and $s = 32$ of @alg:dac-karatsuba, on $n = 16, 32, \dots, 4096$ digits in base $10^4$. At which $n$ does Karatsuba's method become faster than the school method? Why is the size $s = 1$ so slow?
:::
