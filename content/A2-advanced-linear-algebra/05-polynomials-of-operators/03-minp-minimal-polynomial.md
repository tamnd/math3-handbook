---
title: The minimal polynomial
---

The operators on $V$ form a vector space $\operatorname{End}(V)$ of dimension $n^2$: in a basis they are the $n \times n$ matrices. So the $n^2 + 1$ operators $I, T, T^2, \dots, T^{n^2}$ are linearly dependent. A dependence $a_0 I + a_1 T + \dots + a_{n^2} T^{n^2} = 0$ with some $a_i \neq 0$ is a nonzero polynomial $p$ with $p(T) = 0$. We say that $p$ kills $T$.

::: lemma lem:minp-killing (The polynomials that kill T)
Let $m$ be a monic polynomial of least degree among the nonzero polynomials that kill $T$. Then a polynomial $p$ kills $T$ exactly when $m$ divides $p$. In particular, $m$ is unique.
:::

::: proof
If $p = qm$, then $p(T) = q(T) m(T) = 0$. Conversely, let $p(T) = 0$ and divide: $p = qm + r$ with $\deg r < \deg m$. Then $r(T) = p(T) - q(T) m(T) = 0$, so $r$ kills $T$. By the choice of $m$, $r = 0$. If $m'$ is a second monic polynomial of the same degree that kills $T$, then $m \mid m'$, and two monic polynomials of the same degree with $m \mid m'$ are equal.
:::

::: lean lem:minp-killing
:::

::: definition def:minp-minimal-polynomial (Minimal polynomial)
The **minimal polynomial** $m_T$ of $T$ is the monic polynomial of least degree with $m_T(T) = 0$. The minimal polynomial $m_A$ of a square matrix $A$ is defined in the same way.
:::

::: lean def:minp-minimal-polynomial
:::

Similar matrices have the same minimal polynomial, because $p(S^{-1} A S) = S^{-1} p(A) S$. So $m_T$ is the minimal polynomial of the matrix of $T$ in any basis. The degree of $m_T$ is at least $1$, since $V \neq \{0\}$ and so $I \neq 0$.

::: theorem thm:minp-minimal-polynomial (The minimal polynomial)
Let $T$ be an operator on a finite-dimensional space $V \neq \{0\}$ over $F$.

1. The minimal polynomial $m_T$ exists, and a polynomial $p$ kills $T$ exactly when $m_T \mid p$.
2. A scalar $\lambda$ in $F$ is an eigenvalue of $T$ exactly when $m_T(\lambda) = 0$.
:::

::: proof
Part 1 is the dimension count above with @lem:minp-killing. For part 2, let $Tv = \lambda v$ with $v \neq 0$. By @prop:minp-eigen-poly, $0 = m_T(T) v = m_T(\lambda) v$, so $m_T(\lambda) = 0$. Conversely, let $m_T(\lambda) = 0$. By the factor theorem, $m_T = (x - \lambda) q$ with $\deg q < \deg m_T$. Then $q(T) \neq 0$, by the choice of $m_T$, so $w = q(T) v \neq 0$ for some $v$. And $(T - \lambda I) w = m_T(T) v = 0$, so $w$ is an eigenvector with eigenvalue $\lambda$.
:::

::: lean thm:minp-minimal-polynomial
:::

The theorem gives the eigenvalues without a determinant. The characteristic polynomial also has the eigenvalues as roots, and Section 5.4 shows that $m_T$ divides it. The two can differ in the exponents of their factors.

::: example ex:minp-small (Minimal polynomials of small matrices)
1. $m_I = x - 1$ and $m_0 = x$. More generally $m_{cI} = x - c$, and the scalar matrices are the matrices with a minimal polynomial of degree $1$.
2. $D = \operatorname{diag}(2, 2, 3)$ has $m_D = (x - 2)(x - 3)$. This product kills $D$, since it is $0$ on each $e_i$. No factor of degree $1$ kills $D$, since $D$ is not scalar. Its characteristic polynomial is $(x - 2)^2 (x - 3)$.
3. $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$ has the same characteristic polynomial as $D$, but $(A - 2I)(A - 3I) e_2 = (A - 3I) e_1 = -e_1 \neq 0$. So $m_A = (x - 2)^2 (x - 3)$. This proves again that $A$ and $D$ are not similar.
4. The rotation $R$ of $\mathbb{R}^2$ by a right angle has $R^2 = -I$. No polynomial of degree $1$ kills $R$, so $m_R = x^2 + 1$. It has no real root, and $R$ has no real eigenvalue.
5. The shift $N$ of @ex:minp-nilpotent-shift has $m_N = x^n$, since $x^n$ kills $N$ and its only monic divisors are the $x^k$.
:::

::: definition def:minp-nilpotent (Nilpotent operator)
An operator $N$ is a **nilpotent operator** when $N^k = 0$ for some $k \geq 1$.
:::

::: lean def:minp-nilpotent
:::

If $N^k = 0$, then $m_N$ divides $x^k$, so $m_N = x^j$ for some $j \leq k$. By part 2 of @thm:minp-minimal-polynomial, the only eigenvalue of $N$ is $0$. The next section shows that $j \leq n$, so $N^n = 0$ for each nilpotent $N$ on a space of dimension $n$. The shift and the derivative of @ex:minp-nilpotent-shift are nilpotent with $j = n$.

The possible minimal polynomials of $D = \operatorname{diag}(2, 2, 3)$ and of $A$ above are the monic divisors of $(x - 2)^2 (x - 3)$ that have both roots $2$ and $3$ (@fig:minp-divisor-lattice). Section 5.4 explains why $m_T$ is always among the divisors of $\chi_T$.

