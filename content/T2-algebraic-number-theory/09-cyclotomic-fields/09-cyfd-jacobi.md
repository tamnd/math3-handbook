---
title: Jacobi sums and a cubic curve
---

Fermat's equation $x^3 + y^3 = 1$ has only two rational points. Over a finite field $\mathbb{F}_p$ it has about $p$ points, and the difference from $p$ is an arithmetic number. In this section we find it with sums of roots of unity, and we use the ring $\mathbb{Z}[\omega]$ once more. In this section $p$ is the prime of the finite field, and the roots of unity in $\mathbb{Z}[\omega]$ have the order $3$.

## Characters and sums

A character of $\mathbb{F}_p^\times$ is a homomorphism $\chi$ from this group to $\mathbb{C}^\times$. Its values are roots of unity. The trivial character $\chi_0$ has all values $1$. We extend the characters to $0$ by $\chi_0(0) = 1$ and $\chi(0) = 0$ for $\chi \neq \chi_0$. For $\chi \neq \chi_0$ we have $\sum_t \chi(t) = 0$. The Gauss sum of $\chi \neq \chi_0$ is $g(\chi) = \sum_{t \in \mathbb{F}_p}\chi(t)\zeta_p^t$. In T1 it was defined for the Legendre symbol (T1, @def:rcp-gauss-sum).

