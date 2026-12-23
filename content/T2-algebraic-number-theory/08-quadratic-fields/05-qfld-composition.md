---
title: Composition
---

Classes of ideals can be multiplied. By @thm:qfld-forms the classes of forms can be multiplied too. Can we do it with the six coefficients, without the ideals?

## The formula

For the ideals @eq:qfld-standard-ideal of two forms the product is again a multiple of such an ideal, by @prop:idfn-quadratic-ideals. We only have to find the numbers.

::: proposition prop:qfld-composition (Composition of forms) {lean="none: the composition of forms rests on the classes of binary quadratic forms, which Mathlib does not have"}
Let $[a_1, b_1, c_1]$ and $[a_2, b_2, c_2]$ be forms of the same fundamental discriminant $d$ with $a_1, a_2 > 0$, and let $\mathfrak{a}_1, \mathfrak{a}_2$ be their ideals @eq:qfld-standard-ideal. Let $e = \gcd\bigl(a_1, a_2, \frac{b_1 + b_2}{2}\bigr) = ua_1 + va_2 + w\frac{b_1 + b_2}{2}$ with $u, v, w \in \mathbb{Z}$. Then
$$ \mathfrak{a}_1\mathfrak{a}_2 = e\Bigl(\mathbb{Z}A + \mathbb{Z}\frac{B + \sqrt d}{2}\Bigr), \qquad A = \frac{a_1a_2}{e^2}, \quad B \equiv \frac1e\Bigl(ua_1b_2 + va_2b_1 + w\frac{b_1b_2 + d}{2}\Bigr) \pmod{2A} . $$ {#eq:qfld-composition}
So the product of the two classes is the class of $[A, B, (B^2 - d)/(4A)]$.
:::

The proof is @exr:qfld-composition. The operation on classes is called **composition of forms**. The classes of forms of discriminant $d$ with it are the **form class group**. By @thm:qfld-forms it is isomorphic to $\operatorname{Cl}^+(K)$. Its identity is the class of the principal form. The inverse of the class of $[a, b, c]$ is the class of $[a, -b, c]$.

The formula contains an old identity. Suppose that $e = 1$. The number $(B + \sqrt d)/2$ lies in $\mathfrak{a}_1\mathfrak{a}_2$, so it lies in $\mathfrak{a}_1$ and in $\mathfrak{a}_2$. Hence $B \equiv b_1 \pmod{2a_1}$ and $B \equiv b_2 \pmod{2a_2}$. So we can shift both forms to the same middle coefficient $B$. With $c = (B^2 - d)/(4a_1a_2)$ they become $[a_1, B, a_2c]$ and $[a_2, B, a_1c]$. The product of the two values is a value of $[a_1a_2, B, c]$:
$$ (a_1x_1^2 + Bx_1y_1 + a_2cy_1^2)(a_2x_2^2 + Bx_2y_2 + a_1cy_2^2) = a_1a_2X^2 + BXY + cY^2 , $$ {#eq:qfld-united}
where $X = x_1x_2 - cy_1y_2$ and $Y = a_1x_1y_2 + a_2x_2y_1 + By_1y_2$. For $a_1 = a_2 = 1$ and $B = 0$ it is the identity for the product of two numbers $x^2 + cy^2$.

::: algorithm alg:qfld-compose (Composition of two classes) {lean="none: the algorithm carries out the composition of binary quadratic forms, which Mathlib does not have"}
Input: two forms of the same fundamental discriminant, with positive first coefficients. Output: a form in the product of their classes, with positive first coefficient.

```go file=examples/T2/quadratic/quadratic.go region=compose
// Compose returns a form in the product of the classes of f and g, two forms
// of the same fundamental discriminant with positive first coefficients.
func Compose(f, g Form) Form {
    d, s := f.Disc(), (f.B+g.B)/2
    r, u, v := gcdext(f.A, g.A)
    e, t, w := gcdext(r, s) // e = tu a1 + tv a2 + w s
    a := f.A / e * (g.A / e)
    b := t*u*f.A*g.B + t*v*g.A*f.B + w*((f.B*g.B+d)/2)
    b = mod(b/e, 2*a)
    return Form{a, b, (b*b - d) / (4 * a)}
}
```
:::

The program computes $e$ with two calls of the extended Euclidean algorithm. For $d < 0$ one reduces the result with @alg:qfld-class-number, and the class group is a finite table.

## Three tables

::: example ex:qfld-group-23 (A group of order 3)
Let $d = -23$ and let $C$ be the class of $[2, 1, 3]$. For $C \cdot C$ we have $a_1 = a_2 = 2$ and $(b_1 + b_2)/2 = 1$, so $e = 1$ with $u = v = 0$, $w = 1$. Then $A = 4$ and $B \equiv (1 - 23)/2 = -11 \equiv 5 \pmod 8$. The form is $[4, 5, 3]$, and it reduces:
$$ [4, 5, 3] \sim [4, -3, 2] \sim [2, 3, 4] \sim [2, -1, 3] . $$
So $C^2 = C^{-1}$, and the group is cyclic of order $3$. In ideals this says that $\mathfrak{p}_2^3$ is principal, where $\mathfrak{p}_2 = \mathbb{Z}2 + \mathbb{Z}(1 + \sqrt{-23})/2$. Indeed $(3 + \sqrt{-23})/2$ and its conjugate have norm $8$. @fig:qfld-composition shows $C^2 = C^{-1}$ as an equality of shapes.
:::

::: figure fig:qfld-composition {fig=t2-qfld-composition width=0.95}
The product of the class of $\mathfrak{p}_2$ with itself, for $d = -23$. The left picture shows $\mathfrak{p}_2$ in the lattice of integers, the middle picture shows $\mathfrak{p}_2^2$, and the right picture shows $\mathfrak{p}_2'$. The cell of $\mathfrak{p}_2^2$ is the cell of $\mathfrak{p}_2'$, turned and stretched by the factor $\sqrt 2$.
:::

::: example ex:qfld-group-56 (A cyclic group of order 4)
For $d = -56$ the reduced forms are $[1, 0, 14]$, $[2, 0, 7]$ and $[3, \pm 2, 5]$. Let $C$ be the class of $[3, 2, 5]$. Now $e = \gcd(3, 3, 2) = 1 = 3 - 2$, so $u = 1$, $v = 0$, $w = -1$. We get $A = 9$ and $B \equiv 6 - (4 - 56)/2 = 32 \equiv 14 \pmod{18}$. The form $[9, 14, 7]$ reduces to $[2, 0, 7]$. This class has order $2$, since $[2, 0, 7]$ is its own opposite. So $C$ has order $4$, and the group is cyclic.
:::

::: example ex:qfld-group-84 (Four classes of order at most 2)
For $d = -84$ the reduced forms are $[1, 0, 21]$, $[2, 2, 11]$, $[3, 0, 7]$ and $[5, 4, 5]$. Each of them is equivalent to its opposite, by $b = 0$, $a = b$ or $a = c$. So every class has order at most $2$, and the group is $\mathbb{Z}/2 \times \mathbb{Z}/2$. There is only one possible table: the product of two different classes that are not the identity is the third one. So $[2, 2, 11] \cdot [3, 0, 7]$ is the class of $[5, 4, 5]$.
:::

The groups for $-56$ and $-84$ have the same order and different structure. The number of classes of order at most $2$ is $2$ in one case and $4$ in the other. We will see in @sec:qfld-genus that this number depends only on the number of primes that divide $d$.

::: check chk:qfld-composition
1. Compute the product of the classes of $[2, 1, 3]$ and $[2, -1, 3]$ with the formula. What is $e$?
2. The classes for $d = -47$ are those of $[1, 1, 12]$, $[2, \pm 1, 6]$ and $[3, \pm 1, 4]$. Compute the square of the class of $[2, 1, 6]$.
3. Use @eq:qfld-united to write $21 \cdot 6$ in the form $x^2 + 5y^2$ from $21 = 4^2 + 5 \cdot 1^2$ and $6 = 1^2 + 5 \cdot 1^2$.
:::
