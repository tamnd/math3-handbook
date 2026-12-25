---
title: Fundamental units and the regulator
---

## Systems of fundamental units

Dirichlet's theorem gives a basis of $\Lambda_K$. In terms of units it says the following.

::: corollary cor:unth-fundamental (Fundamental units exist)
There are units $\varepsilon_1, \dots, \varepsilon_r$ of $K$ such that every unit $u$ of $K$ has exactly one form
$$ u = \zeta\,\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}, \qquad \zeta \in \mu_K, \quad k_1, \dots, k_r \in \mathbb{Z} . $$
Units $\varepsilon_1, \dots, \varepsilon_r$ have this property exactly when $\operatorname{Log}_K(\varepsilon_1), \dots, \operatorname{Log}_K(\varepsilon_r)$ generate $\Lambda_K$.
:::

::: lean cor:unth-fundamental
:::

The proof is @exr:unth-fundamental. Such units form a **system of fundamental units** of $K$. For $r = 1$ and a field with a real embedding there are exactly four choices, $\pm\varepsilon$ and $\pm\varepsilon^{-1}$. We take a fixed real embedding and call the one that is larger than $1$ *the* fundamental unit. It is the smallest unit larger than $1$. For $r \geq 2$ there are infinitely many systems: with $\varepsilon_1, \varepsilon_2$ also $\varepsilon_1\varepsilon_2^k, \varepsilon_2$ is a system.

So we look for a number that all systems share. For a lattice this is the volume of a cell (@prop:geon-bases). Here the lattice lies in $H$ and not in $\mathbb{R}^r$, so we leave out one coordinate. The next statement says that it does not matter which one.

::: proposition prop:unth-regulator (One number for all systems)
Let $r \geq 1$, let $\varepsilon_1, \dots, \varepsilon_r$ be units of $K$, and let $M$ be the $r \times (r + 1)$ matrix with the rows $\operatorname{Log}_K(\varepsilon_1), \dots, \operatorname{Log}_K(\varepsilon_r)$.

1. If we delete one column of $M$, the absolute value of the determinant of the remaining $r \times r$ matrix does not depend on the column.
2. For a system of fundamental units this number is positive, and it is the same for all systems.
3. It is $1/\sqrt{r+1}$ times the volume of the cell of $\operatorname{Log}_K(\varepsilon_1), \dots, \operatorname{Log}_K(\varepsilon_r)$ in the Euclidean space $H$.
:::

::: lean prop:unth-regulator
:::

The proof is @exr:unth-regulator. Part 1 uses only that the entries of each row add up to $0$. @fig:unth-regulator shows part 2.

::: definition def:unth-regulator (Regulator)
The **regulator of a number field** $K$, written $R_K$, is the number of part 2 of @prop:unth-regulator for a system of fundamental units. For $r = 0$ we put $R_K = 1$.
:::

::: lean def:unth-regulator
:::

::: figure fig:unth-regulator {fig=t2-unth-regulator width=0.72}
One unit lattice of rank $2$ in the plane of the first two coordinates, for the field of $a^3 + a^2 - 2a - 1 = 0$. The two cells belong to the systems $a, 1 + a$ and $a, a(1 + a)$. They have different shapes and the same area, which is the regulator $0.525\ldots$.
:::

