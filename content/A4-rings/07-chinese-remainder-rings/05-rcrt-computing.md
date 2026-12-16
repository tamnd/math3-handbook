---
title: Computing with remainders
---

A computer adds and multiplies numbers of one machine word in one step. Larger integers need many steps. The theorem gives another way to compute with them. Choose primes $p_1, \dots, p_k$ of one word each, and let $M = p_1 \cdots p_k$. By @cor:rcrt-f1,
$$ \mathbb{Z}/M \cong \mathbb{Z}/p_1 \times \dots \times \mathbb{Z}/p_k . $$
A sum or a product in $\mathbb{Z}/M$ becomes $k$ sums or products of single words, one for each prime. They do not depend on each other, so they can run in parallel. At the end, @alg:rcrt-integers rebuilds the result modulo $M$.

## A product through four primes

The method gives the result modulo $M$. If we know that the true result $c$ satisfies $0 \leq c < M$, then the remainder modulo $M$ is $c$ itself. For a product $ab$ of two nonnegative integers this holds when $M > ab$.

::: example ex:rcrt-four-primes (A product through four primes)
Take $a = 1234$ and $b = 5678$, and the primes $97$, $101$, $103$ and $107$. Their product is $M = 107972737$, which is larger than $ab$. The remainders are
$$ \begin{aligned} a \bmod 97 &= 70, & b \bmod 97 &= 52, & 70 \cdot 52 &\equiv 51 \pmod{97}, \\ a \bmod 101 &= 22, & b \bmod 101 &= 22, & 22 \cdot 22 &\equiv 80 \pmod{101}, \\ a \bmod 103 &= 101, & b \bmod 103 &= 13, & 101 \cdot 13 &\equiv 77 \pmod{103}, \\ a \bmod 107 &= 57, & b \bmod 107 &= 7, & 57 \cdot 7 &\equiv 78 \pmod{107}. \end{aligned} $$
@alg:rcrt-integers rebuilds the number with the remainders $51$, $80$, $77$, $78$, and it gives $7006652$. This is $1234 \cdot 5678$.
:::

@fig:rcrt-multimodular shows the three stages of the example.

::: figure fig:rcrt-multimodular {fig=a4-rcrt-multimodular width=0.9}
The product $1234 \cdot 5678$ through the four primes $97$, $101$, $103$ and $107$. The numbers are reduced modulo each prime, and each box multiplies two remainders modulo its prime. The four results rebuild the product $7006652$.
:::

The package `crt` multiplies in this way. Each prime is below $2^{31}$, so two remainders and their product fit in a 64-bit integer:

```go file=examples/A4/crt/crt.go region=multimodular
rs := make([]*big.Int, len(ps))
ms := make([]*big.Int, len(ps))
t := new(big.Int)
for i, p := range ps {
    ms[i] = big.NewInt(p)
    x := t.Mod(a, ms[i]).Int64()
    y := t.Mod(b, ms[i]).Int64()
    rs[i] = big.NewInt(x * y % p) // the product in Z/p
}
c, err := Solve(rs, ms)
if err != nil {
    panic(err) // the primes are distinct, so they are coprime
}
return c
```

If the primes are too few, so that $M \leq ab$, the method still runs, and it returns $ab \bmod M$. The tests of the package compare the result with the product of `math/big` for random numbers of $1000$ digits. A product of two such numbers has at most $2000$ digits. A prime close to $2^{31}$ has about $9.3$ digits, so about $215$ primes are enough.

## Polynomials and negative numbers

Products of polynomials with integer coefficients work in the same way. Reduce the coefficients modulo each prime, multiply in $\mathbb{F}_p[x]$, and rebuild each coefficient of the product. The coefficients can be negative. So we take the remainder modulo $M$ in the symmetric range from $-M/2$ to $M/2$. This gives the true coefficient when its absolute value is less than $M/2$.

::: example ex:rcrt-poly-product (A product of polynomials)
Multiply $f = 2x - 3$ and $g = x + 5$ through the primes $5$ and $7$, with $M = 35$. Modulo $5$, $f = 2x + 2$ and $g = x$, so $fg = 2x^2 + 2x$. Modulo $7$, $f = 2x + 4$ and $g = x + 5$, so $fg = 2x^2 + 14x + 20 = 2x^2 + 6$. Rebuild each coefficient modulo $35$:

- $x^2$: $2$ modulo $5$ and $2$ modulo $7$, so $2$.
- $x$: $2$ modulo $5$ and $0$ modulo $7$, so $7$.
- $1$: $0$ modulo $5$ and $6$ modulo $7$, so $20$, which is $-15$ in the range from $-17.5$ to $17.5$.

So $fg = 2x^2 + 7x - 15$. Here the two primes were enough, but we did not know it in advance. The coefficients of $f$ and $g$ have absolute value at most $5$, and each coefficient of $fg$ is a sum of at most two products. So its absolute value is at most $50$, and $M > 100$ is safe. A third prime $11$ gives $M = 385$.
:::

## The cost

Let $a$ and $b$ have $n$ words each, and let $k$ be about $2n$, so that $M > ab$. The method has three stages.

- Reduction: each remainder of an $n$-word number modulo a one-word prime costs about $n$ word operations. So the $2k$ remainders cost about $2kn$, which is a multiple of $n^2$.
- Multiplication: $k$ products of single words, so about $k$ steps.
- Reconstruction: @alg:rcrt-integers forms numbers $e_i$ of about $k$ words. Done directly, it costs a multiple of $k^2$ word operations.

So the whole product costs a multiple of $n^2$, like the product of the school volumes. The method gains in two other ways. First, the $k$ products run in parallel. Second, a long computation can run entirely on the remainders and be rebuilt only once at the end. A determinant of an integer matrix, or a product of many polynomials, needs one reduction and one reconstruction, with all the work in between done on single words.

Garner's method rebuilds the number with a different form of the same theorem [@garner1959; @knuth1997, Section 4.3.2]. It writes the result as
$$ x = v_1 + v_2 p_1 + v_3 p_1 p_2 + \dots + v_k p_1 \cdots p_{k-1}, \qquad 0 \leq v_i < p_i , $$
and finds the digits $v_1, v_2, \dots$ one by one, with only single words until the last sum. @exr:rcrt-garner works it out.

::: check chk:rcrt-computing
1. Multiply $123$ by $45$ through the primes $7$, $11$ and $13$. Is $M = 1001$ large enough?
2. A product of two numbers of $100$ digits must be rebuilt from primes close to $10^4$. How many primes are needed?
3. Find the integer between $-17$ and $17$ that is $3$ modulo $5$ and $4$ modulo $7$.
:::
