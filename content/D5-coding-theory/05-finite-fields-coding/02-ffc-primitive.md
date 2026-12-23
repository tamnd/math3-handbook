---
title: Primitive polynomials and logarithms
---

In both fields of @ex:ffc-bytes the byte $\texttt{02}$ is the class of $x$. It has 255 powers in the field of QR codes, but only 51 in the field of AES.

## Primitive polynomials

::: definition def:ffc-primitive-polynomial (Primitive polynomial over a finite field)
A **primitive polynomial over a finite field** $\mathbb{F}_q$, of degree $m \ge 1$, is the minimal polynomial over $\mathbb{F}_q$ of a generator of the group $\mathbb{F}_{q^m}^\times$.
:::

::: lean def:ffc-primitive-polynomial
:::

Such a polynomial $f$ is monic and irreducible, and $f(0) \ne 0$. Its degree is $m$, since the powers of a generator $g$ fill $\mathbb{F}_{q^m}^\times$. The class of $x$ in $\mathbb{F}_q[x]/(f)$ is a [[multiplicative-generator|generator]], because $x \mapsto g$ gives an isomorphism with $\mathbb{F}_{q^m}$. (In A4, primitive means content 1, which is another notion.)

::: theorem thm:ffc-primitive-count (The number of primitive polynomials)
There are $\varphi(q^m - 1)/m$ primitive polynomials of degree $m$ over $\mathbb{F}_q$.
:::

::: proof
Let $g$ be a generator. By @eq:ffc-minpoly the roots of its minimal polynomial are its $m$ distinct conjugates $g^{q^i}$. Since $\gcd(q^i, q^m - 1) = 1$, each of them is a generator. So the $\varphi(q^m - 1)$ generators fall into classes of $m$ conjugates, one class for each primitive polynomial of degree $m$.
:::

::: lean thm:ffc-primitive-count
:::

For $q = 2$ and $m = 1$ the only primitive polynomial is $x + 1$. For bytes, $\varphi(255) = 2 \cdot 4 \cdot 16 = 128$, so 16 of the 30 irreducible polynomials of degree 8 over $\mathbb{F}_2$ are primitive (@fig:ffc-primitive).

::: figure fig:ffc-primitive {fig=d5-ffc-primitive width=1}
The numbers of irreducible (hollow) and of primitive polynomials (filled) of degree $m$ over $\mathbb{F}_2$, on a logarithmic scale. They agree for $m = 2, 3, 5, 7$, where $2^m - 1$ is prime. For $m = 11$ they are 186 and 176, since $2^{11} - 1 = 23 \cdot 89$.
:::

::: proposition prop:ffc-primitive-test (A test for primitive polynomials)
Let $f \in \mathbb{F}_q[x]$ be monic of degree $m \ge 1$, and let $N = q^m - 1$. Then $f$ is primitive exactly when

1. $x^N \equiv 1 \pmod f$, and
2. $x^{N/\ell} \not\equiv 1 \pmod f$ for every prime $\ell$ that divides $N$.
:::

::: proof
If $f$ is primitive, the class of $x$ in $\mathbb{F}_q[x]/(f)$ is a generator, of order $N$, and both conditions hold.

Conversely, let the conditions hold, and let $R = \mathbb{F}_q[x]/(f)$. The class of $x$ is a unit of $R$ whose order divides $N$ but divides no $N/\ell$. So the order is $N$, and $1, x, \dots, x^{N-1}$ are $N$ distinct units. Since $R$ has $q^m = N + 1$ elements, every nonzero element of $R$ is a unit. So $R$ is a field with $q^m$ elements, $f$ is irreducible, and $f$ is the minimal polynomial of the generator $x$.
:::

::: lean prop:ffc-primitive-test
:::

The test does not assume that $f$ is irreducible. It proves it. Condition 1 fails when $f(0) = 0$, because then $x$ is not a unit modulo $f$.

::: algorithm alg:ffc-primitive-test (Is a polynomial primitive?)
1. input: a monic $f \in \mathbb{F}_q[x]$ of degree $m \ge 1$, and the primes that divide $N = q^m - 1$
2. if $f(0) = 0$: return false
3. if $x^N \bmod f \ne 1$: return false
4. for each prime $\ell$ that divides $N$:
5. | if $x^{N/\ell} \bmod f = 1$: return false
6. return true
:::

Repeated squaring finds each power with at most $2 \log_2 N$ products modulo $f$.

::: example ex:ffc-aes-qr (Two polynomials for bytes)
Here $N = 255 = 3 \cdot 5 \cdot 17$, so the test looks at $x^{85}$, $x^{51}$ and $x^{15}$. Modulo $x^8 + x^4 + x^3 + x + 1$ the program finds $x^{51} = 1$. So this polynomial is not primitive, and $x$ has order 51, since $x^3$ and $x^{17}$ are not 1. The polynomial of QR codes passes the test, so it is primitive.
:::

## Tables of logarithms

Let $g$ be a generator of $\mathbb{F}_q^\times$. For $a \ne 0$ the [[discrete-logarithm-field|discrete logarithm]] $\operatorname{ind}_g(a)$ is the exponent $k$ with $g^k = a$ and $0 \le k < q - 1$ (@def:ffld-generator). Then $ab = g^{\operatorname{ind}_g(a) + \operatorname{ind}_g(b)}$ for nonzero $a$ and $b$. The element 0 has no logarithm, so it is a separate case.