::: figure fig:minp-divisor-lattice {fig=a2-minp-divisor-lattice width=0.7}
The six monic divisors of $(x - 2)^2 (x - 3)$, each joined to the divisors one factor above it. The divisors that kill $D = \operatorname{diag}(2, 2, 3)$ are the multiples of $m_D = (x - 2)(x - 3)$, marked by rings. Each candidate for a minimal polynomial must have both roots $2$ and $3$.
:::

## The Krylov sequence

For a large matrix, a search through the powers $I, A, A^2, \dots$ in a space of dimension $n^2$ is slow. A single vector does the work in a space of dimension $n$. For $v$ in $V$, the vectors
$$ v, \; Tv, \; T^2 v, \; T^3 v, \; \dots $$
form the [Krylov sequence]{.idx} of $v$. Let $d$ be the first index with $T^d v$ in the span of $v, \dots, T^{d-1} v$. Chapter 4 showed that this span is the smallest invariant subspace that contains $v$ (@prop:inv-smallest-invariant). The dependence $T^d v = c_0 v + c_1 Tv + \dots + c_{d-1} T^{d-1} v$ gives a monic polynomial
$$ m_{T,v}(x) = x^d - c_{d-1} x^{d-1} - \dots - c_1 x - c_0 $$
with $m_{T,v}(T) v = 0$. The argument of @lem:minp-killing, with $v$ in place of all of $V$, shows that $m_{T,v}$ divides each polynomial $p$ with $p(T)v = 0$. We call $m_{T,v}$ the [minimal polynomial of the vector]{.idx} $v$. Since $m_T(T) v = 0$, $m_{T,v}$ divides $m_T$. @fig:minp-krylov shows a Krylov sequence in $\mathbb{R}^3$.

::: figure fig:minp-krylov {fig=a2-minp-krylov width=0.6}
The Krylov sequence of $v = (1, 1, 0)$ for $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. The vectors $v$, $Av = (3, 2, 0)$ and $A^2 v = (8, 4, 0)$ lie in the plane $z = 0$, and $A^2 v = 4Av - 4v$. So $m_{A,v} = (x - 2)^2$.
:::

::: proposition prop:minp-lcm (The minimal polynomial from vectors) {lean="none: Mathlib has the minimal polynomial and the least common multiple, but not the minimal polynomial as the least common multiple of the local minimal polynomials of a basis"}
If $v_1, \dots, v_n$ is a basis of $V$, then $m_T$ is the least common multiple of $m_{T,v_1}, \dots, m_{T,v_n}$: the monic polynomial of least degree that each of them divides.
:::

::: proof
Let $L$ be the least common multiple. Each $m_{T,v_i}$ divides $m_T$, so $L \mid m_T$. Conversely, $L(T) v_i = 0$ for each $i$, since $m_{T, v_i} \mid L$. An operator that is zero on a basis is zero, so $L(T) = 0$ and $m_T \mid L$. Both are monic, so $L = m_T$.
:::

The algorithm reduces each new vector of the sequence against the earlier ones, as in row reduction. Along with each reduced vector it keeps the polynomial that produced it from $v$. The first vector that reduces to $0$ gives the dependence, and its polynomial is $m_{T,v}$. The package `examples/A2/minpoly` runs it over $\mathbb{Q}$. With a step that multiplies by $A$ in the space of matrices, the same code walks through $I, A, A^2, \dots$ and returns $m_A$ directly.

::: algorithm alg:minp-krylov (Minimal polynomial of a vector)
1. set $w = v$, and start with an empty list of pairs (reduced vector, polynomial)
2. for $d = 0, 1, 2, \dots$
3. | reduce $w$ against the list, and $x^d$ by the same multiples of the stored polynomials, giving $r$ and $p$
4. | if $r = 0$, return $p$ divided by its leading coefficient
5. | add the pair $(r, p)$ to the list, and replace $w$ by $Tw$
:::

```go file=examples/A2/minpoly/minpoly.go region=krylov
w := v
for d := 0; ; d++ {
    xd := make([]int64, d+1)
    xd[d] = 1 // w = T^d v comes from the polynomial x^d
    r, p := e.reduce(append([]*big.Rat(nil), w...), poly.New(xd...))
    piv := -1
    for j := range r {
        if r[j].Sign() != 0 {
            piv = j
            break
        }
    }
    if piv < 0 { // T^d v depends on the earlier vectors: p(T) v = 0
        return poly.Monic(p)
    }
    e.vecs, e.polys, e.pivot = append(e.vecs, r), append(e.polys, p), append(e.pivot, piv)
    w = step(w)
}
```

::: example ex:minp-krylov (The Krylov sequence by hand)
Take $A$ of @ex:minp-small, part 3. For $e_1$: $Ae_1 = 2e_1$, so $m_{A,e_1} = x - 2$. For $e_2$: $Ae_2 = (1, 2, 0)$ is independent of $e_2$, and $A^2 e_2 = (4, 4, 0) = 4 Ae_2 - 4 e_2$. So $m_{A, e_2} = x^2 - 4x + 4 = (x - 2)^2$. For $e_3$: $m_{A, e_3} = x - 3$. The least common multiple is $(x - 2)^2 (x - 3)$, as found before.
:::

::: check chk:minp-minimal-polynomial
Find the minimal polynomial of the projection $P = \begin{bmatrix} 1 & -2 \\ 0 & 0 \end{bmatrix}$, and of the matrix $\operatorname{diag}(1, -1, 1)$.
:::
