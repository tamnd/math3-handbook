---
title: The discriminant of a polynomial
---

Most number fields are given by a polynomial. Let $f(x)$ be monic of degree $n$ with integer coefficients and irreducible over $\mathbb{Q}$, and let $a$ be a root of $f(x)$ and $K = \mathbb{Q}(a)$. Then $1, a, \dots, a^{n-1}$ is a basis of integers of $K$. Its discriminant can be read from $f(x)$, so the first step of every computation needs no field at all.

## The basis of powers

A5 defines the discriminant of a monic polynomial with the roots $a_1, \dots, a_n$ as the product of all $(a_i - a_j)^2$ with $i < j$ (A5, @def:cgal-discriminant). We write it $\operatorname{disc} f$. We also write $\operatorname{disc}\mathbb{Z}[a]$ for $\operatorname{disc}(1, a, \dots, a^{n-1})$, which @prop:nrmd-change permits.

::: proposition prop:nrmd-power-basis (Discriminant of a basis of powers)
Let $f(x)$ be the minimal polynomial of $a$, with integer coefficients and degree $n$. Then
$$ \operatorname{disc}(1, a, \dots, a^{n-1}) = \prod_{i < j} (a_i - a_j)^2 = \operatorname{disc} f = (-1)^{n(n-1)/2} \operatorname{N}\bigl(f'(a)\bigr) . $$ {#eq:nrmd-power-basis}
:::

::: proof
The embeddings are given by $\sigma_i(a) = a_i$ (@prop:nfld-embeddings). So the matrix of @prop:nrmd-square has the entry $a_i^{\,j-1}$ in row $i$ and column $j$. This is a Vandermonde matrix, with determinant $\prod_{i<j}(a_j - a_i)$, and its square is $\operatorname{disc} f$.

For the last equality, $f(x) = \prod_j (x - a_j)$ gives $f'(a_i) = \prod_{j \ne i}(a_i - a_j)$. By @eq:nrmd-absolute, $\operatorname{N}(f'(a)) = \prod_i f'(a_i)$ is the product of $a_i - a_j$ over all ordered pairs $i \neq j$. The two orders of one pair give $-(a_i - a_j)^2$, and there are $n(n-1)/2$ pairs.
:::

::: lean prop:nrmd-power-basis
:::

For $n = 2$ and $f(x) = x^2 + bx + c$ the discriminant is the known $b^2 - 4c$. For $n = 3$ and $x^3 + ax^2 + bx + c$, A5, @prop:cgal-cubic-formula, gives $a^2b^2 - 4b^3 - 4a^3c - 27c^2 + 18abc$.

::: example ex:nrmd-minus-23 (Differences of three roots)
Let $f(x) = x^3 - x - 1$. It is irreducible, since $1$ and $-1$ are not roots. In @fig:nrmd-roots the roots are about $1.3247$ and $-0.6624 \pm 0.5623i$. The two long differences have the length $2.0651$, and the difference of the two complex roots is $1.1246i$. The product of the squares is negative, because the square of $1.1246i$ is negative and the other two squares are complex conjugates. The numbers give about $-2.0651^4 \cdot 1.1246^2$, that is $-23.0$. The exact value follows from the formula for $x^3 + px + q$:
$$ -4p^3 - 27q^2 = -4 \cdot (-1) - 27 = -23 . $$
The norm gives the same number. For a root $a$, $a f'(a) = 3a^3 - a = 3(a + 1) - a = 2a + 3$, and $\operatorname{N}(a) = 1$. So $\operatorname{N}(f'(a)) = \operatorname{N}(2a + 3) = -8 f(-\tfrac32) = -8 \cdot (-\tfrac{23}{8}) = 23$, and the sign in @eq:nrmd-power-basis is $(-1)^3$.
:::

::: figure fig:nrmd-roots {fig=t2-nrmd-roots width=0.62}
The three roots of $x^3 - x - 1$ in the complex plane and the lengths of their differences. The product of the three lengths is $\sqrt{23}$, about $4.796$. The discriminant is $-23$.
:::

The last computation uses a fact that saves work. For rational $u$ and $v$ with $v \neq 0$,
$$ \operatorname{N}(u - va) = \prod_i (u - va_i) = v^n f(u/v) . $$ {#eq:nrmd-norm-linear}
So norms of linear expressions in $a$ are values of $f(x)$. The same method gives the discriminant of every trinomial of this shape.

::: proposition prop:nrmd-trinomial (Discriminant of a trinomial) {lean="none: Mathlib has no closed formula for the discriminant of a trinomial, and the proof through the norm of the derivative at a root is long"}
For $n \ge 2$,
$$ \operatorname{disc}(x^n + ax + b) = (-1)^{n(n-1)/2}\bigl( n^n b^{n-1} + (-1)^{n-1}(n-1)^{n-1}a^n \bigr) . $$ {#eq:nrmd-trinomial}
:::

@exr:nrmd-trinomial asks for a proof. In this formula $a$ and $b$ are the coefficients. For $n = 2$ it gives $a^2 - 4b$.

::: example ex:nrmd-2869 (A field of degree 5)
The polynomial $x^5 - x - 1$ is irreducible, because it is irreducible modulo 5. Indeed $x^5 - x - 1$ has no root modulo 5, since $c^5 - c = 0$ for all $c$, and A5, @prop:kumm-artin-schreier, applies. With $n = 5$ and $a = b = -1$ the sign is $(-1)^{10} = 1$, and
$$ \operatorname{disc}(x^5 - x - 1) = 5^5 - 4^4 = 3125 - 256 = 2869 = 19 \cdot 151 . $$
A computation with the traces would need a determinant of size 5.
:::

Both discriminants of this section, $-23$ and $2869$, are squarefree. In the next section this makes the two rings $\mathbb{Z}[a]$ equal to $\mathcal{O}_K$.

## The discriminant by a program

A program needs no roots and no approximation. The traces of products are integers, and the determinant of an integer matrix can be computed by an elimination in which every division is exact.

::: algorithm alg:nrmd-discriminant (Discriminant from the trace form)
Input: a field `K` of degree $n$, and a basis `w` of $K$ that consists of integers of $K$. Output: the integer $\operatorname{disc}(w_1, \dots, w_n)$.

```go file=examples/T2/disc/disc.go region=discriminant
m := make([][]*big.Int, len(w))
for i := range w {
    for j := range w {
        t := K.Trace(K.Mul(w[i], w[j])) // an integer
        m[i] = append(m[i], t.Num())
    }
}
return Det(m)
```
:::

::: lean alg:nrmd-discriminant
:::

The trace of an element $c_0 + c_1a + \dots + c_{n-1}a^{n-1}$ is $\sum_i c_i\operatorname{Tr}(a^i)$, so the program computes the $n$ traces of powers one time. The tests give $-23$, $2869$ and the other discriminants of this chapter.

::: check chk:nrmd-polynomial
1. Compute $\operatorname{disc}(x^3 - 10)$ from @eq:nrmd-trinomial.
2. Let $a$ be a root of $f(x) = x^3 - x - 1$. Find $\operatorname{N}(a - 2)$ and $\operatorname{N}(a + 1)$. Is $a + 1$ a unit?
3. Why do $\mathbb{Z}[a]$ and $\mathbb{Z}[a + 5]$ have the same discriminant?
:::
