---
title: Factoring in practice
---

The tests so far answer one question: is $f$ irreducible? A computer algebra system must also find the factors when they exist. This section describes how it does so, first over $\mathbb{F}_p$ and then over $\mathbb{Z}$. We prove the main steps and sketch the rest.

## Over a finite field

The simplest method extends @alg:irrt-finite-field. Try the monic polynomials $g$ of degree $1, 2, \dots$ in turn, and divide $f$ by $g$ as often as possible. A factor found in this way is irreducible, since its own factors have smaller degree and were divided out earlier. The search stops when the degree of the rest is less than twice the current degree, and then the rest is irreducible. The function `FactorFp` of the package works in this way, and its tests check that the product of the factors gives back $f$ for many random polynomials over $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ and $\mathbb{F}_7$. For example,
$$ x^5 + x + 1 = (x^2 + x + 1)(x^3 + x^2 + 1) \quad \text{over } \mathbb{F}_2 . $$

The cost grows like $p^{n/2}$, which is too slow for large $p$ or $n$. Three better steps come from @prop:irrt-frobenius-product.

1. *Repeated factors.* By @lem:irrt-squarefree, a square factor of $f$ divides $\gcd(f, Df)$. So a nonconstant $\gcd(f, Df)$ is a proper factor of $f$, unless $Df = 0$. In the case $Df = 0$, only powers $x^{pk}$ occur in $f$, and $f = h^p$ for some $h$ by the Frobenius map. Either way the problem reduces to a squarefree polynomial.
2. *Distinct degrees.* For a squarefree $f$, the gcd of $f$ and $x^{p^d} - x$ is the product of the irreducible factors of $f$ whose degree divides $d$. Taking $d = 1, 2, 3, \dots$ in turn, and dividing out the factors found, sorts the factors by their degree. The power $x^{p^d}$ is computed modulo $f$ by repeated squaring, so its coefficients never get large.
3. *Equal degrees.* A product of several irreducible factors of the same degree needs one more step, for example the method of Berlekamp below.

The second step gives the test of Ben-Or that the function `IsIrreducible` of the package `fpoly` uses. A polynomial $f$ of degree $n$ over $\mathbb{F}_p$ is irreducible exactly when $\gcd(f, x^{p^d} - x) = 1$ for $d = 1, \dots, \lfloor n/2 \rfloor$. Indeed, a reducible $f$ has an irreducible factor of some degree $d \leq n/2$, and that factor divides $x^{p^d} - x$. Conversely, the irreducible factors of $x^{p^d} - x$ have degree at most $d < n$, so they do not divide an irreducible $f$ of degree $n$.

## Berlekamp's method

Berlekamp found in 1967 that linear algebra can split a squarefree polynomial [@berlekamp1967]. Let $f$ be monic and squarefree of degree $n$, with $r$ irreducible factors $g_1, \dots, g_r$. Let $A = \mathbb{F}_p[x]/(f)$, a vector space over $\mathbb{F}_p$ with basis $1, x, \dots, x^{n-1}$. The Frobenius map $\beta \mapsto \beta^p$ of $A$ is additive, and it fixes the elements of $\mathbb{F}_p$, so it is a linear map $Q$. Let $B$ be the kernel of $Q - I$, the set of the $\beta$ with $\beta^p = \beta$.

The Chinese remainder theorem of Chapter 7 shows that $A$ is isomorphic to the product of the fields $K_i = \mathbb{F}_p[x]/(g_i)$. In a field $K_i$, the solutions of $\beta^p = \beta$ are the roots of $x^p - x$. These are the $p$ elements of $\mathbb{F}_p$, by Fermat's little theorem, and there are no others, by @thm:pring-roots. So $B$ corresponds to the tuples $(c_1, \dots, c_r)$ with each $c_i$ in $\mathbb{F}_p$, and
$$ \dim B = r , $$
the number of irreducible factors of $f$. Gaussian elimination on the matrix of $Q - I$ computes $B$. If $\dim B = 1$, then $f$ is irreducible. Otherwise take $h$ in $B$ that is not a constant. Then $h \equiv c_i$ modulo $g_i$ for constants $c_i$ that are not all equal, and
$$ f = \prod_{c \in \mathbb{F}_p} \gcd(f, h - c) $$
splits $f$ into at least two nonconstant factors, since $\gcd(f, h - c)$ is the product of the $g_i$ with $c_i = c$.