The regulator measures how large the units are. For a real quadratic field it is $\log\varepsilon$, for example $0.881\ldots$ for $\mathbb{Q}(\sqrt2)$. It also measures subgroups. If $\eta_1, \dots, \eta_r$ are units and the determinant of their logarithms, with one column deleted, is $D \neq 0$, then these units and $\mu_K$ generate a subgroup of $\mathcal{O}_K^{\times}$ of the finite index
$$ [\mathcal{O}_K^{\times} : \mu_K\langle\eta_1, \dots, \eta_r\rangle] = \frac{\lvert D\rvert}{R_K} . $$ {#eq:unth-index}
@exr:unth-finite-index asks for the proof. So a lower bound for $R_K$ gives an upper bound for the index. This is the usual way to prove that units are fundamental.

::: algorithm alg:unth-regulator (The determinant of a system of units)
Input: a monic irreducible polynomial $f$ of $\mathbb{Z}[x]$ with a root $a$, and $r$ units of $\mathbb{Q}(a)$ as polynomials in $a$. Output: the absolute value of the determinant of @prop:unth-regulator as a floating point number. It is $R_K$ when the units are fundamental, and $0$ up to rounding when they are dependent.

```go file=examples/T2/units/units.go region=regulator
// Log returns the logarithmic embedding of the element u(a) of Q(a), where a
// is a root of f. The real embeddings come first.
func Log(f, u []int64) []float64 {
    var v []float64
    re, im := Roots(f)
    for _, x := range re {
        v = append(v, math.Log(cmplx.Abs(eval(u, complex(x, 0)))))
    }
    for _, z := range im {
        v = append(v, 2*math.Log(cmplx.Abs(eval(u, z))))
    }
    return v
}

// Regulator returns the absolute value of the determinant of the logarithms
// of r units, without the last coordinate. Here r is the unit rank.
func Regulator(f []int64, units ...[]int64) float64 {
    r, d := len(units), 1.0
    m := make([][]float64, r)
    for i, u := range units {
        m[i] = Log(f, u)
    }
    for c := range r { // elimination with the largest pivot
        p := c
        for i := c; i < r; i++ {
            if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
                p = i
            }
        }
        m[c], m[p] = m[p], m[c]
        if m[c][c] == 0 {
            return 0
        }
        d *= m[c][c]
        for i := c + 1; i < r; i++ {
            q := m[i][c] / m[c][c]
            for j := c; j < r; j++ {
                m[i][j] -= q * m[c][j]
            }
        }
    }
    return math.Abs(d)
}
```
:::

::: lean alg:unth-regulator
:::

The program leaves out the last embedding. It uses the roots $a_1, \dots, a_{r_1}$ of $f$ that are real, and then one root from each pair of complex ones.

## A cubic field with two fundamental units

::: example ex:unth-real-cubic (The field of discriminant 49)
Let $a$ be a root of $f = x^3 + x^2 - 2x - 1$ and $K = \mathbb{Q}(a)$. The roots are $a_1 = 1.246\ldots$, $a_2 = -0.445\ldots$ and $a_3 = -1.801\ldots$. The discriminant of $f$ is $49$, so $\mathcal{O}_K = \mathbb{Z}[a]$ or the index is $7$, and in the second case $d_K$ would be $1$, against @thm:geon-ramified-prime. So $d_K = 49$.

The units $a$ and $1 + a$ have the logarithms
$$ \begin{aligned} \operatorname{Log}_K(a) &= (0.220\ldots, -0.809\ldots, 0.588\ldots), \\ \operatorname{Log}_K(1 + a) &= (0.809\ldots, -0.588\ldots, -0.220\ldots) . \end{aligned} $$
The same numbers occur, and this is no accident. The number $a^2 - 2$ is again a root of $f$, so $\sigma(a) = a^2 - 2$ defines an automorphism $\sigma$ of $K$. It permutes the roots cyclically, $a_1 \mapsto a_2 \mapsto a_3 \mapsto a_1$. From $(1 + a)(a^2 - 2) = a^3 + a^2 - 2a - 2 = -1$ we get
$$ 1 + a = -1/\sigma(a), \qquad \operatorname{Log}_K(1 + a) = -\operatorname{Log}_K(\sigma(a)) . $$
The determinant with the third column deleted is $(0.220\ldots)(-0.588\ldots) + (0.809\ldots)^2 = 0.525\ldots$. This is $R_K$ if $a$ and $1 + a$ are fundamental.
:::

They are fundamental, and the symmetry gives a proof. The automorphism $\sigma$ permutes the three coordinates of $\operatorname{Log}_K$ in a cycle. On the plane $H$ this is a rotation $\rho$ by $120^\circ$. So the unit lattice has a threefold symmetry, and @fig:unth-lattice shows it.

::: figure fig:unth-lattice {fig=t2-unth-lattice width=0.72}
The unit lattice of the cubic field of discriminant $49$ in the plane $H$. A rotation by $120^\circ$ maps it to itself. The six shortest vectors belong to $\pm a$, $\pm(1 + a)$, $\pm a(1 + a)^{-1}$ and their inverses. The shaded cell has the area $\sqrt3R_K$ with $R_K = 0.525\ldots$.
:::

::: proposition prop:unth-real-cubic (The units $a$ and $1 + a$ are fundamental) {lean="none: the proof that the two units are fundamental needs the bound of Artin and explicit numerics, which Mathlib does not have"}
Every unit of the field $K$ of @ex:unth-real-cubic is $\pm a^k(1 + a)^l$ with $k, l \in \mathbb{Z}$. So $R_K = 0.525\ldots$.
:::

::: proof
Let $v$ be a shortest nonzero vector of $\Lambda_K$. The vectors $v$ and $\rho v$ generate a lattice $\Lambda' \subseteq \Lambda_K$ that divides $H$ into equilateral triangles of side $\lvert v\rvert$. Every point of $H$ has a distance of at most $\lvert v\rvert/\sqrt3 < \lvert v\rvert$ from a corner of its triangle. If a vector of $\Lambda_K$ were not in $\Lambda'$, its difference from such a corner would be a nonzero vector of $\Lambda_K$ shorter than $v$. So $\Lambda_K = \Lambda'$, and its cell has the area $\frac{\sqrt3}2\lvert v\rvert^2$.

Now let $w = \operatorname{Log}_K(a)$. The vectors $\operatorname{Log}_K(a)$ and $\operatorname{Log}_K(1 + a) = -\operatorname{Log}_K(\sigma(a))$ generate the lattice of $w$ and its rotation, with a cell of area $\frac{\sqrt3}2\lvert w\rvert^2$. By @prop:geon-index its index in $\Lambda_K$ is $m = \lvert w\rvert^2/\lvert v\rvert^2$. The logarithms above give $\lvert w\rvert^2 = 1.050\ldots$. Suppose that $m \geq 2$. Then $v = \operatorname{Log}_K(\eta)$ for a unit $\eta$ with $\lvert v\rvert^2 \leq 0.526$.

Since $v \neq 0$, $\eta$ is not $\pm1$. So $\eta$ is not rational, and it has degree $3$. The discriminant of $\mathbb{Z}[\eta]$ is a positive multiple of $d_K$ (@thm:nrmd-index), so it is at least $49$. We show that it is too small for this. Let $\eta_1, \eta_2, \eta_3$ be the conjugates and $l_i = \log\lvert\eta_i\rvert$. Two of the conjugates have the same sign, say $\eta_1$ and $\eta_2$. Then
$$ \lvert\eta_1 - \eta_2\rvert = 2e^{(l_1+l_2)/2}\Bigl\lvert\sinh\frac{l_1-l_2}2\Bigr\rvert, \qquad \lvert\eta_i - \eta_3\rvert \leq 2e^{(l_i+l_3)/2}\cosh\frac{l_i-l_3}2 \quad (i = 1, 2) . $$
The product of the three exponentials is $e^{l_1+l_2+l_3} = 1$. Moreover $(l_i - l_j)^2 \leq 2(l_i^2 + l_j^2) \leq 2\lvert v\rvert^2$, so $\frac12\lvert l_i - l_j\rvert \leq t$ with $t = \sqrt{0.526/2} = 0.512\ldots$. Hence
$$ 49 \leq \prod_{i<j}(\eta_i - \eta_j)^2 \leq 64\sinh^2t\,\cosh^4t = 30.4\ldots , $$
a contradiction. So $m = 1$, and $\operatorname{Log}_K(a)$, $\operatorname{Log}_K(1 + a)$ generate $\Lambda_K$. The rest is @cor:unth-fundamental, because $\mu_K = \{1, -1\}$.
:::

::: check chk:unth-regulator
1. Find the regulator of $\mathbb{Q}(\sqrt3)$, whose fundamental unit is $2 + \sqrt3$. What is the index of the group $\{\pm(7 + 4\sqrt3)^k\}$ in the units?
2. Let $\varepsilon_1, \varepsilon_2$ be fundamental units. For which integers $k, l$ is $\varepsilon_1^k\varepsilon_2, \varepsilon_1^l\varepsilon_2$ a system of fundamental units?
3. Compute the determinant of $\operatorname{Log}_K(a)$, $\operatorname{Log}_K(1 + a)$ in @ex:unth-real-cubic with the first column deleted.
:::
