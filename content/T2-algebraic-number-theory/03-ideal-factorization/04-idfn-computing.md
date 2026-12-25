---
title: Computing with ideals
---

Two lists of generators can give the same ideal, as $(3, 1 + \sqrt{-26}) = (3, 2 - \sqrt{-26})$ shows. A program needs one form for each ideal. A6 has this form for subgroups of $\mathbb{Z}^n$, and by @cor:nfld-ideal-rank an ideal is such a subgroup.

## One matrix for each ideal

Fix an integral basis $\omega_1, \dots, \omega_n$ of $K$ with $\omega_1 = 1$. Such a basis exists, because the group $\mathcal{O}_K/\mathbb{Z}$ has no element of finite order except $0$. We write the coordinates of an element in the order $\omega_n, \dots, \omega_1$, so the coordinate of $1$ comes last. A basis of a nonzero ideal $\mathfrak{a}$ then gives an $n \times n$ matrix of integers with rows for the basis elements. All bases of $\mathfrak{a}$ give matrices with the same row span. By A6, @thm:pidm-hermite, they have one common [[hermite-normal-form|Hermite normal form]].

::: definition def:idfn-hermite (Hermite normal form of an ideal) {lean="none: Mathlib has no Hermite normal form of integer matrices"}
The **Hermite normal form of an ideal** $\mathfrak{a} \neq 0$ for the integral basis $1 = \omega_1, \dots, \omega_n$ is the Hermite normal form of the matrix of a basis of $\mathfrak{a}$ in the coordinates $\omega_n, \dots, \omega_1$.
:::

It is an upper triangular matrix with a positive diagonal, and the entries above a diagonal entry $h$ are in $\{0, \dots, h - 1\}$. Two ideals are equal exactly when their matrices are. By @prop:idfn-norm-determinant the norm is the product of the diagonal. The last row belongs to a rational integer, the least positive integer in $\mathfrak{a}$. @fig:idfn-hermite shows an example of norm $9$.