::: algorithm alg:ffc-tables (Multiplication by tables)
1. input: a field with $q$ elements and a generator $g$
2. $a \leftarrow 1$
3. for $k = 0, \dots, q - 2$:
4. | $\mathrm{exp}[k] \leftarrow a$, $\mathrm{exp}[k + q - 1] \leftarrow a$, $\mathrm{log}[a] \leftarrow k$
5. | $a \leftarrow a g$
6. the product of $a$ and $b$ is $0$ if $a = 0$ or $b = 0$, and else $\mathrm{exp}[\mathrm{log}[a] + \mathrm{log}[b]]$
:::

::: lean alg:ffc-tables
:::

```go file=examples/D5/gf/gf.go region=tables
f.log[0] = -1 // 0 has no logarithm
a := 1
for k := range n {
    f.exp[k], f.exp[k+n] = a, a // twice, so that a sum of two logarithms needs no reduction
    f.log[a] = k
    a = f.slowMul(a, g)
}
```

The tables cost $q - 1$ slow products once. Then a product takes one addition of integers and three lookups.

## Sums of logarithms

If elements are stored by their logarithms, one more table gives sums.

::: definition def:ffc-zech (Zech logarithm)
Let $g$ be a generator of $\mathbb{F}_q^\times$, and let $i$ be a residue modulo $q - 1$ with $g^i \ne -1$. The **Zech logarithm** $Z(i)$ is the residue modulo $q - 1$ with $g^{Z(i)} = 1 + g^i$.
:::

::: lean def:ffc-zech
:::

Exactly one residue has no Zech logarithm. It is $(q - 1)/2$ for odd $q$, since $-1$ is the element of order 2. For even $q$ it is $0$, since $-1 = 1$. For $g^j \ne -g^i$ we get
$$ g^i + g^j = g^i (1 + g^{j-i}) = g^{i + Z(j - i)} . $$ {#eq:ffc-zech-sum}

::: example ex:ffc-zech (Zech logarithms of the field with eight elements)
Let $g^3 = g + 1$ in $\mathbb{F}_8$. Then $Z(1), \dots, Z(6)$ are $3, 6, 1, 5, 4, 2$. For instance $1 + g^2 = g^6$, so $Z(2) = 6$ and $Z(6) = 2$. By @eq:ffc-zech-sum, $g^2 + g^6 = g^{2 + Z(4)} = g^7 = 1$.
:::

## Shift registers with the longest period

A5 defined the register of a polynomial over $\mathbb{F}_2$. Over $\mathbb{F}_q$ the register of $f = x^m + f_{m-1} x^{m-1} + \dots + f_0$ has $m$ cells with elements of $\mathbb{F}_q$. As in @def:ffld-lfsr, a state $(s_0, \dots, s_{m-1})$ is the class of $s_0 + s_1 x + \dots + s_{m-1} x^{m-1}$ modulo $f$. One step multiplies it by $x$. So the new cell $0$ is $-f_0 s_{m-1}$, and the new cell $i \ge 1$ is $s_{i-1} - f_i s_{m-1}$. The period of a state is the least number of steps, at least 1, that brings it back. @fig:ffc-lfsr shows a register and its longest cycle.

::: theorem thm:ffc-lfsr-primitive (Registers with the longest period) {lean="none: needs the order of a polynomial as the period of every state of its register; the proof is long"}
Let $f \in \mathbb{F}_q[x]$ be monic of degree $m \ge 1$ with $f(0) \ne 0$. The following are equivalent:

1. $f$ is primitive;
2. every nonzero state of the register has period $q^m - 1$;
3. some nonzero state of the register has period $q^m - 1$.
:::

::: proof
Let $R = \mathbb{F}_q[x]/(f)$ and $N = q^m - 1$. If $f$ is primitive, then $R$ is a field and $x$ has order $N$. For $s \ne 0$ the equation $x^k s = s$ means $x^k = 1$, so the period is $N$. Part 2 implies part 3.

Let $s \ne 0$ have period $N$. Since $f(0) \ne 0$, the class of $x$ is a unit, so the states $x^k s$ are nonzero. For $0 \le k < N$ they are distinct. So they are all $N$ nonzero elements of $R$, and one of them is $1$. Hence $s$ is a unit, and $x^k s = s$ holds exactly when $x^k = 1$. So $x$ has order $N$, and $f$ is primitive by @prop:ffc-primitive-test.
:::

::: figure fig:ffc-lfsr {fig=d5-ffc-lfsr width=1}
The register of $x^4 + x + 1$ and the cycle of its 15 nonzero states, written $s_0 s_1 s_2 s_3$. The state after $k$ steps from $1000$ is $\alpha^k$.
:::

Read one cell at each step, or a fixed linear combination of the cells. Since $x^m = -f_{m-1} x^{m-1} - \dots - f_0$ in $R$, the sequence $u_0, u_1, \dots$ of the values satisfies
$$ u_{t+m} = -f_{m-1} u_{t+m-1} - \dots - f_1 u_{t+1} - f_0 u_t \qquad (t \ge 0) . $$ {#eq:ffc-recurrence}
So $f$ itself, and not its reversed form, belongs to the recurrence. Chapter 8 writes recurrences with the reversed polynomial $x^m f(1/x)$, and @exr:ffc-reciprocal compares the two.

::: check chk:ffc-primitive
1. How many primitive polynomials of degree 4 over $\mathbb{F}_2$ are there? Which irreducible polynomial of degree 4 is not primitive?
2. For which residue $i$ is $Z(i)$ undefined in $\mathbb{F}_9$?
3. The polynomial $x^2 + 1$ over $\mathbb{F}_2$ has $f(0) \ne 0$. What are the periods of its three nonzero states?
:::
