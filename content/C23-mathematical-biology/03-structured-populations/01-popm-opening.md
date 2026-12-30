---
title: A beetle that comes back every third year
---

In 1941 Harro Bernardelli described a population of beetles with three age classes [@bernardelli1941]. We take the numbers from the account of Boardman and his coauthors [@boardman2007, page 6]. One half of the females survive from the first year to the second. One third of these survive from the second year to the third. In its third year each female has on average six daughters, and then she dies. Does such a population settle to a fixed mix of young and old, as a population with one class settles to a fixed growth per head?

## The census each year

We count only females, and we count them each year, after the births of that year. Let $n_1(t)$, $n_2(t)$ and $n_3(t)$ be the numbers of females in their first, second and third year at the census of year $t$. The daughters of the old females are in the first class one year later. The survivors of the first and second classes move up by one class. So
$$ n(t + 1) = L \, n(t) , \qquad L = \begin{pmatrix} 0 & 0 & 6 \\ 1/2 & 0 & 0 \\ 0 & 1/3 & 0 \end{pmatrix} , \qquad n(t) = \begin{pmatrix} n_1(t) \\ n_2(t) \\ n_3(t) \end{pmatrix} . $$ {#eq:popm-beetle}
The numbers are means, so they need not be whole numbers. The model has no chance in it; @sec:popm-random-environment adds random years.

## Three years bring back every start

Multiply the matrix by itself:
$$ L^2 = \begin{pmatrix} 0 & 2 & 0 \\ 0 & 0 & 3 \\ 1/6 & 0 & 0 \end{pmatrix} , \qquad L^3 = L^2 L = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:popm-beetle-cube}
So $n(t + 3) = n(t)$ for every start and every $t$. The population neither grows nor dies out, but it does not stand still either.

::: example ex:popm-beetle-sixty (Sixty in each class)
Boardman and his coauthors start with 60 females in each class [@boardman2007, page 6]. By @eq:popm-beetle the next three censuses are
$$ \begin{pmatrix} 60 \\ 60 \\ 60 \end{pmatrix} \to \begin{pmatrix} 360 \\ 30 \\ 20 \end{pmatrix} \to \begin{pmatrix} 120 \\ 180 \\ 10 \end{pmatrix} \to \begin{pmatrix} 60 \\ 60 \\ 60 \end{pmatrix} . $$
The totals are 180, 410, 310 and 180. The mix of ages changes each year, and it comes back after three years.
:::

## Only one age distribution stays

Let $N(t) = n_1(t) + n_2(t) + n_3(t)$ be the total, and let $p(t) = n(t) / N(t)$ be the vector of shares, the age distribution. The matrix $L$ is invertible, since $L^3 = I$, so $n(t) \ne 0$ for all $t$ when $n(0) \ne 0$.

::: example ex:popm-beetle-fixed (The fixed distribution)
Let $n(0) \ge 0$ with $n(0) \ne 0$. Then $p(t)$ converges as $t \to \infty$ if and only if $n(0)$ is a multiple of $(6, 3, 1)$. In that case $p(t) = (0.6, 0.3, 0.1)$ for all $t$.

*Proof.* The sequence $p(t)$ has period 3, since $n(t + 3) = n(t)$. A periodic sequence converges only if it is constant. So suppose that $p(1) = p(0)$. Then $L n(0) = c \, n(0)$ with $c = N(1)/N(0) > 0$. Apply $L$ two more times: $n(0) = L^3 n(0) = c^3 n(0)$, so $c = 1$ and $L n(0) = n(0)$. In coordinates this says $n_1 = 6 n_3$, $n_2 = n_1/2$ and $n_3 = n_2/3$, so $n(0) = n_3 (6, 3, 1)$. Conversely $L (6, 3, 1) = (6, 3, 1)$, so this start keeps its shares. $\square$
:::

The eigenvalues of $L$ explain this. The characteristic polynomial is $\det(zI - L) = z^3 - 1$, so the eigenvalues are $1$, $e^{2\pi i/3}$ and $e^{-2\pi i/3}$. All three have modulus 1. No eigenvalue is larger than the others in modulus, so no single direction takes over.

## The average over three years

