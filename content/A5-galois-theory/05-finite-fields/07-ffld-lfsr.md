---
title: Shift registers and the field with 256 elements
---

Finite fields are built into hardware. A row of bits that shifts and feeds back, the linear feedback shift register, computes powers of $x$ in $\mathbb{F}_2[x]/(f)$. The field with 256 elements turns bytes into a field, and the AES cipher computes in it.

## Linear feedback shift registers

::: definition def:ffld-lfsr (Linear feedback shift register)
Let $f = x^n + c_{n-1}x^{n-1} + \dots + c_1x + c_0 \in \mathbb{F}_2[x]$. The **linear feedback shift register** with feedback polynomial $f$ has $n$ cells $s_0, \dots, s_{n-1}$, each holding a bit. One step replaces the state $(s_0, \dots, s_{n-1})$ by
$$ (c_0s_{n-1},\ s_0 + c_1s_{n-1},\ s_1 + c_2s_{n-1},\ \dots,\ s_{n-2} + c_{n-1}s_{n-1}) . $$
:::

::: lean def:ffld-lfsr
:::

Each bit moves up one cell, and the bit leaving the top cell is added into the cells $i$ with $c_i = 1$. In hardware this is a row of flip-flops and a few XOR gates.

The algebra is multiplication by $x$. Read the state as the class $s = s_0 + s_1x + \dots + s_{n-1}x^{n-1}$ in $\mathbb{F}_2[x]/(f)$. Then
$$ xs = s_0x + \dots + s_{n-2}x^{n-1} + s_{n-1}x^n , $$
and $x^n = c_0 + c_1x + \dots + c_{n-1}x^{n-1}$ modulo $f$, since $-1 = 1$. So one step of the register is the map $s \mapsto xs$, and after $k$ steps the state is $x^ks$. @fig:ffld-lfsr shows the register of $x^4 + x + 1$, where the step is $(s_0, s_1, s_2, s_3) \mapsto (s_3, s_0 + s_3, s_1, s_2)$.

::: figure fig:ffld-lfsr {fig=a5-ffld-lfsr width=0.95}
Top: the register of $f = x^4 + x + 1$, with cells $s_0, \dots, s_3$. The bit of $s_3$ returns to $s_0$ and is added into $s_1$. Bottom: the fifteen states from $1000$, the class 1, written $s_0s_1s_2s_3$. The state after $k$ steps is $x^k$ modulo $f$, the register passes through every nonzero state once, and after 15 steps it returns to $1000$.
:::

::: proposition prop:ffld-lfsr-period (The period of a register) {lean="none: the statement needs the order of x in F_2[x]/(f) and the period of a register, and the proof is left to a later pass"}
Let $f \in \mathbb{F}_2[x]$ have degree $n$ and $f(0) = 1$.

1. The class of $x$ is a unit in $\mathbb{F}_2[x]/(f)$, and the register started at the state $1$ returns to it for the first time after $e$ steps, where $e$ is the order of $x$.
2. If $f$ is irreducible, every nonzero state has period $e$, and $e$ divides $2^n - 1$.
3. The period is $2^n - 1$, and the register runs through all nonzero states, exactly when $f$ is irreducible and $x$ generates $\mathbb{F}_{2^n}^\times$.
:::

::: proof
1. Since $c_0 = 1$, $x(x^{n-1} + c_{n-1}x^{n-2} + \dots + c_1) = f - 1 \equiv 1$ in the quotient, so $x$ is a unit. The ring is finite, so $x$ has a finite order $e$. After $k$ steps the state $1$ becomes $x^k$, which is $1$ exactly when $e$ divides $k$.
2. If $f$ is irreducible, the quotient is the field $\mathbb{F}_{2^n}$. For $s \neq 0$, $x^ks = s$ exactly when $x^k = 1$, so the period of $s$ is $e$. The order $e$ divides $\lvert\mathbb{F}_{2^n}^\times\rvert = 2^n - 1$ by Lagrange's theorem.
3. The states form a set of $2^n$ elements, and $0$ stays $0$, so a period of $2^n - 1$ means that the orbit of 1 contains every nonzero state. Then every nonzero class is a power of $x$, so it is a unit, and the quotient is a field. So $f$ is irreducible and $x$ generates the group of units. The converse is part 2 with $e = 2^n - 1$.
:::

::: algorithm alg:ffld-lfsr (One step of a register)
1. $t \gets s_{n-1}$, the bit that leaves the register
2. for $i = 0, \dots, n - 1$: $s'_i \gets s_{i-1} - t\,f_i$, with $s_{-1} = 0$, where $f_i$ is the coefficient of $x^i$ in $f$
3. return $s'$
:::

```go file=examples/A5/gf/gf.go region=lfsr
top := s[n-1] // the cell that leaves the register
next := make([]int, n)
for i := range n {
    prev := 0
    if i > 0 {
        prev = s[i-1] // each cell moves up by one
    }
    next[i] = ((prev-top*f.Coeff(i))%p + p) % p // x^n = -(f_0 + ... ) feeds back
}
return next
```

