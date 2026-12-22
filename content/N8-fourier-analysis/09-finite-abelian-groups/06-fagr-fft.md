---
title: The fast Fourier transform
---

Write $\omega_N = e^{2\pi i/N}$. This section computes the plain sums
$$ A_k = \sum_{j=0}^{N-1} a_j \, \omega_N^{-jk} , \qquad k = 0, \dots, N - 1 , $$ {#eq:fagr-plain}
so $\hat a(k) = \frac1N A_k$ in the notation of Section 9.3. The idea is that half of the exponents repeat. If $N = 2m$, then $\omega_N^2 = \omega_m$ and $\omega_N^m = -1$. So the even indices $j$ see only the waves of $\mathbb{Z}/m\mathbb{Z}$, and so do the odd ones after a factor $\omega_N^{-k}$ is taken out. A2 set this step as an exercise, @exr:cip-fft, with the unitary scaling.

::: theorem thm:fagr-fft (The radix-2 transform)
Let $N = 2m$, and let $E_k$ and $O_k$ be the plain sums of length $m$ of $(a_0, a_2, \dots, a_{N-2})$ and of $(a_1, a_3, \dots, a_{N-1})$. Then for $0 \le k < m$
$$ A_k = E_k + \omega_N^{-k} O_k , \qquad A_{k + m} = E_k - \omega_N^{-k} O_k . $$ {#eq:fagr-step}
For $N = 2^n$ the repeated use of this step computes all $A_k$ with $\frac N2 \log_2 N$ complex multiplications and $N \log_2 N$ complex additions and subtractions.
:::

::: proof
Split @eq:fagr-plain into the terms with $j = 2r$ and $j = 2r + 1$ for $0 \le r < m$. Since $\omega_N^{-2rk} = \omega_m^{-rk}$,
$$ A_k = \sum_{r=0}^{m-1} a_{2r} \, \omega_m^{-rk} + \omega_N^{-k} \sum_{r=0}^{m-1} a_{2r+1} \, \omega_m^{-rk} . $$
For $0 \le k < m$ this is the first formula. At $k + m$ the two sums have the same values, because $\omega_m^{-rm} = 1$, and the factor is $\omega_N^{-k-m} = -\omega_N^{-k}$. This is the second formula.

Let $M(N)$ be the number of multiplications for $N = 2^n$. For $N = 1$ we have $A_0 = a_0$ and $M(1) = 0$. One step uses two transforms of length $m$ and the $m$ products $\omega_N^{-k} O_k$, so $M(2m) = 2M(m) + m$. If $M(m) = \frac m2 \log_2 m$, then $M(2m) = m \log_2 m + m = m \log_2(2m)$, and the formula follows by induction on $n$. The step also uses $2m$ additions and subtractions, and the same induction gives $N \log_2 N$ of them.
:::

The method is the [[cooley-tukey-algorithm|Cooley-Tukey algorithm]] for powers of $2$. We count one multiplication for each pair in @eq:fagr-step, also when the factor is $1$ or $-i$ and no multiplication would be needed. By this rule $N = 8$ takes $12$ multiplications and $N = 1024$ takes $5120$, while the direct sum takes $1024^2 = 1048576$, about $205$ times as many. For $N = 2^{20}$ the quotient is about $10^5$ (@fig:fagr-count).

::: figure fig:fagr-count {fig=n8-fagr-count width=0.85}
The number of complex multiplications for $N = 2^n$ points on a logarithmic scale. Full dots: the direct sum. Hollow dots: the radix-2 transform. The dashed segment is at $N = 1024$.
:::

::: algorithm alg:fagr-fft (Radix-2 transform)
By recursion:

1. input: $a_0, \dots, a_{N-1}$ with $N = 2^n$. If $N = 1$, return $a_0$.
2. Compute the transforms $E$ and $O$ of the numbers with even and with odd index by this algorithm.
3. For $0 \le k < \frac N2$ compute $t = \omega_N^{-k} O_k$, and set $A_k = E_k + t$ and $A_{k + N/2} = E_k - t$.
4. output: $A_0, \dots, A_{N-1}$.

In place:

1. input: an array $a$ of length $N = 2^n$. Exchange $a_j$ and $a_{r(j)}$ for all $j$, where $r(j)$ has the $n$ binary digits of $j$ in the opposite order.
2. For $m = 1, 2, 4, \dots, \frac N2$ cut $a$ into blocks of length $2m$. In each block, for $0 \le k < m$, let $u$ and $v$ be the entries at the places $k$ and $k + m$, let $t = \omega_{2m}^{-k} v$, and replace $u, v$ by $u + t, u - t$.
3. output: the array $a$, which now holds $A_0, \dots, A_{N-1}$.
:::

```go file=examples/N8/fft/fft.go region=recursion
if N == 1 {
    return []complex128{a[0]}, 0
}
m := N / 2
even, odd := make([]complex128, m), make([]complex128, m)
for j := range m {
    even[j], odd[j] = a[2*j], a[2*j+1]
}
E, c1 := FFT(even)
O, c2 := FFT(odd)
A := make([]complex128, N)
for k := range m {
    t := root(k, N) * O[k]
    A[k], A[k+m] = E[k]+t, E[k]-t
}
return A, c1 + c2 + m
```

The version in place does the same work without new arrays. The recursion first separates the indices by their last binary digit, then each half by the digit before it, and so on. At the bottom the index with the digits $j_{n-1} \dots j_1 j_0$ stands at the place $j_0 j_1 \dots j_{n-1}$. This is the exchange of step 1. After it, pairs of neighbors are the transforms of length $1$ to be joined first, as in @fig:fagr-butterfly.

```go file=examples/N8/fft/fft.go region=inplace
for j := range N {
    r := int(bits.Reverse64(uint64(j)) >> (64 - n))
    if j < r {
        a[j], a[r] = a[r], a[j]
    }
}
for m := 1; m < N; m *= 2 {
    for s := 0; s < N; s += 2 * m {
        for k := range m {
            t := w[k*(N/(2*m))] * a[s+m+k]
            a[s+k], a[s+m+k] = a[s+k]+t, a[s+k]-t
            count++
        }
    }
}
return count
```

::: figure fig:fagr-butterfly {fig=n8-fagr-butterfly width=0.95}
The transform in place on $8$ points, from left to right in three passes with $m = 1, 2, 4$. Each crossing joins two wires by $(u, v) \mapsto (u + t, u - t)$, where $t$ is $v$ times the factor at the lower wire. There are $12$ crossings. The heavy one computes $A_1$ and $A_5$.
:::

::: example ex:fagr-fft-four (Four points by hand)
For $a = (1, 2, 3, 4)$ the even part $(1, 3)$ has $E = (4, -2)$, and the odd part $(2, 4)$ has $O = (6, -2)$. With $\omega_4^{-1} = -i$ the step gives $A_0 = 4 + 6 = 10$, $A_2 = 4 - 6 = -2$, $A_1 = -2 + (-i)(-2) = -2 + 2i$ and $A_3 = -2 - 2i$. Divided by $\sqrt 4$ this is the vector $X$ of Section 9.1.
:::

The inverse needs no new program. By @eq:fagr-inversion, $a_j = \frac1N \sum_k A_k \omega_N^{jk}$. The conjugate of this sum is the plain transform of the numbers $\overline{A_k}$. So conjugate the $A_k$, transform, conjugate again and divide by $N$.

## Other lengths

The same splitting works for $N = pm$ with any $p \ge 2$. Write $j = pr + s$ with $0 \le s < p$. Then
$$ A_k = \sum_{s=0}^{p-1} \omega_N^{-sk} \sum_{r=0}^{m-1} a_{pr+s} \, \omega_m^{-rk} , $$ {#eq:fagr-general-step}
and the inner sums are $p$ transforms of length $m$. The factors $\omega_N^{-sk}$ stand between the two layers of sums. When the length is a product of two numbers without a common factor, they can be avoided.

Let $N = pq$ with $\gcd(p, q) = 1$. For $u$ modulo $p$ and $v$ modulo $q$ let $j = qu + pv$ modulo $N$. Different pairs give different $j$: modulo $p$ the class of $j$ is $qu$, and $q$ has an inverse modulo $p$, so $j$ determines $u$, and in the same way $v$. So all $N$ classes occur once. Since $\frac{jk}{N} = \frac{uk}{p} + \frac{vk}{q}$,
$$ A_k = \sum_{u=0}^{p-1} \omega_p^{-uk} \sum_{v=0}^{q-1} a_{qu+pv} \, \omega_q^{-vk} . $$ {#eq:fagr-coprime-step}
The inner sum depends only on $u$ and on $k$ modulo $q$, and the outer one uses $k$ modulo $p$. So $p$ transforms of length $q$ and then $q$ transforms of length $p$ give an array indexed by the pairs $(k \bmod p, k \bmod q)$. By the Chinese remainder theorem (@thm:chinese-remainder) each pair belongs to exactly one $k$ modulo $N$. In the language of Section 9.2, $\mathbb{Z}/pq\mathbb{Z}$ is isomorphic to $\mathbb{Z}/p\mathbb{Z} \times \mathbb{Z}/q\mathbb{Z}$, and @eq:fagr-coprime-step is the transform on the product. With direct sums inside it takes $pq^2 + qp^2 = N(p + q)$ multiplications, for $N = 15$ that is $120$ in place of $225$.

The volume D12 on algorithms studies the radix-2 transform as an example of divide and conquer.

::: check chk:fagr-fft
1. How many multiplications does the radix-2 transform take for $N = 16$?
2. Where does $a_3$ stand after step 1 of the version in place, for $N = 8$?
3. Why does @eq:fagr-coprime-step need $\gcd(p, q) = 1$?
:::