::: figure fig:idfn-hermite {fig=t2-idfn-hermite width=0.8}
The ideal $(2 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$ with two bases. Left: $\gamma = 2 + \sqrt{-5}$ and $\gamma\sqrt{-5} = -5 + 2\sqrt{-5}$. Right: the basis $2 + \sqrt{-5}, 9$ of the Hermite normal form. Both cells have $9$ times the area of a cell of the ring.
:::

In a quadratic field we can list all these matrices. Let $\omega$ be $\sqrt d$ or $(1 + \sqrt d)/2$, so that $1, \omega$ is the integral basis of @ex:nfld-quadratic.

::: proposition prop:idfn-quadratic-ideals (Ideals of a quadratic field) {lean="none: the description of the ideals of a quadratic field by three integers needs the Hermite normal form and a norm computation, and Mathlib has neither"}
Let $K$ be a quadratic field with the integral basis $1, \omega$. The nonzero ideals of $\mathcal{O}_K$ are the groups
$$ c\,\bigl(\mathbb{Z}a + \mathbb{Z}(b + \omega)\bigr), \qquad a, c \geq 1, \quad 0 \leq b < a, \quad a \mid \operatorname{N}(b + \omega) , $$ {#eq:idfn-quadratic-ideal}
each for one triple $(a, b, c)$. The norm is $ac^2$.
:::

::: proof
Let $\omega^2 = t\omega - m$ with integers $t$ and $m$. Let the Hermite normal form of an ideal have the rows $c, b_1$ and $0, a_1$. Then $a_1\omega$ and $\omega(b_1 + c\omega) = (b_1 + ct)\omega - cm$ are in the ideal. The coefficients of $\omega$ in the ideal are the multiples of $c$. So $c \mid a_1$ and $c \mid b_1$, and the ideal has the shape @eq:idfn-quadratic-ideal with $a_1 = ca$, $b_1 = cb$ and $0 \leq b < a$. Now $\mathbb{Z}a + \mathbb{Z}(b + \omega)$ is an ideal too. It contains the product of $b + \omega$ and its conjugate, which is the integer $\operatorname{N}(b + \omega)$. Its integers are the multiples of $a$, so $a \mid \operatorname{N}(b + \omega)$.

Conversely assume the four conditions, and let $\delta = b + \omega$. The group $\mathbb{Z}a + \mathbb{Z}\delta$ contains $a\delta$ and $\delta^2 = \operatorname{Tr}(\delta)\delta - \operatorname{N}(\delta)$. So it is closed under multiplication by $\delta$, and by $\omega = \delta - b$. Hence it is an ideal. The matrix with the rows $c, cb$ and $0, ca$ is in Hermite normal form, so it determines the triple, and its determinant is $ac^2$.
:::

::: example ex:idfn-norm-six (Ideals of norm 2, 3 and 6)
In $\mathbb{Z}[\sqrt{-5}]$ the condition is $a \mid b^2 + 5$, and $ac^2 \in \{2, 3, 6\}$ forces $c = 1$. For $a = 2$ only $b = 1$ works, for $a = 3$ there are $b = 1, 2$, and for $a = 6$ there are $b = 1, 5$. So we get $\mathfrak{p}_2$ of norm $2$, $\mathfrak{p}_3$ and $\mathfrak{p}_3'$ of norm $3$, and two ideals of norm $6$. They are $\mathbb{Z}6 + \mathbb{Z}(1 + \sqrt{-5}) = (1 + \sqrt{-5})$ and $\mathbb{Z}6 + \mathbb{Z}(5 + \sqrt{-5}) = (1 - \sqrt{-5})$. As a group the ring has $12$ subgroups of index $6$ (A4, @prop:snf-sublattice-count), and only two of them are ideals. @fig:idfn-ideals shows $\mathfrak{p}_2$, $\mathfrak{p}_3$ and their product $(1 + \sqrt{-5})$.
:::

::: figure fig:idfn-ideals {fig=t2-idfn-ideals width=1.0}
Three ideals of $\mathbb{Z}[\sqrt{-5}]$ as sublattices, with the norms $2$, $3$ and $6$. The shaded cell belongs to the basis $b + \sqrt{-5}, a$. The third ideal is the product of the first two.
:::

## Sum, product, intersection, quotient

The other operations are row reductions. If $\mathfrak{a}$ and $\mathfrak{b}$ have bases $\alpha_i$ and $\beta_j$, then $\mathfrak{a} + \mathfrak{b}$ is spanned by all $\alpha_i$ and $\beta_j$, and $\mathfrak{a}\mathfrak{b}$ by the $n^2$ products $\alpha_i\beta_j$. A6, @alg:pidm-hermite, brings the matrix of these rows into Hermite normal form.

::: algorithm alg:idfn-ideal (Sum, product and norm of ideals) {lean="none: the algorithm works on Hermite normal forms of ideals, which Mathlib does not have"}
Input: nonzero ideals $\mathfrak{a}$ and $\mathfrak{b}$ of $\mathcal{O}_K$ in Hermite normal form. Output: $\mathfrak{a} + \mathfrak{b}$ and $\mathfrak{a}\mathfrak{b}$ in Hermite normal form, and $\operatorname{N}\mathfrak{a}$.

```go file=examples/T2/ideals/ideals.go region=arithmetic
// Sum returns a + b, the ideal that a and b generate.
func (r Ring) Sum(a, b Ideal) Ideal {
    return echelon(slices.Concat(clone(a), clone(b)), r.N())
}

// Prod returns the product ab. It is spanned by the products of basis elements.
func (r Ring) Prod(a, b Ideal) Ideal {
    var rows []Elem
    for _, x := range a {
        for _, y := range b {
            rows = append(rows, r.Mul(x, y))
        }
    }
    return echelon(rows, r.N())
}

// Norm returns the norm of a, the product of the diagonal entries.
func (a Ideal) Norm() int64 {
    m := int64(1)
    for i := range a {
        m *= a[i][i]
    }
    return m
}
```
:::

The program stores the coordinates in the order $\omega_1, \dots, \omega_n$, so its matrices are the ones above with the rows and the columns in reverse order. The products of basis elements use the multiplication of the ring, as in @alg:nfld-arithmetic.

For the intersection, write a row $(x, x)$ of length $2n$ for each basis element $x$ of $\mathfrak{a}$, and a row $(y, 0)$ for each basis element $y$ of $\mathfrak{b}$. In the span of these $2n$ rows, a vector $(0, z)$ has $z \in \mathfrak{a}$ from the second half, and $z \in \mathfrak{b}$ because the first half vanishes. Every $z \in \mathfrak{a} \cap \mathfrak{b}$ occurs. In the Hermite normal form the rows with first half $0$ are a basis of these vectors, so they give $\mathfrak{a} \cap \mathfrak{b}$. The same trick with the rows $(x\beta_j, x)$ for $x$ in the integral basis and $(y, 0)$ for $y$ in the basis of $\mathfrak{a}$ finds the $x$ with $x\beta_j \in \mathfrak{a}$. For all $j$ together this gives the quotient $(\mathfrak{a} : \mathfrak{b}) = \{x \in \mathcal{O}_K : x\mathfrak{b} \subseteq \mathfrak{a}\}$. It is $\mathfrak{a}\mathfrak{b}^{-1}$ when $\mathfrak{b}$ divides $\mathfrak{a}$. A test of the package compares these programs with the rules
$$ \operatorname{N}(\mathfrak{a}\mathfrak{b}) = \operatorname{N}\mathfrak{a}\operatorname{N}\mathfrak{b}, \qquad (\mathfrak{a} + \mathfrak{b})(\mathfrak{a} \cap \mathfrak{b}) = \mathfrak{a}\mathfrak{b}, \qquad (\mathfrak{a}\mathfrak{b} : \mathfrak{b}) = \mathfrak{a} $$
for random ideals of four rings.

## Two generators and prescribed residues

By A7, @prop:dede-two-generators, every nonzero ideal $\mathfrak{a}$ has two generators, and the first can be any nonzero element of $\mathfrak{a}$. A good choice is the least positive integer of $\mathfrak{a}$, which the matrix shows. In a quadratic field @eq:idfn-quadratic-ideal gives the second generator at once, $\mathfrak{a} = (ca, c(b + \omega))$.

The [[chinese-remainder-theorem|Chinese remainder theorem]] holds for ideals by A7, @prop:dede-crt. For different primes $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ of $K$ we can prescribe an element modulo a power of each $\mathfrak{p}_i$. To compute it for two coprime ideals, find $u \in \mathfrak{a}$ and $v \in \mathfrak{b}$ with $u + v = 1$. The reduction that finds $\mathfrak{a} + \mathfrak{b} = (1)$ gives them. Then $rv + su$ is congruent to $r$ modulo $\mathfrak{a}$ and to $s$ modulo $\mathfrak{b}$.

::: example ex:idfn-crt (Two residues at once)
Find $x \in \mathbb{Z}[\sqrt{-5}]$ with $x \equiv 1 \pmod{\mathfrak{p}_3}$ and $x \equiv 2 \pmod{\mathfrak{p}_3'}$. The number $u = 2 - \sqrt{-5} = 3 - (1 + \sqrt{-5})$ is in $\mathfrak{p}_3$, the number $v = -1 + \sqrt{-5}$ is in $\mathfrak{p}_3'$, and $u + v = 1$. So $x = 1 \cdot v + 2 \cdot u = 3 - \sqrt{-5}$ solves both. The other solutions differ from it by the elements of $\mathfrak{p}_3 \cap \mathfrak{p}_3' = (3)$, and the shortest one is $-\sqrt{-5}$.
:::

::: check chk:idfn-computing
1. Find the Hermite normal form of $(3)$ and of $\mathfrak{p}_7 = (7, 3 + \sqrt{-5})$ in $\mathbb{Z}[\sqrt{-5}]$.
2. List the ideals of norm $4$ in $\mathbb{Z}[\sqrt{-5}]$ with @prop:idfn-quadratic-ideals.
3. Let $\theta = \sqrt[3]{2}$. Find the Hermite normal form of the ideal $(\theta)$ of $\mathbb{Z}[\theta]$ for the basis $1, \theta, \theta^2$.
:::