The package works over any $\mathbb{F}_p$, so it subtracts $t f_i$, where $f_i$ is the coefficient of $x^i$ in $f$. Over $\mathbb{F}_2$ subtraction is addition, and $-f_i = c_i$.

::: example ex:ffld-lfsr-four (All registers of length four)
The feedback polynomials of degree 4 with $f(0) = 1$ are the eight polynomials $x^4 + ax^3 + bx^2 + cx + 1$. Their periods from the state 1 are the orders of $x$ (@fig:ffld-lfsr-period). Only $x^4 + x + 1$ and $x^4 + x^3 + 1$ reach the maximal period 15. The irreducible $x^4 + x^3 + x^2 + x + 1$ has period 5, since it divides $x^5 - 1$, as in @pit:ffld-generator-words. The others are reducible. For instance $x^4 + x^2 + 1 = (x^2 + x + 1)^2$ has period 6.
:::

::: figure fig:ffld-lfsr-period {fig=a5-ffld-lfsr-period width=0.95}
The period, the order of $x$ modulo $f$, for the eight feedback polynomials $f = x^4 + ax^3 + bx^2 + cx + 1$, with their factors over $\mathbb{F}_2$. The irreducible $x^4 + x + 1$ and $x^4 + x^3 + 1$ have period 15. The product $(x + 1)(x^3 + x^2 + 1)$ and the product $(x + 1)(x^3 + x + 1)$ have period 7. $(x^2 + x + 1)^2$ and $(x + 1)^2(x^2 + x + 1)$ have period 6. The irreducible $x^4 + x^3 + x^2 + x + 1$ has period 5, and $(x + 1)^4$ has period 4.
:::

A register of length 64 with a well chosen $f$ has period $2^{64} - 1$, and its output bits look random by many tests. Golomb's book [@golomb1967] studies these sequences. A register by itself is a poor cipher, since $2n$ output bits determine $f$ by linear algebra. But registers are cheap, and they appear in the checksums and scramblers of many protocols.

## The field of AES

The AES cipher, designed by Daemen and Rijmen [@daemen2002], works on bytes. A byte $b_7b_6\dots b_0$ stands for the class $b_7x^7 + \dots + b_1x + b_0$ in
$$ \mathbb{F}_{256} = \mathbb{F}_2[x]/(x^8 + x^4 + x^3 + x + 1) . $$
Addition of bytes is the bitwise XOR. To multiply by $x$, shift the byte left by one bit. If a bit falls off the top, add $x^4 + x^3 + x + 1$, the byte $\texttt{1B}$ in hexadecimal. A product $ab$ is then a sum of the shifts $x^ka$ over the bits $k$ of $b$ that are 1.

::: algorithm alg:ffld-arith (Multiplication of bytes in the field of AES)
1. $r \gets 0$
2. while $b \neq 0$:
3. | if the last bit of $b$ is 1: $r \gets r + a$
4. | $a \gets xa$, by a shift and, if a bit fell off, an XOR with $\texttt{1B}$
5. | $b \gets$ $b$ shifted right by one bit
6. return $r$
:::

```go file=examples/A5/gf/gf.go region=aesmul
for b != 0 {
    if b&1 == 1 {
        r ^= a // add a x^k when the bit k of b is 1
    }
    hi := a & 0x80
    a <<= 1 // a times x
    if hi != 0 {
        a ^= AESPoly & 0xFF // x^8 = x^4 + x^3 + x + 1
    }
    b >>= 1
}
```

The standard of AES gives the check $\texttt{57} \cdot \texttt{83} = \texttt{C1}$. The inverse of a nonzero byte is $a^{254}$, since $a^{255} = 1$ by @prop:ffld-roots-xq. For example $\texttt{53}^{-1} = \texttt{CA}$. The substitution step of AES takes this inverse and then applies an affine map over $\mathbb{F}_2$. The inverse is far from linear, and that is its purpose (@fig:ffld-aes).

::: figure fig:ffld-aes {fig=a5-ffld-aes width=0.65}
The inverse table of $\mathbb{F}_{256}$ as a 16 by 16 grid. The cell in row $h$ and column $l$ is shaded by the inverse of the byte with high half $h$ and low half $l$, in hexadecimal, and 0 is sent to 0. The outlined cell is $\texttt{53}$, with inverse $\texttt{CA}$. The shades show no pattern.
:::

The polynomial $x^8 + x^4 + x^3 + x + 1$ is irreducible, as Rabin's test confirms, but $x$ does not generate $\mathbb{F}_{256}^\times$: its order is 51. The element $x + 1$, the byte $\texttt{03}$, is a generator, and software often multiplies by tables of logarithms to the base $\texttt{03}$.

::: check chk:ffld-lfsr
1. Run the register of $x^4 + x + 1$ from $1000$ for five steps, and check that the state is $x^5 = x^2 + x$.
2. What is the period of the register of $x^3 + x + 1$? Of $x^3 + x^2 + x + 1$?
3. In the field of AES, compute $\texttt{02} \cdot \texttt{80}$ and $\texttt{03} \cdot \texttt{03}$.
:::