::: example ex:irrt-berlekamp (A small case of Berlekamp's method)
Let $f = x^3 + x + 2$ over $\mathbb{F}_5$. Modulo $f$ we compute $x^5 \equiv 3x^2 + x + 2$ and $x^{10} \equiv 4x^2 + 2$. So $Q$ maps $1, x, x^2$ to $1$, $2 + x + 3x^2$ and $2 + 4x^2$. The kernel of $Q - I$ consists of the $a_0 + a_1 x + a_2 x^2$ with $a_1 + a_2 = 0$, so $\dim B = 2$, and $f$ has two irreducible factors. Take $h = x - x^2$. Then $\gcd(f, h - 3) = x + 1$ and $\gcd(f, h - 2) = x^2 - x + 2$, as in @ex:irrt-cubics-f5.
:::

The cost of Berlekamp's method grows like a power of $n$ times $p$. Later methods replace the factor $p$ by a power of $\log p$, using random elements of $B$. The details are in Knuth [@knuth1997] and in Lidl and Niederreiter [@lidl1997].

## Over the integers

A factor of $f$ over $\mathbb{Z}$ has bounded coefficients, so only finitely many candidates exist. The bound comes from the complex roots.

::: proposition prop:irrt-factor-bound (A bound on the coefficients of a factor)
Let $f = a_n x^n + \dots + a_0$ in $\mathbb{Z}[x]$ have degree $n \geq 1$, and put
$$ B = 1 + \max_{i < n} \frac{\lvert a_i \rvert}{\lvert a_n \rvert} . $$

1. Every complex root $z$ of $f$ has $\lvert z \rvert < B$.
2. If $g = b_k x^k + \dots + b_0$ in $\mathbb{Z}[x]$ divides $f$, then $\lvert b_j \rvert \leq \lvert b_k \rvert \binom{k}{j} B^{k - j}$ for every $j$, and $\lvert b_k \rvert \leq \lvert a_n \rvert$.
:::

::: proof
1. Let $M = \max_{i < n} \lvert a_i \rvert$. If $M = 0$, the only root is $0$, and $B = 1$. Let $M > 0$ and $\lvert z \rvert \geq B$. Then $\lvert z \rvert > 1$, and
$$ \Big\lvert \sum_{i < n} a_i z^i \Big\rvert \leq M \sum_{i < n} \lvert z \rvert^i = M \frac{\lvert z \rvert^n - 1}{\lvert z \rvert - 1} < \frac{M}{\lvert z \rvert - 1} \lvert z \rvert^n \leq \lvert a_n \rvert \lvert z \rvert^n , $$
since $\lvert z \rvert - 1 \geq B - 1 = M / \lvert a_n \rvert$. So $a_n z^n$ cannot cancel the other terms, and $f(z) \neq 0$.
2. The leading coefficient $b_k$ divides $a_n$, so $\lvert b_k \rvert \leq \lvert a_n \rvert$. By the fundamental theorem of algebra, $g = b_k (x - z_1) \cdots (x - z_k)$ over $\mathbb{C}$, and each $z_i$ is a root of $f$, so $\lvert z_i \rvert < B$. Multiplying out, $b_j = \pm b_k e_{k-j}$, where $e_m$ is the sum of the products of $m$ of the roots. It has $\binom{k}{m}$ terms, each of absolute value less than $B^m$. So $\lvert b_j \rvert \leq \lvert b_k \rvert \binom{k}{k-j} B^{k-j}$, and $\binom{k}{k-j} = \binom{k}{j}$.
:::

For $x^4 + 4$ we get $B = 5$, and a monic quadratic factor has $\lvert b_1 \rvert \leq 2 \cdot 5 = 10$ and $\lvert b_0 \rvert \leq 25$. The true factors $x^2 \pm 2x + 2$ are far inside these bounds. @fig:irrt-factor-bound shows a larger example. The bound is crude, and sharper ones are known [@knuth1997], but any finite bound makes the search finite.

::: figure fig:irrt-factor-bound {fig=a4-irrt-factor-bound width=0.9}
The bound of @prop:irrt-factor-bound for $f = x^6 + x^5 - 3x^4 + x^3 + x^2 - 9x + 3 = (x^3 - 3x + 1)(x^3 + x^2 + 3)$, where $B = 10$. Left: the complex roots of $f$ in the plane, all inside the circle of radius $B$. They lie inside the dashed circle of radius 1.9. Right: for a monic factor of degree 3, the bound $\binom{3}{j} 10^{3-j}$ on the coefficient of $x^j$, as tall columns on a logarithmic scale, beside the coefficients $1, 3, 0, 1$ of the factor $x^3 - 3x + 1$, as short columns.
:::

A search through all integer polynomials inside the bound is still far too slow. In 1969 Zassenhaus gave the plan that systems use today [@zassenhaus1969]:

1. make $f$ primitive and squarefree;
2. choose a prime $p$ that does not divide the leading coefficient, such that $\overline{f}$ is squarefree, and factor $\overline{f}$ over $\mathbb{F}_p$;
3. lift the factors modulo $p$ to factors modulo $p^k$, where $p^k$ is more than twice the bound of @prop:irrt-factor-bound; this step is Hensel's lemma, a form of Newton's method;
4. for each set of lifted factors, multiply them, take the coefficients modulo $p^k$ between $-p^k/2$ and $p^k/2$, and test by division whether the product is a factor of $f$ over $\mathbb{Z}$.

The choice $p^k > 2 \cdot \text{bound}$ in step 3 makes step 4 work. For a monic $f$, a monic factor over $\mathbb{Z}$ is congruent modulo $p^k$ to a product of lifted factors, and its coefficients are the unique representatives in the range. Step 4 is where $x^4 + 1$ costs time. Modulo every prime it has at least two factors, and the algorithm must try each subset before it concludes that only the full product, $f$ itself, divides $f$. For polynomials of large degree that factor into many pieces modulo every prime, the number of subsets grows exponentially. A method based on lattices, found in 1982, removes this growth.

::: check chk:irrt-factoring
1. Compute $\gcd(f, Df)$ for $f = x^3 + x^2 + x + 1$ over $\mathbb{F}_2$, and find the repeated factor.
2. Over $\mathbb{F}_3$, compute $\gcd(x^4 + 1, x^9 - x)$. What does it say about the factors of $x^4 + 1$?
3. Compute $B$ for $f = 2x^3 - 5x + 3$, and bound the coefficients of a factor $x + b_0$.
4. Why does step 4 of the plan of Zassenhaus need $p^k$ larger than twice the bound, and not only larger than the bound?
:::
