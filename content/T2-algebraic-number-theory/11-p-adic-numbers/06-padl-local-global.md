---
title: Local and global
---

## A conic at every place

If an equation over $\mathbb{Q}$ has a solution in $\mathbb{Q}$, then it has one in $\mathbb{R}$ and in every $\mathbb{Q}_p$, since these fields contain $\mathbb{Q}$. We call the solutions in the completions *local* and those in $\mathbb{Q}$ *global*. The local question is easier, since signs and congruences decide it. For conics the local answers together give the global one.

::: theorem thm:padl-ternary (Conics) {lean="none: the proof uses the theorem of Legendre on ternary quadratic equations, which Mathlib does not have"}
Let $a$, $b$, $c$ be nonzero rational numbers. The equation
$$ ax^2 + by^2 + cz^2 = 0 $$ {#eq:padl-conic}
has a solution in $\mathbb{Q}$, not all of $x, y, z$ zero, exactly when it has such a solution in $\mathbb{R}$ and in $\mathbb{Q}_p$ for every prime $p$.
:::

::: proof
One direction was shown above. Now suppose that there are nonzero solutions in $\mathbb{R}$ and in every $\mathbb{Q}_p$.

*Reduction.* The following steps change neither the local nor the global question.

- Multiply the equation by a common denominator. So $a, b, c$ are integers.
- If $d^2$ divides $a$, replace $a$ by $a/d^2$ and $x$ by $dx$. Do the same for $b$ and $c$. So $a, b, c$ are squarefree.
- If a prime $p$ divides $a$, $b$ and $c$, divide the equation by $p$.
- If $p$ divides $a$ and $b$ but not $c$, replace $z$ by $pz$ and divide by $p$. The new coefficients are $a/p$, $b/p$ and $pc$. They are squarefree, and $\lvert abc \rvert$ becomes smaller by the factor $p$. The same works for the other pairs.

After finitely many steps $a$, $b$, $c$ are squarefree and pairwise coprime integers.

*The conditions of Legendre.* The solution in $\mathbb{R}$ shows that $a$, $b$, $c$ do not all have the same sign. Let $p$ be a prime that divides $a$, and let $(x, y, z)$ be a nonzero solution in $\mathbb{Q}_p$. We multiply it by a power of $p$, so that $\max(\lvert x \rvert_p, \lvert y \rvert_p, \lvert z \rvert_p) = 1$. Then $by^2 + cz^2 \equiv 0 \pmod p$, and $p$ does not divide $bc$.

Suppose that $p$ divides $z$. Then it divides $y$, so $p^2$ divides $ax^2 = -by^2 - cz^2$. Since $a$ is squarefree, $p$ divides $x$, and the maximum is not $1$. So $z$ is a unit, and $-bc \equiv (by/z)^2 \pmod p$. Thus $-bc$ is a square modulo every prime factor of $\lvert a \rvert$. Because $a$ is squarefree, the Chinese remainder theorem shows that $-bc$ is a square modulo $\lvert a \rvert$. In the same way $-ca$ is a square modulo $\lvert b \rvert$, and $-ab$ is a square modulo $\lvert c \rvert$. By @thm:qfld-legendre there is a nonzero solution in integers.
:::

The proof uses the solutions in $\mathbb{R}$ and in $\mathbb{Q}_p$ for the primes $p$ that divide the reduced product $abc$. For $p = 2$ the condition is empty, because every integer is a square modulo $2$. So the test needs only $\mathbb{R}$ and the odd primes that divide $abc$.

::: algorithm alg:padl-legendre (The places where a conic has no point) {lean="none: the specification of the algorithm is the local criterion for conics, whose proof uses the theorem of Legendre that Mathlib does not have"}
Input: nonzero integers $a$, $b$, $c$, squarefree and pairwise coprime. Output: the odd primes $p$ for which @eq:padl-conic has only the zero solution in $\mathbb{Q}_p$, and $0$ if this holds in $\mathbb{R}$. The equation has a nonzero rational solution exactly when the list is empty.

```go file=examples/T2/padic/padic.go region=legendre
// Fails returns the places of Q where a x^2 + b y^2 + c z^2 = 0 has only the
// zero solution. The place 0 is the real field, and the place 2 is left out.
// The coefficients are nonzero, squarefree and pairwise coprime.
func Fails(a, b, c int64) []int64 {
    var bad []int64
    if (a > 0) == (b > 0) && (b > 0) == (c > 0) {
        bad = append(bad, 0)
    }
    for _, t := range [][2]int64{{a, -b * c}, {b, -c * a}, {c, -a * b}} {
        for _, p := range oddPrimes(t[0]) {
            if !isSquare(t[1], p) {
                bad = append(bad, p)
            }
        }
    }
    return bad
}
```
:::

The list is right. For $p$ dividing $a$ the proof shows that the condition is necessary. If $-bc$ is a square modulo $p$, then $x = 0$ and $y^2/z^2 = -c/b$ gives a solution by @prop:padl-squares. For an odd prime $p$ that does not divide $abc$ there is always a solution. Indeed $ax^2$ and $-c - by^2$ take $(p + 1)/2$ values modulo $p$ each, so they have a common value. This gives a solution modulo $p$ with $z = 1$ in which $x$ or $y$ is a unit, and @thm:padl-hensel lifts it.

For example $3x^2 + 5y^2 - 7z^2 = 0$ has the list $3, 7$. Modulo $3$ we need that $5 \cdot 7 = 35 \equiv 2$ is a square, modulo $5$ that $21 \equiv 1$ is one, and modulo $7$ that $-15 \equiv 6$ is one. Only the second holds. The equation $5x^2 + 7y^2 - 3z^2 = 0$ has the empty list and the solution $(1, 1, 2)$. A program confirms @thm:padl-ternary by a search for all coefficients with $\lvert a \rvert, \lvert b \rvert, \lvert c \rvert \leq 20$.

## The general principle

The idea that solutions at all places should give a global solution is the *local-global principle*, also called the *Hasse principle*. For quadratic forms it is true in any number of variables.

::: theorem thm:padl-hasse-minkowski (Hasse and Minkowski, stated) {lean="none: the theorem of Hasse and Minkowski needs the theory of quadratic forms over the p-adic numbers, which Mathlib does not have"}
Let $Q(x_1, \dots, x_n) = \sum_{i, j} a_{ij}x_ix_j$ with $a_{ij} = a_{ji} \in \mathbb{Q}$. The equation $Q(x_1, \dots, x_n) = 0$ has a nonzero solution in $\mathbb{Q}^n$ exactly when it has one in $\mathbb{R}^n$ and in $\mathbb{Q}_p^n$ for every prime $p$.
:::

This is the **Hasse-Minkowski theorem**. Every quadratic form over $\mathbb{Q}$ is a sum $\sum a_iX_i^2$ in suitable coordinates, so @thm:padl-ternary is the case $n = 3$, if no $a_i$ is $0$. If some $a_i$ is $0$, there is a solution everywhere. For $n = 2$ the theorem says that a rational number is a square if it is one at every place, and this follows from $\lvert x \rvert_p = p^{-v_p(x)}$ and the sign. For the proof with $n \geq 4$ see [@serre1973]. It uses Dirichlet's theorem on primes in progressions.

For other equations the principle can fail. First we take one variable.

::: example ex:padl-three-quadratics (A root at every place and none in $\mathbb{Q}$)
Let $f(x) = (x^2 - 13)(x^2 - 17)(x^2 - 221)$, where $221 = 13 \cdot 17$. It has a root in $\mathbb{R}$. Let $p$ be a prime other than $2, 13, 17$. The product of two numbers that are not squares modulo $p$ is a square modulo $p$, so one of $13, 17, 221$ is a square modulo $p$. By @prop:padl-squares it is a square in $\mathbb{Q}_p$. For $p = 2$ we have $17 \equiv 1 \pmod 8$. For $p = 13$ we have $17 \equiv 2^2$, and for $p = 17$ we have $13 \equiv 8^2$. So $f(x)$ has a root at every place. It has no root in $\mathbb{Q}$, because $13$, $17$ and $221$ are not squares.
:::

This polynomial is reducible. An example with a curve is due to Selmer. The equation $3x^3 + 4y^3 + 5z^3 = 0$ has a nonzero solution in $\mathbb{R}$ and in every $\mathbb{Q}_p$, but none in $\mathbb{Q}$ [@selmer1951]. We state this without proof.

::: check chk:padl-local-global
1. Reduce $6x^2 + 10y^2 - 15z^2 = 0$ to coefficients that are squarefree and pairwise coprime.
2. At which places does $x^2 + y^2 = 3z^2$ have only the zero solution?
:::