::: definition def:cyfd-jacobi (Jacobi sum)
The **Jacobi sum** of two characters $\chi$ and $\psi$ of $\mathbb{F}_p^\times$ is
$$ J(\chi, \psi) = \sum_{t \in \mathbb{F}_p}\chi(t)\psi(1 - t) . $$ {#eq:cyfd-jacobi}
:::

::: lean def:cyfd-jacobi
:::

If the values of $\chi$ and $\psi$ are $n$-th roots of unity, then $J(\chi, \psi)$ is a cyclotomic integer in $\mathbb{Z}[\zeta_n]$. Its absolute value is known in all cases.

::: proposition prop:cyfd-jacobi (Values of Jacobi sums)
Let $\chi$ and $\psi$ be nontrivial characters of $\mathbb{F}_p^\times$.

(a) $J(\chi_0, \chi_0) = p$ and $J(\chi_0, \chi) = J(\chi, \chi_0) = 0$.

(b) $J(\chi, \bar\chi) = -\chi(-1)$.

(c) $g(\chi)g(\bar\chi) = \chi(-1)p$ and $\lvert g(\chi) \rvert = \sqrt p$.

(d) If $\chi\psi \neq \chi_0$, then $g(\chi)g(\psi) = J(\chi, \psi)\,g(\chi\psi)$ and $\lvert J(\chi, \psi) \rvert = \sqrt p$.
:::

::: lean prop:cyfd-jacobi
:::

@exr:cyfd-jacobi asks for the proof. All parts are changes of the order of summation. @fig:cyfd-jacobi shows part (d) for the characters of order $3$.

## Counting points

Let $p \equiv 1 \pmod 3$, and let $\chi$ be a character of order $3$. The number of $x \in \mathbb{F}_p$ with $x^3 = a$ is
$$ \chi_0(a) + \chi(a) + \bar\chi(a) . $$ {#eq:cyfd-cube-count}
For $a = 0$ this is $1$. For $a \neq 0$ it is $3$ or $0$. If $a$ is a cube, then all three terms are $1$, and there are three cube roots because $\mathbb{F}_p$ contains three cube roots of unity. If $a$ is not a cube, then $\chi(a)$ is $\omega$ or $\omega^2$, and the sum is $1 + \omega + \omega^2 = 0$.

::: theorem thm:cyfd-cubic-count (Points of a cubic curve) {lean="none: the count of the points modulo p through the form of 4p as A squared plus 27 times B squared is a long computation with cubic characters that Mathlib does not have"}
Let $p \equiv 1 \pmod 3$ be a prime. There are integers $A$ and $B$ with
$$ 4p = A^2 + 27B^2 \quad \text{and} \quad A \equiv 1 \pmod 3 . $$ {#eq:cyfd-four-p}
They determine $A$ and $\lvert B \rvert$ uniquely. The number of pairs $(x, y) \in \mathbb{F}_p^2$ with $x^3 + y^3 = 1$ is $p - 2 + A$.
:::

::: proof
*The count.* By @eq:cyfd-cube-count the number of points is
$$ \sum_{t \in \mathbb{F}_p}\bigl(\chi_0(t) + \chi(t) + \bar\chi(t)\bigr)\bigl(\chi_0(1 - t) + \chi(1 - t) + \bar\chi(1 - t)\bigr) . $$
This is a sum of nine Jacobi sums. By @prop:cyfd-jacobi the term $J(\chi_0, \chi_0)$ is $p$, and the four other terms with $\chi_0$ are $0$. We have $\chi(-1) = \chi((-1)^3) = \chi(-1)^3 = 1$, so $J(\chi, \bar\chi)$ and $J(\bar\chi, \chi)$ are $-1$. The last two terms $J = J(\chi, \chi)$ and $J(\bar\chi, \bar\chi) = \bar J$ remain. So the number of points is $p - 2 + J + \bar J$. We put $A = J + \bar J$.

*The congruence.* By @prop:cyfd-jacobi $g(\chi)^2 = J\,g(\bar\chi)$, and $g(\chi)g(\bar\chi) = p$. So $g(\chi)^3 = pJ$. Modulo $3$ in the ring of all algebraic integers the third power is additive, so
$$ g(\chi)^3 \equiv \sum_{t \neq 0}\chi(t)^3\zeta_p^{3t} = \sum_{t \neq 0}\zeta_p^{3t} = -1 \pmod 3 . $$
With $p \equiv 1 \pmod 3$ we get $J \equiv -1 \pmod 3$. So $\frac{J+1}{3}$ is an algebraic integer in $\mathbb{Q}(\omega)$, and it is in $\mathbb{Z}[\omega]$. Write $J = a + b\omega$ with integers $a$ and $b$. Then $a \equiv -1$ and $b \equiv 0 \pmod 3$. So $A = J + \bar J = 2a - b \equiv 1 \pmod 3$. Let $b = 3B$. From $\lvert J \rvert^2 = p$ we get
$$ 4p = 4(a^2 - ab + b^2) = (2a - b)^2 + 3b^2 = A^2 + 27B^2 . $$

*Uniqueness.* Let $4p = A^2 + 27B^2$. Then $A$ and $B$ have the same parity. So
$$ \pi = \frac{A + 3B\sqrt{-3}}{2} = \frac{A + 3B}{2} + 3B\omega $$
is in $\mathbb{Z}[\omega]$, and $\operatorname{N}(\pi) = p$. Modulo $3$ it is congruent to an integer, which is not $0$ because $3 \nmid p$. So $\pi \equiv \pm1 \pmod 3$. Let $\pi'$ come from a second solution $A', B'$ in the same way. Both numbers generate a prime over $p$, and there are only two such primes, $(\pi)$ and $(\bar\pi)$. We can change the sign of $B'$, so let $(\pi') = (\pi)$. Then $\pi' = u\pi$ with a unit $u$, and $u \equiv \pm1 \pmod 3$. By @lem:cyfd-unit-three $u = \pm1$, so $A' = \pm A$ and $B' = \pm B$. If $A \equiv A' \equiv 1 \pmod 3$, then $A' = A$.
:::

::: figure fig:cyfd-jacobi {fig=t2-cyfd-jacobi width=0.95}
The Jacobi sum $J(\chi, \chi)$ of a character of order $3$ for $p = 7$, $13$ and $19$, in the ring $\mathbb{Z}[\omega]$. It is on the circle of radius $\sqrt p$. The number $A$ is two times its real part.
:::

::: example ex:cyfd-counts (Five counts)
| $p$ | $7$ | $13$ | $19$ | $31$ | $37$ |
|---|---|---|---|---|---|
| $A$ | $1$ | $-5$ | $7$ | $4$ | $-11$ |
| $\lvert B \rvert$ | $1$ | $1$ | $1$ | $2$ | $1$ |
| points | $6$ | $6$ | $24$ | $33$ | $24$ |

For $p = 7$ the cubes are $0, 1, 6$. The sum of two of them is $1$ only as $0 + 1$ and $1 + 0$, and each way gives $3$ points. For $p = 13$ the number of points is again $6$, much smaller than $13$. We count the affine points, the pairs $(x, y)$. The projective curve $x^3 + y^3 = z^3$ has three more points with $z = 0$, so $p + 1 + A$ points.
:::

From $4p = A^2 + 27B^2$ we get $\lvert A \rvert < 2\sqrt p$. So the number of points differs from $p - 2$ by less than $2\sqrt p$ (@fig:cyfd-counts). For $p \equiv 2 \pmod 3$ every element has exactly one cube root, and the number of points is exactly $p$. For $p = 3$ the equation is $x + y = 1$, and there are $3$ points.

::: figure fig:cyfd-counts {fig=t2-cyfd-counts width=0.95}
The number of points of $x^3 + y^3 = 1$ minus $p - 2$, for the primes $p \equiv 1 \pmod 3$ below $200$. This number is $A$. The curves are $\pm2\sqrt p$.
:::

::: algorithm alg:cyfd-jacobi (Jacobi sums and points) {lean="none: the output of the algorithm rests on the count of points through a Jacobi sum, which Mathlib does not have"}
Input: a prime $p \equiv 1 \pmod 3$. Output: the integers $a, b$ with $J(\chi, \chi) = a + b\omega$ for the character with $\chi(h) = \omega$ at the smallest primitive root $h$. From them we get the number of points, $A$ and $B$.

```go file=examples/T2/cyclotomic/cyclotomic.go region=jacobi
// Jacobi returns a and b with J(chi, chi) = a + b*omega for a cubic character
// chi of F_p. The prime p must be 1 modulo 3.
func Jacobi(p int64) (a, b int64) {
    g := PrimitiveRoot(p)
    ind := make([]int64, p) // chi(x) = omega^ind[x]
    for k, x := int64(0), int64(1); k < p-1; k++ {
        ind[x] = k % 3
        x = x * g % p
    }
    var n [3]int64 // n[i] counts the t with chi(t)chi(1-t) = omega^i
    for t := int64(2); t < p; t++ {
        n[(ind[t]+ind[p+1-t])%3]++
    }
    return n[0] - n[2], n[1] - n[2] // omega^2 = -1 - omega
}

// CubicCount returns the number of points of x^3 + y^3 = 1 over F_p, and the
// integers A and B with 4p = A^2 + 27B^2 and A = 1 modulo 3.
func CubicCount(p int64) (points, A, B int64) {
    a, b := Jacobi(p)
    A, B = 2*a-b, b/3
    return p - 2 + A, A, B
}
```
:::

A direct count of all pairs needs $p^2$ steps, and this program needs about $p$.

## When is 2 a cube?

The count has a symmetry, and it answers a question from Chapter 4 (@sec:ramk-shapes).

::: corollary cor:cyfd-two-cube (The cubic character of $2$) {lean="none: the proof uses the count of points through a Jacobi sum, which Mathlib does not have"}
Let $p \equiv 1 \pmod 3$. Then $2$ is a cube modulo $p$ exactly when $p = c^2 + 27d^2$ with integers $c$ and $d$.
:::

::: proof
The map $(x, y) \mapsto (y, x)$ sends points to points. So the number of points has the parity of the number of fixed points, the $x$ with $2x^3 = 1$. This number is $3$ if $2$ is a cube and $0$ if not. So $2$ is a cube exactly when $p - 2 + A$ is odd, that is, when $A$ is even. Then $B$ is also even, and $p = (A/2)^2 + 27(B/2)^2$. Conversely, let $p = c^2 + 27d^2$. Then $4p = (2c)^2 + 27(2d)^2$, and by uniqueness $A = \pm2c$ is even.
:::

The first such primes are $31 = 2^2 + 27$, $43 = 4^2 + 27$, $109 = 1 + 27 \cdot 4$ and $127 = 10^2 + 27$. For example $4^3 = 64 \equiv 2 \pmod{31}$.

## The prime ideal of a Jacobi sum

The number $J = J(\chi, \chi)$ has the norm $p$, so $(J)$ is one of the two primes over $p$. Which one is it? The character decides. For a prime $\mathfrak{p}$ over $p$ the residue field $\mathbb{Z}[\omega]/\mathfrak{p}$ is $\mathbb{F}_p$, and $1, \omega, \omega^2$ are different in it. For $a \not\equiv 0$ the power $a^{(p-1)/3}$ is a cube root of $1$ in $\mathbb{F}_p$. So there is exactly one character with
$$ \chi(a) \equiv a^{(p-1)/3} \pmod{\mathfrak{p}} \quad \text{for all } a \in \mathbb{F}_p . $$ {#eq:cyfd-cubic-symbol}

::: proposition prop:cyfd-jacobi-prime (The factor for exponent 3) {lean="none: the factorization of the Jacobi sum in the Eisenstein integers needs the factorization of p there together with a cubic character, a long argument that Mathlib does not have"}
For the character of @eq:cyfd-cubic-symbol we have $(J(\chi, \chi)) = \mathfrak{p}$.
:::

::: proof
Let $m = \frac{p-1}{3}$. Then $J(\chi, \chi) \equiv \sum_{t \in \mathbb{F}_p}t^m(1 - t)^m \pmod{\mathfrak{p}}$. This is a sum of the values of a polynomial of degree $2m < p - 1$. For $0 \leq j < p - 1$ the sum $\sum_t t^j$ over $\mathbb{F}_p$ is $0$. For $j = 0$ it is $p$, and for $j > 0$ it is multiplied by $h^j \neq 1$ if we replace $t$ by $ht$ with a primitive root $h$. So $J(\chi, \chi) \in \mathfrak{p}$. The norm of the ideal $(J(\chi, \chi))$ is $p$, so it is $\mathfrak{p}$.
:::

So the Jacobi sum is a generator of $\mathfrak{p}$ that one gets from a formula. For larger $n$ let $\chi$ and $\psi$ be characters of order dividing $n$ such that $\chi$, $\psi$ and $\chi\psi$ are not trivial. Then the ideal $(J(\chi, \psi))$ in $\mathbb{Z}[\zeta_n]$ is a product of conjugates of $\mathfrak{p}$, in general of more than one. We state this without proof. It is a relation between ideal classes, and the next section says more about it.

::: check chk:cyfd-jacobi
1. Compute $J(\chi, \chi)$ for $p = 7$ and the character with $\chi(3) = \omega$, directly from the definition.
2. Find $A$ and $\lvert B \rvert$ for $p = 61$, and the number of points.
3. How many points has $x^3 + y^3 = 1$ over $\mathbb{F}_{11}$?
:::