The census does not settle, but its average over three years does. For every start,
$$ \frac{1}{3} \big( n(0) + n(1) + n(2) \big) = \frac{1}{3} (I + L + L^2) \, n(0) = \frac{n_1(0) + 2 n_2(0) + 6 n_3(0)}{18} \begin{pmatrix} 6 \\ 3 \\ 1 \end{pmatrix} . $$ {#eq:popm-beetle-mean}
To check this, add $I$, $L$ and $L^2$ from @eq:popm-beetle and @eq:popm-beetle-cube. The three columns of the sum are $(1, 1/2, 1/6)$, $(2, 1, 1/3)$ and $(6, 3, 1)$. Each column is a multiple of $(6, 3, 1)$, with the factors $1/6$, $1/3$ and $1$.

The weights $1$, $2$ and $6$ have a meaning. A female in her third year has 6 daughters in the next census. A female in her second year lives one more year with probability $1/3$ and then has 6 daughters, so she is worth 2 daughters. A newborn is worth $\frac{1}{2} \cdot \frac{1}{3} \cdot 6 = 1$ daughter. So the weighted sum $V(t) = n_1(t) + 2 n_2(t) + 6 n_3(t)$ counts the daughters that the census of year $t$ will produce. It does not change from year to year:
$$ V(t + 1) = 6 n_3(t) + 2 \cdot \frac{n_1(t)}{2} + 6 \cdot \frac{n_2(t)}{3} = V(t) . $$
These weights are the reproductive values of @sec:popm-growth.

## A second year with births

Now change one number. Let each female in her second year also have one daughter. The new matrix is
$$ \tilde L = \begin{pmatrix} 0 & 1 & 6 \\ 1/2 & 0 & 0 \\ 0 & 1/3 & 0 \end{pmatrix} , \qquad \det(zI - \tilde L) = z^3 - \frac{z}{2} - 1 . $$ {#eq:popm-beetle-two}
The polynomial has one change of sign in its coefficients, so it has exactly one positive root, $\lambda = 1.16537$. The product of the three roots is 1, so the two other roots have the modulus $\lambda^{-1/2} = 0.9264$. The positive root is now larger in modulus than the others.

::: example ex:popm-beetle-forget (The changed beetle forgets its start)
Start with one newborn female, $n(0) = (1, 0, 0)$. The totals for $t = 0, 1, \dots, 12$ are

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $N(t)$ | 1 | 0.5 | 0.667 | 1.25 | 0.833 | 1.292 | 1.667 |
| $t$ | 7 | 8 | 9 | 10 | 11 | 12 | |
| $N(t)$ | 1.479 | 2.125 | 2.406 | 2.542 | 3.328 | 3.677 | |

At $t = 12$ the shares are $(0.6161, 0.3144, 0.0694)$. The eigenvector of $\lambda$ with entries of sum 1 is $w = (0.6444, 0.2765, 0.0791)$, and the shares tend to it. The distance to $w$ falls by about the factor $0.9264/1.16537 = 0.795$ each year. Every start forgets its age distribution in this way, by @thm:popm-growth. The function `Leslie` of the examples builds both matrices, and the test `TestBeetle` checks $L^3 = I$, the root $\lambda$ and the shares.
:::

What changed? In $L$ every daughter has her mother exactly three years before her. A line of descent passes through the first class only at multiples of 3 years. In $\tilde L$ a female can be a mother at age 2 or at age 3, and the greatest common divisor of 2 and 3 is 1. @prop:popm-primitive proves that this divisor decides the matter for every Leslie matrix.

::: pitfall pit:popm-fixed-not-stable (A fixed distribution that does not attract)
The beetle has a positive vector $w = (6, 3, 1)$ with $L w = w$. It is tempting to say that every start tends to this distribution. That is false: from $(1, 0, 0)$ the shares are $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$ and then the same again. A positive eigenvector of a matrix with entries $\ge 0$ attracts the other starts only if its eigenvalue is strictly larger in modulus than all other eigenvalues. For $L$ all three eigenvalues have modulus 1.
:::

::: check chk:popm-opening
1. Start the beetle of @eq:popm-beetle with 100 newborn females. Find $n(1)$, $n(2)$ and $n(3)$.
2. Show that $V(t) = n_1 + 2 n_2 + 6 n_3$ is not constant for $\tilde L$. Which classes make it grow?
3. Check from the coefficients of $z^3 - z/2 - 1$ that its two complex roots have the modulus $\lambda^{-1/2}$.
:::
