---
title: Finding an integral basis
---

By @cor:nrmd-squarefree only the primes whose square divides the discriminant can divide the index. For each such prime there is a finite test. This section gives the test, a lemma that often makes it unnecessary, and the integral bases of two families of fields.

## The test at a prime

::: proposition prop:nrmd-test (Test at a prime) {lean="none: the test needs the ring of integers modulo the lattice as a finite abelian group, which Mathlib does not package"}
Let $w_1, \dots, w_n$ be a basis of $K$ that consists of integers of $K$, let $\Lambda$ be the subgroup that they span, and let $p$ be a prime. Then $p$ divides $[\mathcal{O}_K : \Lambda]$ exactly when one of the numbers
$$ z = \frac{c_1w_1 + \dots + c_nw_n}{p} , \qquad 0 \le c_i < p , \quad c_i \in \mathbb{Z} \text{ not all } 0 , $$ {#eq:nrmd-test}
is an integer of $K$.
:::

::: proof
Suppose that $p$ divides the order of the finite abelian group $\mathcal{O}_K/\Lambda$. Then the group has an element of order $p$. This is the class of some $x \in \mathcal{O}_K$ with $x \notin \Lambda$ and $px \in \Lambda$. Write $px = \sum_i a_iw_i$ with $a_i \in \mathbb{Z}$, and let $c_i$ be the remainder of $a_i$ modulo $p$. Then $z = \frac1p\sum_i c_iw_i$ differs from $x$ by an element of $\Lambda$. So $z$ is in $\mathcal{O}_K$, and it is not in $\Lambda$. In particular the $c_i$ are not all $0$.

Conversely, let $z$ as in @eq:nrmd-test be in $\mathcal{O}_K$. Its coordinates $c_i/p$ are not all in $\mathbb{Z}$, so $z \notin \Lambda$. But $pz \in \Lambda$, so the class of $z$ has order $p$, and $p$ divides the order of $\mathcal{O}_K/\Lambda$.
:::

If the test finds $z$, we can enlarge the lattice. Let $k$ be the last position with $c_k \neq 0$. Choose $u$ with $uc_k \equiv 1 \pmod p$. We multiply $z$ by $u$ and reduce the coefficients modulo $p$, so we may assume that $c_k = 1$. Then
$$ w_k = pz - c_1w_1 - \dots - c_{k-1}w_{k-1} . $$
So the lattice $\Lambda + \mathbb{Z}z$ has a basis in which $z$ replaces $w_k$. The matrix of this change has determinant $1/p$, so the discriminant is divided by $p^2$. This also reduces the work: it is enough to test the numbers $z$ with last nonzero coefficient $1$, and there are $1 + p + \dots + p^{n-1}$ of them.

::: algorithm alg:nrmd-basis (Integral basis) {lean="none: the algorithm rests on the test at a prime, which needs the ring of integers modulo a lattice as a finite abelian group that Mathlib does not package"}
Input: the powers $1, a, \dots, a^{n-1}$ of an integer $a$ of $K$ with $K = \mathbb{Q}(a)$ as the list `w`, their discriminant `d`, and the primes $p$ with $p^2 \mid d$. Output: an integral basis of $K$ and $d_K$. The function `missing` returns a number $z$ with $c_k = 1$ as above and the position $k$, or nothing.

```go file=examples/T2/disc/disc.go region=basis
for _, p := range primes {
    p2 := big.NewInt(p * p)
    for new(big.Int).Rem(d, p2).Sign() == 0 {
        z, k := K.missing(w, p) // z = (... + 1 w[k])/p
        if z == nil {
            break // p does not divide the index
        }
        w[k] = z
        d.Quo(d, p2)
    }
}
return w, d
```
:::

The program stops, because the integer $\lvert d\rvert$ becomes smaller at each replacement. When the loop leaves a prime $p$, this prime does not divide the index, by @prop:nrmd-test. Each later index divides this one. So at the end no prime of the list divides the index. A prime outside the list does not divide it either, since it did not divide the first index. So the index is $1$. The order of the primes has no influence on the lattice, because the result is always $\mathcal{O}_K$. To test if $z$ is an integer, the program computes the characteristic polynomial of $z$ from the traces of $z, z^2, \dots, z^n$ and looks at its coefficients.

::: example ex:nrmd-dedekind (Dedekind's cubic field)
Let $a$ be a root of $f(x) = x^3 - x^2 - 2x - 8$. The divisors of $8$ are not roots, so $f(x)$ is irreducible. The formula for a cubic gives
$$ \operatorname{disc} f = 4 + 32 - 32 - 1728 - 288 = -2012 = -2^2 \cdot 503 , $$
and $503$ is prime. So the index is $1$ or $2$. The test at $2$ has seven candidates, and one of them is $c = (a^2 + a)/2$. Using $a^3 = a^2 + 2a + 8$ we find
$$ c \cdot 1 = \tfrac12 a + \tfrac12 a^2 , \qquad c \cdot a = 4 + a + a^2 , \qquad c \cdot a^2 = 8 + 6a + 2a^2 . $$
The characteristic polynomial of this matrix is $x^3 - 3x^2 - 10x - 8$. So $c$ is an integer, the index of $a$ is $2$, and $d_K = -2012/4 = -503$. An integral basis is $1, a, c$.

The index of $c$ is $2$ as well. Chapter 4 proves that in this field every index is even, so no ring $\mathbb{Z}[b]$ is equal to $\mathcal{O}_K$.
:::

## Eisenstein polynomials

For a large prime the test is long, but the next lemma decides many cases without a computation.

::: lemma lem:nrmd-eisenstein (Eisenstein and the index)
Let $a$ be a root of a monic polynomial $f(x)$ with integer coefficients that is an [[eisenstein-criterion|Eisenstein polynomial]] at the prime $p$, and let $K = \mathbb{Q}(a)$. Then $p$ does not divide $[\mathcal{O}_K : \mathbb{Z}[a]]$.
:::

::: proof
Let $n$ be the degree of $f(x)$. It is irreducible (A4, @thm:irrt-eisenstein), so $n = [K : \mathbb{Q}]$. Suppose that $p$ divides the index. By @prop:nrmd-test there is an integer
$$ z = \frac{c_0 + c_1a + \dots + c_{n-1}a^{n-1}}{p} $$
of $K$ with $0 \le c_i < p$, not all $0$. Let $j$ be the least index with $c_j \neq 0$, and multiply $z$ by $a^{n-1-j}$:
$$ z a^{n-1-j} = \frac{c_ja^{n-1}}{p} + \frac{a^n}{p}\bigl(c_{j+1} + c_{j+2}a + \dots + c_{n-1}a^{n-2-j}\bigr) . $$
Since $p$ divides all coefficients of $f(x)$ except the first, the equation $f(a) = 0$ gives $a^n/p \in \mathbb{Z}[a]$. So $y = c_ja^{n-1}/p$ is in $\mathcal{O}_K$, and its norm is an integer. But $\operatorname{N}(a)$ is $f(0)$ up to sign, and $p$ divides $f(0)$ exactly once. So
$$ \operatorname{N}(y) = \frac{c_j^n \operatorname{N}(a)^{n-1}}{p^n} $$
has $p^{n-1}$ in the numerator and $p^n$ in the denominator, and $p$ does not divide $c_j$. This is not an integer, a contradiction.
:::

::: lean lem:nrmd-eisenstein
:::

The lemma is often used after a shift. For every integer $c$ we have $\mathbb{Z}[a] = \mathbb{Z}[a - c]$, and $a - c$ is a root of $f(x + c)$.

::: example ex:nrmd-cube-root-10 (The field of the cube root of 10, finished)
Let $\theta = \sqrt[3]{10}$. The polynomial $x^3 - 10$ is Eisenstein at $2$ and at $5$, so $2$ and $5$ do not divide the index of $\theta$. The discriminant is $-2700 = -2^2 \cdot 3^3 \cdot 5^2$, so the index is $1$ or $3$. The integer $b = (1 + \theta + \theta^2)/3$ shows that it is $3$. Hence $d_K = -2700/9 = -300$, and $1, \theta, b$ is an integral basis, because $b$ replaces $\theta^2$.

For $\theta = \sqrt[3]{2}$ the discriminant is $-108 = -2^2 \cdot 3^3$. The polynomial $x^3 - 2$ is Eisenstein at $2$. The shift $(x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6$ is Eisenstein at $3$. So $\mathcal{O}_K = \mathbb{Z}[\sqrt[3]{2}]$ and $d_K = -108$. This is the reason that the search of @sec:nrmd-opening did not give.
:::

::: example ex:nrmd-cyclotomic (The field of the p-th roots of unity)
Let $p$ be an odd prime, $\zeta = \zeta_p$ and $K = \mathbb{Q}(\zeta)$, of degree $p - 1$. The minimal polynomial of $\zeta$ is $\Phi_p(x) = x^{p-1} + \dots + x + 1$, and $\Phi_p(x + 1)$ is Eisenstein at $p$ (A4, @prop:irrt-cyclotomic-prime, by its proof). So $p$ does not divide the index of $\zeta$.

We compute the discriminant by @prop:nrmd-power-basis. The derivative of $(x - 1)\Phi_p(x) = x^p - 1$ at $\zeta$ is $(\zeta - 1)\Phi_p'(\zeta) = p\zeta^{p-1}$. By @eq:nrmd-norm-linear, $\operatorname{N}(1 - \zeta) = \Phi_p(1) = p$, and $\operatorname{N}(\zeta) = \Phi_p(0) = 1$. The degree $p - 1$ is even, so also $\operatorname{N}(\zeta - 1) = p$. Hence $\operatorname{N}(\Phi_p'(\zeta)) = p^{p-1}/p = p^{p-2}$. The sign is $(-1)^{(p-1)(p-2)/2} = (-1)^{(p-1)/2}$, because $p - 2$ is odd. So
$$ \operatorname{disc}\mathbb{Z}[\zeta_p] = (-1)^{(p-1)/2}\, p^{p-2} . $$ {#eq:nrmd-cyclotomic}
No other prime divides this number. So the index is $1$, *the ring of integers of $\mathbb{Q}(\zeta_p)$ is $\mathbb{Z}[\zeta_p]$*, and @eq:nrmd-cyclotomic is the discriminant of the field. For $p = 3$, $5$ and $7$ it is $-3$, $125$ and $-7^5 = -16807$. Chapter 9 proves the same for all $\mathbb{Q}(\zeta_n)$.
:::

## Pure cubic fields

A **pure cubic field** is a field $\mathbb{Q}(\sqrt[3]{m})$ with an integer $m$ that is not a cube. Cube factors of $m$ and its sign do not change the field, so let $m > 1$ be cube-free. Then $m = hk^2$ with coprime squarefree positive integers $h$ and $k$: the primes of $k$ are those that divide $m$ twice. Let $\theta = \sqrt[3]{m}$ and $\theta' = \theta^2/k$. Then $\theta'^3 = h^2k$, so $\theta'$ is an integer of the field too.

::: proposition prop:nrmd-pure-cubic (Integral bases of pure cubic fields) {lean="none: the integral bases of pure cubic fields need case work modulo 9 and the discriminant of x cubed minus m, which Mathlib does not have"}
Let $m = hk^2 > 1$ be cube-free as above, and $K = \mathbb{Q}(\theta)$ with $\theta = \sqrt[3]{m}$.

1. If $m \not\equiv 1, 8 \pmod 9$, then $1, \theta, \theta^2/k$ is an integral basis, and $d_K = -27h^2k^2$.
2. If $m \equiv \varepsilon \pmod 9$ with $\varepsilon = 1$ or $\varepsilon = -1$, then $1, \theta, (k + \varepsilon k\theta + \theta^2/k)/3$ is an integral basis, and $d_K = -3h^2k^2$.
:::

@exr:nrmd-pure-cubic asks for the proof. The primes that divide $hk$ are decided by the lemma, and $3$ by a shift. For $m = 10$ we have $h = 10$, $k = 1$ and $\varepsilon = 1$, which gives the basis $1, \theta, b$ and $d_K = -300$ again. For $m = 28 = 7 \cdot 2^2$ the index of $\theta$ is $6$: the basis is $1, \theta, (4 + 4\theta + \theta^2)/6$, and $d_K = -3 \cdot 14^2 = -588$.

In @fig:nrmd-pure-cubic each case has its own line. The points with squarefree $m$ are on the line of their case, and the points with $k > 1$ are below it. The fields for $m = hk^2$ and $m = h^2k$ are the same, since $\theta'$ generates $K$. For example, $\mathbb{Q}(\sqrt[3]{12}) = \mathbb{Q}(\sqrt[3]{18})$.

::: figure fig:nrmd-pure-cubic {fig=t2-nrmd-pure-cubic width=0.88}
The discriminant of $\mathbb{Q}(\sqrt[3]{m})$ for cube-free $m \le 50$. The height is $\sqrt{\lvert d_K\rvert/3}$, which is $3hk$ in case 1 and $hk$ in case 2. The two lines are $y = 3m$ and $y = m$.
:::

The discriminant does not determine the field. The fields $\mathbb{Q}(\sqrt[3]{6})$ and $\mathbb{Q}(\sqrt[3]{12})$ both have $hk = 6$ and the discriminant $-972$. They are not isomorphic. For $\theta = \sqrt[3]{6}$, an element $r + s\theta + t\theta^2$ with cube $12$ has trace $0$, so $r = 0$. The cube of $s\theta + t\theta^2$ is $6s^3 + 36t^3 + 18st(s\theta + t\theta^2)$. So $st = 0$, and then $12 = 6s^3$ or $12 = 36t^3$. Neither has a solution in $\mathbb{Q}$.

::: check chk:nrmd-finding
1. How many numbers must be tested for a field of degree 4 at $p = 3$, when the last nonzero coefficient is $1$?
2. Use one shift to show that $\mathbb{Z}[a] = \mathcal{O}_K$ for a root $a$ of $x^3 - 3x + 1$, which has the discriminant $81$.
3. Give an integral basis and the discriminant of $\mathbb{Q}(\sqrt[3]{17})$.
4. For which cube-free $m > 1$ is the index of $\sqrt[3]{m}$ equal to $1$?
:::
