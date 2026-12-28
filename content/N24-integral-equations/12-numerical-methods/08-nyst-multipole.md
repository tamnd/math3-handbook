---
title: The fast multipole method
---

A curve with $N$ nodes gives a matrix with $N^2$ numbers. Each product with a vector takes $N^2$ multiplications, and an elimination takes about $\frac{2N^3}{3}$ operations. For $N = 10^5$ the matrix needs 80 gigabytes. But its entries are values of one simple function, the logarithm of a distance or a derivative of it. We now compute the products to a prescribed accuracy, and we never form the matrix. The operations grow only in proportion to $N$.

The task is this. Let $z_1, \dots, z_N$ be points of the plane, written as complex numbers, with charges $q_1, \dots, q_N$. We want the $N$ sums
$$ V_i = \sum_{j \ne i} q_j \log |z_i - z_j| , \qquad 1 \le i \le N . $$ {#eq:nyst-sums}
For real charges $V_i$ is the real part of $\sum_j q_j \log(z_i - z_j)$. The complex logarithm has many values, and they differ by multiples of $2\pi i$. We say in each formula which one we take. This changes the sum by $2\pi i$ times a real number, and the real part stays the same.

## A cloud of charges from far away

::: theorem thm:nyst-multipole (Multipole expansion) {lean="none: the library has no fast summation of potentials"}
Let the charges $q_j \in \mathbb{C}$ lie at points with $|z_j| \le R$, let $A = \sum_j |q_j|$, and put
$$ Q = \sum_j q_j , \qquad a_k = -\frac1k \sum_j q_j z_j^k \quad (k \ge 1) . $$ {#eq:nyst-multipole-coefficients}
Let $c > 1$ and $|z| \ge cR$. For a fixed value of $\log z$ let $\log(z - z_j)$ be the value $\log z + \operatorname{Log} \big( 1 - \frac{z_j}{z} \big)$ with the principal logarithm. Then for each $p \ge 0$
$$ \Big| \sum_j q_j \log(z - z_j) - Q \log z - \sum_{k=1}^p \frac{a_k}{z^k} \Big| \le \frac{A}{(p + 1)(c - 1)} \, c^{-p} . $$ {#eq:nyst-multipole-error}
:::

::: proof
For $|w| < 1$ we have $\operatorname{Log}(1 - w) = -\sum_{k \ge 1} \frac{w^k}{k}$. We use this for $w = \frac{z_j}{z}$, where $|w| \le \frac1c$. The sum over $j$ is $Q \log z + \sum_{k \ge 1} a_k z^{-k}$. The rest after $p$ terms is at most
$$ \sum_{k > p} \frac{A c^{-k}}{k} \le \frac{A}{p + 1} \cdot \frac{c^{-p-1}}{1 - \frac1c} = \frac{A \, c^{-p}}{(p + 1)(c - 1)} . $$
:::

This is a **multipole expansion**. The term $Q \log z$ is the potential of the whole charge at the center, $\frac{a_1}{z}$ is the potential of a dipole, and the next terms belong to finer details of the cloud. Each further term divides the bound by $c$, and the number of charges does not occur. So $p + 1$ numbers replace the cloud, for all points outside the disc of radius $cR$ at once. The coefficients take $Np$ multiplications.

::: example ex:nyst-charges (One hundred charges)
A random number generator gives 100 points in the unit disc and charges between $-1$ and 1. Here $A = 48.86$ and $Q = -2.67$. The table has the largest error of the real part at 360 points of the circle $|z| = 2$, and the bound of @thm:nyst-multipole with $c = 2$.

| $p$ | 2 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- |
| largest error | $.19$ | $4.3 \cdot 10^{-3}$ | $1.4 \cdot 10^{-4}$ | $5.1 \cdot 10^{-8}$ |
| bound | $4.1$ | $.25$ | $4.3 \cdot 10^{-3}$ | $2.2 \cdot 10^{-6}$ |

The error is smaller than the bound, because the charges have different signs and few of them lie near the edge of the disc. The rate is the same. @fig:nyst-multipole shows the error around the disc.
:::

::: figure fig:nyst-multipole {fig=n24-nyst-multipole width=0.62}
The 100 charges of @ex:nyst-charges in the unit disc (filled dots for positive and hollow dots for negative charges). The shade shows the error of the multipole expansion with $p = 10$ outside the disc: the darkest part has an error above $10^{-2}$, and each lighter step stands for a factor 100. On the dashed circle $|z| = 2$ the error is at most $1.4 \cdot 10^{-4}$.
:::

## Three translations

One cloud is not enough. The points $z_i$ are also the places of the charges, and there is no center from which all of them are far away. The method uses many small clouds with their own centers, and it changes from one center to another without going back to the charges.

::: lemma lem:nyst-translations (Three translations) {lean="none: the library has no fast summation of potentials"}
Let $p \ge 1$.

1. *From multipole to multipole.* Let $Q, a_1, \dots, a_p$ be the coefficients @eq:nyst-multipole-coefficients of a cloud with respect to the center $z_0$, that is with $(z_j - z_0)^k$ in place of $z_j^k$. The coefficients of the same cloud with respect to the center 0 are $Q$ and
$$ b_l = -\frac{Q z_0^l}{l} + \sum_{k=1}^l \binom{l-1}{k-1} a_k z_0^{l-k} , \qquad 1 \le l \le p . $$ {#eq:nyst-shift}
2. *From multipole to local.* Let the cloud lie in the disc $|z - z_0| \le R$ with $|z_0| \ge (c + 1)R$ and $c > 1$, and let $Q, a_1, \dots, a_p$ be as in part 1. Put
$$ b_0 = Q \log(-z_0) + \sum_{k=1}^p (-1)^k \frac{a_k}{z_0^k} , \qquad b_l = \frac{1}{z_0^l} \Big( -\frac Ql + \sum_{k=1}^p (-1)^k \binom{l+k-1}{k-1} \frac{a_k}{z_0^k} \Big) \quad (l \ge 1) . $$ {#eq:nyst-to-local}
Here $\log(-z_0)$ is any value, and $\log(z - z_j) = \log(-z_0) + \operatorname{Log} \big( 1 - \frac{z - (z_j - z_0)}{z_0} \big)$. Then for $|z| \le R$
$$ \Big| \sum_j q_j \log(z - z_j) - \sum_{l=0}^p b_l z^l \Big| \le \frac{2A}{(p + 1)(c - 1)} \, c^{-p} . $$ {#eq:nyst-local-error}
3. *From local to local.* For each $z_1$ we have $\sum_{l=0}^p b_l z^l = \sum_{l=0}^p b'_l (z - z_1)^l$ with
$$ b'_l = \sum_{k=l}^p \binom kl b_k z_1^{k-l} . $$ {#eq:nyst-shift-local}
:::

::: proof
Put $s_j = z_j - z_0$.

1. By the binomial theorem $-\frac1l \sum_j q_j (z_0 + s_j)^l = -\frac1l Q z_0^l - \sum_{k=1}^l \frac1l \binom lk z_0^{l-k} \sum_j q_j s_j^k$. Since $\frac1l \binom lk = \frac1k \binom{l-1}{k-1}$, this is @eq:nyst-shift.

2. The number $b_l$ is a sum over the charges. We look at one charge $q$ at $z_0 + s$ with $|s| \le R$, and add the results at the end. Its multipole expansion with $p$ terms around $z_0$ is
$$ m(z) = q \Big( \log(z - z_0) - \sum_{k=1}^p \frac{s^k}{k \, (z - z_0)^k} \Big) , \qquad \log(z - z_0) = \log(-z_0) + \operatorname{Log} \Big( 1 - \frac{z}{z_0} \Big) . $$
For $|z| \le R$ we have $|z - z_0| \ge |z_0| - R \ge cR$. So @thm:nyst-multipole gives $|q \log(z - z_j) - m(z)| \le \frac{|q| c^{-p}}{(p+1)(c-1)}$. The logarithm of the theorem is the one of the lemma: both sides are continuous in $s$ and agree for $s = 0$.

   The function $m$ is holomorphic for $|z| < |z_0|$. From $(z - z_0)^{-k} = (-1)^k z_0^{-k} \sum_{l \ge 0} \binom{l+k-1}{k-1} \big( \frac{z}{z_0} \big)^l$ and the series of the logarithm we get its Taylor coefficients, and these are the part of $b_l$ that belongs to $q$, for all $l \ge 0$. It remains to bound the terms with $l > p$. For $l \ge 1$ we use $\frac1k \binom{l+k-1}{k-1} = \frac1l \binom{l+k-1}{k}$. So the coefficient of $z^l$ in $m$ has at most the absolute value
$$ \frac{|q|}{|z_0|^l} \cdot \frac1l \sum_{k=0}^\infty \binom{l+k-1}{k} \Big( \frac{R}{|z_0|} \Big)^k = \frac{|q|}{l \, |z_0|^l} \Big( 1 - \frac{R}{|z_0|} \Big)^{-l} = \frac{|q|}{l \, (|z_0| - R)^l} \le \frac{|q|}{l \, (cR)^l} . $$
   For $|z| \le R$ the terms with $l > p$ are at most $|q| \sum_{l > p} \frac{c^{-l}}{l} \le \frac{|q| c^{-p}}{(p+1)(c-1)}$. The two errors and the sum over the charges give @eq:nyst-local-error.

3. This is the binomial theorem for $z^k = (z_1 + (z - z_1))^k$.
:::

The first and the third translation have no error at all. If the first $p$ coefficients are known, then the new ones are the exact coefficients of the same cloud. Only the second translation cuts a series. This makes the error analysis short.

## A tree of squares

Suppose that all points lie in a square with the side $s_0$. We divide it into four equal squares, each of them again into four, and so on, up to a level $L$ with $4^L$ squares. A square of the level $l$ has the side $s = 2^{-l} s_0$ and lies in the disc of radius $R = \frac{s}{\sqrt2}$ around its center.

Two squares of one level are *near* if they touch or are equal. Each square has at most 9 near squares. The *far list* of a square $T$ has the squares of its level that are not near $T$ but whose parents are near the parent of $T$. The children of the near squares of the parent are at most 36 squares, and the near squares of $T$ are among them. So the far list has at most $36 - 9 = 27$ squares. At the edge of the large square there are fewer. @fig:nyst-tree shows both lists of one square.

::: figure fig:nyst-tree {fig=n24-nyst-tree width=0.62}
The lists of the black square on the level 4. The 9 near squares are the black one and the 8 dark ones, and the 27 squares of the far list are light. The thick lines are the squares of the level 3. All white squares were handled at the levels 2 and 3.
:::

Let $T$ and $S$ be two squares of one level that are not near. The distance of their centers is at least $2s = 2\sqrt2 R$. So @lem:nyst-translations applies with $c + 1 = 2\sqrt2$, that is with
$$ c = 2\sqrt2 - 1 = 1.828\ldots . $$ {#eq:nyst-ratio}

::: algorithm alg:nyst-multipole (Fast multipole method)
Input: the points $z_j$ in a square, the charges $q_j$, the number $p$ of terms and the last level $L \ge 2$. Output: approximations of the sums $V_i$.

1. Sort the points into the $4^L$ smallest squares. For each of them compute the multipole expansion of its charges around its center.
2. *Up.* For $l = L - 1, \dots, 2$ and each square of the level $l$, add the multipole expansions of its four children after a translation to the center of the square.
3. *Down.* For $l = 2, \dots, L$ and each square $T$ of the level $l$, start with the local expansion of its parent, translated to the center of $T$ (or with 0 for $l = 2$). Add the local expansions of the multipole expansions of all squares in the far list of $T$.
4. For each point $z_i$ in a smallest square $T$, take the value of the local expansion of $T$ at $z_i$, and add $q_j \log(z_i - z_j)$ for all other points $z_j$ in the near squares of $T$. Return the real part.

The package `examples/N24/multipole` has the whole method. This is the function that makes the two lists.

```go file=examples/N24/multipole/tree.go region=lists
s, side := square{x, y}, 1<<l
px, py := x/2, y/2
for u := max(0, 2*px-2); u < min(side, 2*px+4); u++ {
    for v := max(0, 2*py-2); v < min(side, 2*py+4); v++ {
        if s.near(square{u, v}) {
            near = append(near, [2]int{u, v})
        } else {
            far = append(far, [2]int{u, v})
        }
    }
}
return near, far
```
:::

::: theorem thm:nyst-cost (Error and cost) {lean="none: the library has no model for the number of operations"}
Let $c = 2\sqrt2 - 1$ and $p \ge 2$, and let the charges be real with $A = \sum_j |q_j|$.

1. For each $L \ge 2$ the numbers $V'_i$ of @alg:nyst-multipole satisfy, without rounding,
$$ |V'_i - V_i| \le \frac{2A}{(p + 1)(c - 1)} \, c^{-p} \le A c^{-p} \qquad \text{for all } i . $$ {#eq:nyst-fast-error}
2. Let $N \ge 16p$, and let $L$ be the largest number with $4^L \le \frac Np$. Suppose that the points are spread evenly: each of the $4^L$ smallest squares has at most $\kappa N 4^{-L}$ points. Then the sums in the algorithm have at most $(90 + 36\kappa) N p$ terms together, and the number of operations is $O(Np)$.

Let $\varepsilon \in (0, 1)$ and $p = \max \big( 2, \lceil \frac{\log(1/\varepsilon)}{\log c} \rceil \big)$. If $N < 16p$, or if the points are spread evenly as in part 2, then all sums @eq:nyst-sums can be computed with an error of at most $\varepsilon A$ in $O \big( N (1 + \log \frac1\varepsilon) \big)$ operations. The constant depends only on $\kappa$.
:::

::: proof
*The plan.* We show that each charge acts on each point in exactly one way, either directly or by exactly one translation of the second kind. Then the errors add up to one bound for all charges. For the cost we count squares.

*Part 1.* Let $z_i$ lie in the smallest square $T_L$ and $z_j$ in the smallest square $S_L$. Let $T_l$ and $S_l$ be the squares of the level $l$ that contain them. If $T_l$ and $S_l$ are near, then so are $T_{l-1}$ and $S_{l-1}$. The squares $T_1$ and $S_1$ are near, because all four squares of the level 1 touch at one point. So there are two cases. If $T_L$ and $S_L$ are near, then the step 4 adds the term of $z_j$ directly, and $S_l$ is in no far list of a $T_l$. Otherwise there is a first level $l \ge 2$ at which $T_l$ and $S_l$ are not near. Then $S_l$ is in the far list of $T_l$. At other levels $S_m$ is not in the far list of $T_m$, since either $T_m$ and $S_m$ are near, or their parents are not near.

By part 1 of @lem:nyst-translations the expansions of the step 2 are the exact first coefficients of the charges in each square. Part 3 of the lemma is an equation for polynomials. So the value of the local expansion of $T_L$ at $z_i$ is the sum of the values at $z_i$ of all polynomials that the second translation made for the squares $T_2, \dots, T_L$ and their far lists. By part 2 of the lemma the error of the polynomial for a square $S$ is at most $\frac{2 A_S c^{-p}}{(p+1)(c-1)}$, where $A_S$ is the sum of $|q_j|$ in $S$. Each charge is in at most one of these squares $S$, so $\sum_S A_S \le A$. The logarithms of the lemma differ from other values by multiples of $2\pi i$, and the charges are real, so the real part is right. This is the first bound of @eq:nyst-fast-error. The second one holds because $(p + 1)(c - 1) \ge 3 \cdot .828 > 2$.

*Part 2.* We count the terms of all sums. The step 1 and the values in the step 4 have at most $2N(p + 1)$ terms. The levels 2 to $L$ have at most $\sum_{l \le L} 4^l \le \frac43 4^L$ squares. Each square has at most one translation of the first kind, one of the third kind and 27 of the second kind, and each translation has at most $(p + 1)^2$ terms. This gives at most $29 \cdot \frac43 \cdot 4^L (p + 1)^2$ terms. Since $4^L \le \frac Np$ and $(p + 1)^2 \le \frac94 p^2$ for $p \ge 2$, this is at most $87 Np$. By the choice of $L$ we have $4^{-L} < \frac{4p}{N}$, so a smallest square has at most $4\kappa p$ points. The direct sums have at most $N \cdot 9 \cdot 4\kappa p$ terms. The sum of the three numbers is at most $(3 + 87 + 36\kappa)Np$. The binomial coefficients and the lists take a bounded number of operations for each term and each square.

*The last statement.* By the choice of $p$ we have $c^{-p} \le \varepsilon$, so part 1 gives the error. Since $p \le 2 + 2 \log \frac1\varepsilon$, part 2 gives the number of operations. If $N < 16p$, then the double loop has at most $16Np$ terms.
:::

This is the **fast multipole method** of L. Greengard and V. Rokhlin [@greengardrokhlin1987]. Rokhlin had used expansions of this kind for integral equations before [@rokhlin1985]. Since $\log c = .603$, one decimal digit takes $3.8$ terms by the bound.

::: example ex:nyst-fast (The fast method against the double loop)
The points are uniform in the unit square, the charges are uniform in $(-1, 1)$, and $L$ is chosen as in the theorem, but at least 2. The error is the largest one over all $N$ points, divided by $A$. The bound @eq:nyst-fast-error is $5.3 \cdot 10^{-4}$ for $p = 10$ and $6.6 \cdot 10^{-7}$ for $p = 20$. The times are seconds on one core of our test machine, and only their growth is of interest.

| $N$ | $p$ | $L$ | direct pairs | translations to local | error / $A$ | fast | double loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1000 | 10 | 3 | 121 352 | 1272 | $5.8 \cdot 10^{-8}$ | .008 | .049 |
| 4000 | 10 | 4 | 518 778 | 6900 | $4.2 \cdot 10^{-8}$ | .045 | .82 |
| 16000 | 10 | 5 | 2 151 796 | 31 920 | $3.8 \cdot 10^{-8}$ | .22 | 13.8 |
| 1000 | 20 | 2 | 395 008 | 156 | $8.7 \cdot 10^{-12}$ | .025 | .061 |
| 4000 | 20 | 3 | 1 913 116 | 1272 | $5.0 \cdot 10^{-12}$ | .11 | .99 |
| 16000 | 20 | 4 | 8 252 388 | 6900 | $3.8 \cdot 10^{-12}$ | .48 | 14.3 |

Four times as many points take about 16 times as long for the double loop and 4 to 6 times as long for the fast method (@fig:nyst-cost). The double loop for 16000 points has 256 million pairs. The errors are much smaller than the bound, which is made for the worst places of all charges at once.
:::

::: figure fig:nyst-cost {fig=n24-nyst-cost width=0.62}
The times of @ex:nyst-fast for $p = 20$ and $N = 1000$, 4000, 16000 in a logarithmic picture, and one further run of the fast method with $N = 64000$. The dashed lines have the slopes 2 and 1.
:::

## The matrix of an integral equation

For the double layer we need sums of $\frac{m_j}{z - z_j}$ with complex numbers $m_j = \frac{n_j w_j \varphi_j}{2\pi}$ by @eq:nyst-double-cauchy. This is the derivative of $\sum_j m_j \log(z - z_j)$, and it has no branch at all. So the same algorithm works for complex charges if we differentiate the local expansions in the step 4 and take the direct sums of $\frac{m_j}{z_i - z_j}$. The proof of @lem:nyst-translations bounds the derivative of the cut terms too. In a smallest square with the radius $R$ the error is at most $\frac{2 A c^{-p}}{(c - 1)R}$ with $A = \sum_j |m_j|$ (@exr:nyst-fast-ellipse). The product of the matrix of @alg:layr-dirichlet with a vector `x` is then this function.

```go file=examples/N24/multipole/multipole_test.go region=apply
apply := func(x []float64) []float64 {
    m := make([]complex128, N)
    for j := range m {
        m[j] = complex(c.NX[j], c.NY[j]) * complex(x[j]*c.W[j]/(2*math.Pi), 0)
    }
    _, s, _ := Sum(z, m, complex(-2.1, -2.1), 4.2, p, L)
    y := make([]float64, N)
    for i := range y {
        y[i] = real(s[i]) + (c.Kernel(i, i)*c.W[i]-0.5)*x[i]
    }
    return y
}
phi, res := nystrom.GMRES(apply, b, 1e-12, 50)
```

The function `GMRES` solves the system with such products only. The next section shows why it needs so few of them.

::: pitfall pit:nyst-curve-squares (Points on a curve)
The points of a curve are not spread evenly in a square. Most of the smallest squares are empty, and the others have many points. With the $L$ of @thm:nyst-cost a run with $N = 10000$ nodes on the ellipse and $p = 30$ took $3.8$ seconds, and with $L = 8$ it took $.57$ seconds. On a smooth curve about $2^L$ squares have points, so one chooses $L$ with $2^L$ in proportion to $\frac Np$.
:::

For points that lie in any way, one divides only the squares that have more than a fixed number of points. The squares in the lists then have different sizes, and two more kinds of lists are necessary. J. Carrier, L. Greengard and V. Rokhlin gave this adaptive method, and the number of operations is again in proportion to $N$ [@carrier1988]. We do not prove this.

The method needs only one property of the kernel. For $z$ in one disc and $\zeta$ in another disc far away, $\log(z - \zeta)$ is a sum of a few products of a function of $z$ and a function of $\zeta$, up to a small error. In the words of linear algebra, the block of the matrix that belongs to two far squares is close to a matrix of rank $p + 1$.

::: check chk:nyst-multipole
1. Two charges $+1$ and $-1$ lie at $\frac12$ and $-\frac12$. Find $Q$, $a_1$, $a_2$ and $a_3$.
2. How many squares are in the far list of a square in the corner of the level 2, and of the level 3?
3. Why does the algorithm never use the levels 0 and 1?
4. How many terms $p$ make the bound @eq:nyst-fast-error smaller than $10^{-6} A$?
:::
