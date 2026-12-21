---
title: Real forms
---

Over $\mathbb{C}$, a nondegenerate symmetric form of a given dimension looks the same in a suitable basis. Over $\mathbb{R}$ it has a signature, and for the Killing form this is an invariant of the Lie algebra.

## The signature is an invariant

::: proposition prop:kill-iso (Isomorphisms preserve the Killing form)
Let $\varphi \colon L \to L'$ be an isomorphism of Lie algebras over a field $k$. Then $\kappa_{L'}(\varphi(x), \varphi(y)) = \kappa_L(x, y)$ for all $x, y \in L$. If $k = \mathbb{R}$, then $\kappa_L$ and $\kappa_{L'}$ have the same signature.
:::

::: proof
For $z \in L'$, $[\varphi(x), z] = \varphi([x, \varphi^{-1}(z)])$. So $\operatorname{ad} \varphi(x) = \varphi \operatorname{ad} x\, \varphi^{-1}$, and
$$ \operatorname{tr}(\operatorname{ad} \varphi(x) \operatorname{ad} \varphi(y)) = \operatorname{tr}(\varphi \operatorname{ad} x \operatorname{ad} y\, \varphi^{-1}) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) . $$
Let $k = \mathbb{R}$. A subspace $U$ of $L$ on which $\kappa_L(x, x) > 0$ for $x \neq 0$ goes to a subspace $\varphi(U)$ with the same property, and back by $\varphi^{-1}$. The same holds with $< 0$. By Sylvester's law (@thm:form-sylvester) the signature is the pair of the largest dimensions of such subspaces.
:::

We write the signature as the pair (number of positive squares, number of negative squares), as in A2 (@def:form-signature). For $\mathfrak{sl}_2(\mathbb{R})$, the vectors $h$, $e + f$ and $e - f$ are orthogonal for $\kappa$, with the values $8$, $8$ and $-8$. For $\mathfrak{so}_3$ we have $\kappa(u, u) = -2|u|^2$. So the signatures are $(2, 1)$ and $(0, 3)$ (@fig:kill-signature).

::: figure fig:kill-signature {fig=a9-kill-signature width=0.95}
The surfaces $\kappa(x, x) = -1$. Left: in $\mathfrak{so}_3$ with coordinates $u_1, u_2, u_3$ it is $2(u_1^2 + u_2^2 + u_3^2) = 1$, a sphere of radius $1/\sqrt2$. Right: in $\mathfrak{sl}_2(\mathbb{R})$, for $x = ph + q(e + f) + r(e - f)$, it is $8(r^2 - p^2 - q^2) = 1$, a hyperboloid with two sheets around the $r$ axis.
:::

::: corollary cor:kill-real-forms (Two real algebras with one complexification)
The real Lie algebras $\mathfrak{sl}_2(\mathbb{R})$ and $\mathfrak{so}_3$ are not isomorphic, but their complexifications are both isomorphic to $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: proof
The signatures $(2, 1)$ and $(0, 3)$ differ, so the algebras are not isomorphic by @prop:kill-iso. The basis $e$, $h$, $f$ of $\mathfrak{sl}_2(\mathbb{R})$ is a complex basis of its complexification, with the brackets of $\mathfrak{sl}_2(\mathbb{C})$. For $\mathfrak{so}_3$ the isomorphism is in the next example.
:::

::: example ex:kill-same-complexification (The complexification of so_3)
Let $e_1, e_2, e_3$ be the basis of $\mathfrak{so}_3$ with $[e_1, e_2] = e_3$, $[e_2, e_3] = e_1$, $[e_3, e_1] = e_2$. In the complexification put $h' = 2ie_3$, $e' = e_1 + ie_2$ and $f' = -e_1 + ie_2$. They form a complex basis, and
$$ \begin{aligned} [h', e'] &= 2i[e_3, e_1] - 2[e_3, e_2] = 2ie_2 + 2e_1 = 2e', \\ [h', f'] &= -2i[e_3, e_1] - 2[e_3, e_2] = -2ie_2 + 2e_1 = -2f', \\ [e', f'] &= i[e_1, e_2] - i[e_2, e_1] = 2ie_3 = h' . \end{aligned} $$
So $e \mapsto e'$, $h \mapsto h'$, $f \mapsto f'$ is an isomorphism from $\mathfrak{sl}_2(\mathbb{C})$. The Killing form agrees: $\kappa(h', h') = (2i)^2 \cdot (-2) = 8$. The factor $i$ turned a negative square into a positive one, and this is why the signature is lost over $\mathbb{C}$.
:::

## Computing the signature

The symmetric elimination of A2 (@alg:form-inertia) finds the signature with rational arithmetic only. We state it with orthogonal spaces.

::: algorithm alg:kill-signature (The signature of a symmetric form)
Input: the symmetric matrix over $\mathbb{Q}$ of a form in a basis $x_1, \dots, x_d$. Output: the numbers of positive, negative and zero diagonal entries in an orthogonal basis.

