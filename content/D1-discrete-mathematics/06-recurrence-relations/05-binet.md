---
title: Binet's formula and the golden ratio
---

The Fibonacci rule $F_n = F_{n-1} + F_{n-2}$ has the characteristic polynomial $x^2 - x - 1$. Its roots, by the quadratic formula, are $(1 \pm \sqrt{5})/2$. The larger one has a name of its own.

## The golden ratio

::: definition def:golden-ratio (Golden ratio)
The **golden ratio** is the number $\phi = \frac{1 + \sqrt{5}}{2} \approx 1.618$. We write $\psi = \frac{1 - \sqrt{5}}{2} \approx -0.618$ for the other root of $x^2 - x - 1$.
:::

::: lean def:golden-ratio
:::

The two roots of $x^2 - x - 1$ have the sum 1 and the product $-1$, so
$$ \phi^2 = \phi + 1 , \qquad \psi^2 = \psi + 1 , \qquad \phi + \psi = 1 , \qquad \phi \psi = -1 , \qquad \phi - \psi = \sqrt{5} . $$ {#eq:rec-phi-facts}
In particular $\psi = -1/\phi$, so $\lvert \psi \rvert < 1$. The name comes from geometry. A rectangle with the sides $\phi$ and 1 has a special shape. Cut off a square of side 1. The rest is a rectangle with the sides 1 and $\phi - 1 = 1/\phi$, which has the same shape as the first one. @fig:rec-spiral shows rectangles made from squares with the Fibonacci numbers as sides, whose shapes come close to this one.

::: figure fig:rec-spiral {fig=d1-golden-spiral width=0.7}
Squares with the sides 1, 1, 2, 3, 5, 8 and 13 fill a rectangle of 21 by 13. Each square sits on a long side of the rectangle of the squares before it, and a quarter circle in each square makes a spiral. After $k$ squares the rectangle has the sides $F_k$ and $F_{k+1}$.
:::

## Binet's formula

::: theorem thm:binet (Binet's formula)
For each $n \ge 0$,
$$ F_n = \frac{\phi^n - \psi^n}{\sqrt{5}} . $$ {#eq:rec-binet}
:::

::: proof
The roots $\phi$ and $\psi$ of $x^2 - x - 1$ are distinct. By @thm:distinct-roots-solution, $F_n = b_1 \phi^n + b_2 \psi^n$ for some numbers $b_1$ and $b_2$. The start values give $b_1 + b_2 = F_0 = 0$ and $b_1 \phi + b_2 \psi = F_1 = 1$. So $b_2 = -b_1$ and $b_1 (\phi - \psi) = 1$, that is, $b_1 = 1/\sqrt{5}$.
:::

::: lean thm:binet
:::

F1 Chapter 7 proves the same formula by strong induction (@exr:ind-binet), but the proof there needs the formula first. Here the formula comes out of the method. It is a strange formula: the right side has square roots of 5, but its value is an integer for each $n$. The second term is small, and this gives a simpler formula.

::: proposition prop:rec-fib-nearest (The nearest integer)
For each $n \ge 0$, $F_n$ is the integer nearest to $\phi^n / \sqrt{5}$.
:::

::: proof
By @eq:rec-binet, $F_n - \phi^n/\sqrt{5} = -\psi^n/\sqrt{5}$. Since $\lvert \psi \rvert < 1$ and $\sqrt{5} > 2$, this difference has absolute value less than $\frac12$.
:::

::: lean prop:rec-fib-nearest
:::

So $F_n$ grows like a power of $\phi$, by a factor of about 1.618 at each step, as @fig:rec-growth showed. In decimal digits, $F_n$ has about $n \log_{10} \phi \approx 0.209 n$ digits: $F_{100} = 354224848179261915075$ has 21 digits. The quotient of two neighbours comes close to $\phi$, as in @fig:rec-ratio.

::: proposition prop:rec-fib-ratio (Quotients of neighbours)
For each $n \ge 0$, $F_{n+1} - \phi F_n = \psi^n$. So for $n \ge 1$,
$$ \frac{F_{n+1}}{F_n} - \phi = \frac{\psi^n}{F_n} , $$
which is negative for odd $n$, positive for even $n$, and less than $0.62^n$ in absolute value.
:::

::: proof
By @eq:rec-binet, $\sqrt{5} (F_{n+1} - \phi F_n) = \phi^{n+1} - \psi^{n+1} - \phi^{n+1} + \phi \psi^n = \psi^n (\phi - \psi) = \sqrt{5} \, \psi^n$. Divide by $F_n \ge 1$. The sign is the sign of $\psi^n$, and $\lvert \psi \rvert < 0.62$.
:::

::: lean prop:rec-fib-ratio
:::

::: figure fig:rec-ratio {fig=d1-fibonacci-ratio width=0.85}
The quotients $F_{n+1}/F_n$ for $n = 1$ to 12. They lie below the dashed line at $\phi$ for odd $n$ and above it for even $n$. From $n = 9$ on, they differ from $\phi$ by less than 0.001.
:::

The difference $\psi^n / F_n$ shrinks by a factor of about $\phi^2 \approx 2.6$ at each step. So the quotients $F_{n+1}/F_n$ come as close to $\phi$ as we like, and N1 would say that they tend to $\phi$.

## Fast doubling

How do we compute $F_n$ for a large $n$, say $n = 10^6$? The loop of F1 (@alg:fib-iter) makes $n$ additions. @prop:rec-fib-nearest looks faster, but it needs $\phi$ to about $0.209n$ digits, and floating point numbers have about 16. A third way jumps from $F_k$ to $F_{2k}$.

::: proposition prop:rec-doubling (Doubling formulas)
For each $m \ge 1$ and $n \ge 0$, $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$. In particular, for each $k \ge 0$,
$$ F_{2k} = F_k (2F_{k+1} - F_k) , \qquad F_{2k+1} = F_k^2 + F_{k+1}^2 . $$
:::

::: proof
Fix $m \ge 1$ and use strong induction on $n$. For $n = 0$ the right side is $F_m \cdot 1 + F_{m-1} \cdot 0 = F_m$, and for $n = 1$ it is $F_m + F_{m-1} = F_{m+1}$. If the formula holds for $n$ and $n + 1$, add the two equations: the left sides give $F_{m+n} + F_{m+n+1} = F_{m+n+2}$, and the right sides give $F_m F_{n+3} + F_{m-1} F_{n+2}$. This is the formula for $n + 2$.

For $m = n = k \ge 1$, the formula gives $F_{2k} = F_k F_{k+1} + F_{k-1} F_k = F_k (F_{k+1} + F_{k-1})$, and $F_{k-1} = F_{k+1} - F_k$. For $m = k + 1$ and $n = k$, it gives $F_{2k+1} = F_{k+1}^2 + F_k^2$. Both also hold for $k = 0$, since $F_0 = 0$ and $F_1 = 1$.
:::

::: lean prop:rec-doubling
:::

The doubling formulas carry the pair $(F_k, F_{k+1})$ to $(F_{2k}, F_{2k+1})$, and then one addition gives $(F_{2k+1}, F_{2k+2})$. Write $n$ in base 2 and read its bits from the left. If $k$ is the number that the bits read so far make, the next bit $\beta$ turns $k$ into $2k + \beta$.

::: algorithm alg:fast-doubling (Fast doubling)
1. given $n \in \mathbb{N}$ with the bits $\beta_{\ell-1} \dots \beta_1 \beta_0$ in base 2
2. set $(a, b) = (0, 1)$
3. for $i$ from $\ell - 1$ down to 0
4. | set $(c, d) = \bigl( a(2b - a), \; a^2 + b^2 \bigr)$
5. | if $\beta_i = 1$ then set $(a, b) = (d, c + d)$, else set $(a, b) = (c, d)$
6. return $a$
:::

::: lean alg:fast-doubling
:::

Before each round, $(a, b) = (F_k, F_{k+1})$, where $k$ is the number that the bits read so far make; at the start $k = 0$. By @prop:rec-doubling the round sets $(a, b) = (F_{2k+\beta_i}, F_{2k+\beta_i+1})$, and this is the invariant for the next $k$. After the last round $k = n$. The loop runs $\ell \approx \log_2 n$ times, with a few multiplications each. In Go, with the big integers of the package `math/big`:

```go file=examples/D1/fibonacci/fibonacci.go region=doubling
a, b := big.NewInt(0), big.NewInt(1) // a = F_k and b = F_{k+1}, for k = 0
for i := bits.Len(uint(n)) - 1; i >= 0; i-- {
    t := new(big.Int).Lsh(b, 1)
    t.Sub(t, a)
    c := new(big.Int).Mul(a, t) // F_{2k} = F_k (2 F_{k+1} - F_k)
    d := new(big.Int).Mul(a, a)
    d.Add(d, new(big.Int).Mul(b, b)) // F_{2k+1} = F_k^2 + F_{k+1}^2
    if n>>i&1 == 1 {
        c.Add(c, d) // F_{2k+2} = F_{2k} + F_{2k+1}
        c, d = d, c // now k becomes 2k + 1
    }
    a, b = c, d // k is now 2k or 2k + 1: the bits of n read so far
}
return a
```

The tests of `examples/D1/fibonacci` compare fast doubling with the loop for $n \le 2000$ and check Cassini's identity for $n \le 300$. They also compute $\phi^n/\sqrt{5}$ in `float64` and round it, as in @prop:rec-fib-nearest, and find the first $n$ where the result is wrong. The example in the package prints $F_{100}$ and the number of bits of $F_{300}$, then that $n$ with the true $F_n$ and the rounded value, and then a period that @exr:rec-pisano explains:

```text
354224848179261915075 208
76 3416454622906707 3416454622906706
60
```

So the floating point formula fails first at $n = 76$, where $F_{76}$ has 16 digits. A `float64` holds 53 bits, about 16 decimal digits, and the small error in the stored value of $\phi$ grows with the power. The formula is exact, but the computer does not compute it exactly.

::: check chk:rec-binet
1. Use @eq:rec-phi-facts to compute $\phi^3$ and $\phi^4$ in the form $a + b\phi$ with integers $a$ and $b$.
2. Use @prop:rec-fib-nearest and $\phi^{10} \approx 122.99$ to find $F_{10}$.
3. Compute $F_{10}$, $F_{11}$, $F_{20}$ and $F_{21}$ from $F_5 = 5$ and $F_6 = 8$ by the doubling formulas.
:::
