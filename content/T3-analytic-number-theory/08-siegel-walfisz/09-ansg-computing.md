---
title: Computing
---

## All L-values from class numbers

The class number formula turns the values $L(1, \chi_D)$ into a count of triples, and one run finds them for all discriminants up to a bound.

::: algorithm alg:ansg-class-number (Class numbers and values at 1)
**Input:** a bound $X \ge 3$.

1. Set $h(n) = 0$ for $0 \le n \le X$.
2. For all integers $0 \le b \le a \le c$ with $a \ge 1$ and $n = 4ac - b^2 \le X$:
   | If $0 < b < a < c$, add $2$ to $h(n)$, for the forms with $b$ and with $-b$.
   | Otherwise add $1$ to $h(n)$.
3. For each fundamental discriminant $D = -n$ compute $L(1, \chi_D) = \frac{2 \pi h(n)}{w \sqrt n}$, with $w = 6$ for $D = -3$, $w = 4$ for $D = -4$ and $w = 2$ otherwise.

**Output:** $h(D)$ and $L(1, \chi_D)$ for all fundamental discriminants with $-X \le D < 0$.
:::

```go file=examples/T3/siegel/classnumber.go region=classnumbers
h := make([]int32, X+1)
for a := 1; 3*a*a <= X; a++ {
    for b := 0; b <= a; b++ {
        for c := a; 4*a*c-b*b <= X; c++ {
            if 0 < b && b < a && a < c {
                h[4*a*c-b*b] += 2 // the forms with b and with -b
            } else {
                h[4*a*c-b*b]++
            }
        }
    }
}
return h
```

The loop takes about $X^{3/2}$ steps. For $X = 10^6$ there are $303\,968$ fundamental discriminants. The command `go test -v ./T3/siegel -args -long` in the folder `examples` runs the full list. This takes about $10$ seconds of processor time. The usual tests stop at $X = 10^5$.

After $-163$ the first smaller value is $L(1, \chi_{-85507}) = 0.2364$, with $h = 22$. The least value up to $10^6$ is $L(1, \chi_{-991027}) = 0.1988$, with $h = 63$. @fig:ansg-l-one shows small $|D|$.

::: figure fig:ansg-l-one {fig=t3-ansg-l-one width=0.95}
The values $L(1, \chi_D)$ for the fundamental discriminants with $|D| \le 1000$, $D < 0$ on the left and $D > 0$ on the right. The circles mark the least value on each side, at $D = -163$ and at $D = 437$.
:::

The value at $-991027$ is still larger than $\frac{1}{2 \log \log |D|}$. Siegel's theorem would allow much smaller values for large $|D|$, like $e^{-\sqrt{\log |D|}}$. @exr:ansg-compute looks at this scale. The class numbers $1, 2, 3, 4, 5$ occur in the list for the last time at $D = -163$, $-427$, $-907$, $-1555$ and $-2683$.

## Counting representations

::: algorithm alg:ansg-representations (A prime plus a squarefree number)
**Input:** an integer $n \ge 3$.

1. Mark all $m \le n$ as squarefree. For each $d \ge 2$ with $d^2 \le n$ remove the mark of all multiples of $d^2$.
2. Set $R = 0$. For each prime $p < n$ add $1$ to $R$ if $n - p$ still has its mark.

**Output:** $R(n)$, the number of ways to write $n$ as a prime plus a squarefree number.
:::

```go file=examples/T3/siegel/representations.go region=representations
free, count := PowerFree(n, k), 0
progressions.EachPrime(n-1, func(p int) {
    if free[n-p] {
        count++
    }
})
return count
```

Here $k = 2$. With $k = 3$ the program counts numbers without a cube factor, as in @exr:ansg-cubefree.

## The error in the range of the theorem

For $A = 2$ and a given $x$ we take all $q \le \log^2 x$ and all classes prime to $q$, and look for the largest value of $\big| \psi(x; q, a) - \frac{x}{\varphi(q)} \big|$.

| $x$ | largest $q$ | largest error | at $q$ and $a$ | $\sqrt x$ | $x e^{-\sqrt{\log x}}$ |
|---|---|---|---|---|---|
| $10^3$ | $47$ | $20.2$ | $34$, $33$ | $31.6$ | $72.2$ |
| $10^4$ | $84$ | $63.0$ | $16$, $5$ | $100$ | $480.8$ |
| $10^5$ | $132$ | $186.8$ | $53$, $29$ | $316.2$ | $3360.5$ |
| $10^6$ | $190$ | $726.9$ | $34$, $13$ | $1000$ | $24308.7$ |

The largest error stays below $\sqrt x$. The last column has the shape of the bound in the theorem, but with $1$ in place of the tiny constant $\kappa$. So the theorem is far weaker than what we see. Its value is that it holds for all $x$ and all $q$ in the range, without any hypothesis.

::: check chk:ansg-computing
1. Follow @alg:ansg-class-number for $X = 8$. Which triples $(a, b, c)$ occur, and which class numbers result?
2. Why does the first loop of the program stop at $3a^2 \le X$?
3. The class number of $-991027$ is $63$. What would it be, approximately, if $L(1, \chi_D)$ were $1$?
:::