1. Look for a basis vector $x_p$ with $(x_p, x_p) \neq 0$. If there is none, look for $i < j$ with $(x_i, x_j) \neq 0$, replace $x_i$ by $x_i + x_j$ and take $p = i$. Now $(x_i, x_i)$ is twice the old $(x_i, x_j)$. If there is no such pair, the form on the vectors that are left is $0$. Then count them as zeros and stop.
2. Count the sign of $(x_p, x_p)$.
3. Replace each other $x_i$ by $x_i - \frac{(x_i, x_p)}{(x_p, x_p)} x_p$, which is orthogonal to $x_p$, and drop $x_p$. Go to step 1 with the vectors that are left.
:::

The counts do not depend on the choices, by @thm:form-sylvester. The program keeps only the matrix `a` of the form.

```go file=examples/A9/killing/killing.go region=signature
for len(a) > 0 {
    p := pivot(a) // the first p with a[p][p] != 0, or -1
    if p < 0 {
        i, j := entry(a) // the first i < j with a[i][j] != 0, or -1, -1
        if i < 0 {
            break // the form that is left is 0
        }
        addVector(a, i, j) // x_i becomes x_i + x_j, and a[i][i] becomes 2 a[i][j]
        p = i
    }
    if a[p][p].Sign() > 0 {
        plus++
    } else {
        minus++
    }
    a = split(a, p) // the form on the orthogonal space of x_p
}
return plus, minus, len(a)
```

::: example ex:kill-signature-run (The run on sl_2)
In the basis $e$, $h$, $f$ the first pivot is $x_2 = h$ with the value $8$. It is orthogonal to $e$ and $f$, so what is left is the matrix with rows $(0, 4)$ and $(4, 0)$. It has zero diagonal, so $e$ becomes $e + f$, with the value $8$. Then $f$ becomes $f - \frac{4}{8}(e + f) = \frac12(f - e)$, with the value $\frac14 \cdot (-8) = -2$. The signs are $+, +, -$.
:::

The Go package gives the table below. The last row takes the complex algebra $\mathfrak{sl}_2(\mathbb{C})$ as a real algebra of dimension $6$, with the basis $e, h, f, ie, ih, if$.

| Real Lie algebra | dimension | signature of $\kappa$ |
| --- | --- | --- |
| $\mathfrak{so}_3$ | $3$ | $(0, 3)$ |
| $\mathfrak{sl}_2(\mathbb{R})$ | $3$ | $(2, 1)$ |
| $\mathfrak{so}_4$ | $6$ | $(0, 6)$ |
| $\mathfrak{sl}_3(\mathbb{R})$ | $8$ | $(5, 3)$ |
| $\mathfrak{so}_5$ | $10$ | $(0, 10)$ |
| $\mathfrak{sl}_2(\mathbb{C})$ over $\mathbb{R}$ | $6$ | $(3, 3)$ |

## Negative definite Killing forms

For $n \ge 3$, the form $\kappa(x, x) = (n - 2)\operatorname{tr}(x^2) = -(n - 2)\sum_{i,j} x_{ij}^2$ on $\mathfrak{so}_n$ over $\mathbb{R}$ is negative definite, as the table shows for $n = 3, 4, 5$. Let $L$ be any real Lie algebra whose Killing form is negative definite. Then $L$ is semisimple, or $0$, and $-\kappa$ is an inner product on $L$. By @eq:kill-skew each $\operatorname{ad} x$ is a skew-symmetric matrix in an orthonormal basis for $-\kappa$. So $\operatorname{ad} x$ is diagonalizable over $\mathbb{C}$ with imaginary eigenvalues. For $x \neq 0$ it is never nilpotent, since $\operatorname{tr}((\operatorname{ad} x)^2) = \kappa(x, x) < 0$. In $\mathfrak{sl}_2(\mathbb{R})$ the element $e$ has a nilpotent $\operatorname{ad} e$, which is a second reason why it is not $\mathfrak{so}_3$.

A real Lie algebra $L$ is called a real form of a complex Lie algebra $M$ when $L_{\mathbb{C}} \cong M$. So $\mathfrak{sl}_2(\mathbb{C})$ has the real forms $\mathfrak{sl}_2(\mathbb{R})$ and $\mathfrak{so}_3$, and $\mathfrak{so}_4$ is a real form of $\mathfrak{sl}_2(\mathbb{C}) \times \mathfrak{sl}_2(\mathbb{C})$. Cartan classified the real forms of all simple complex Lie algebras. This book does not use his classification. From Chapter 5 on we work over $\mathbb{C}$.

::: check chk:kill-real-forms
1. Find the signature of $\kappa$ on $\mathfrak{so}_3 \times \mathfrak{sl}_2(\mathbb{R})$.
2. Is $\mathfrak{sl}_2(\mathbb{C})$ over $\mathbb{R}$ isomorphic to $\mathfrak{so}_4$? Is it isomorphic to $\mathfrak{sl}_2(\mathbb{R}) \times \mathfrak{sl}_2(\mathbb{R})$?
3. The real algebra $\mathfrak{b}_2$ has the matrix of @ex:kill-b2. Which signature does @alg:kill-signature return?
:::
