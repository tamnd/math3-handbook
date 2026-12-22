---
title: The central binomial coefficient
---

Row $2n$ of Pascal's triangle has an odd number of entries, $2n + 1$, and so a middle one. That entry is the largest in its row, and it appears in many counts. It counts the lattice paths from $(0,0)$ to $(n,n)$, the ways to get exactly $n$ heads in $2n$ tosses of a coin, and it is the sum of the squares of row $n$. This section shows how large it is.

::: definition def:central-binomial (Central binomial coefficient)
For $n \ge 0$, the **central binomial coefficient** is $\binom{2n}{n}$.
:::

::: lean def:central-binomial
:::

The first values, for $n = 0, 1, \dots, 8$, are
$$ 1, \ 2, \ 6, \ 20, \ 70, \ 252, \ 924, \ 3432, \ 12870 . $$
Each is roughly 4 times the one before, and a little less. The rest of the section makes this precise.

## The shape of a row

::: proposition prop:bin-unimodal (The entries rise, then fall)
Let $n \ge 1$. For $0 \le k < n$,
$$ \frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n - k}{k + 1} . $$
So $\binom{n}{k} < \binom{n}{k+1}$ when $k < (n-1)/2$, the two are equal when $k = (n-1)/2$, and $\binom{n}{k} > \binom{n}{k+1}$ when $k > (n-1)/2$.
:::

::: proof
By @eq:bin-factorial-formula,
$$ \frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n!}{(k+1)!\,(n-k-1)!} \cdot \frac{k!\,(n-k)!}{n!} = \frac{n-k}{k+1} . $$
The ratio is larger than 1 exactly when $n - k > k + 1$, that is, when $k < (n-1)/2$, and it is 1 exactly when $k = (n-1)/2$.
:::

::: lean prop:bin-unimodal
:::

So each row climbs to its middle and then falls, as in @fig:binomial-rows. In an even row $2n$ the climb ends at $k = n$, and $\binom{2n}{n}$ is larger than every other entry of the row. In an odd row the two middle entries are equal and largest. A sequence that rises and then falls is called unimodal.

## Bounds by powers of 4

::: proposition prop:central-binomial-bounds (Bounds for the central binomial coefficient)
For each $n \ge 0$,
$$ \frac{4^n}{2n + 1} \le \binom{2n}{n} \le 4^n . $$
:::

::: proof
Row $2n$ has $2n + 1$ entries, and by @cor:bin-row-sum they add up to $2^{2n} = 4^n$. All entries are positive, so the one entry $\binom{2n}{n}$ is at most the sum $4^n$. By @prop:bin-unimodal, $\binom{2n}{n}$ is the largest of the $2n + 1$ entries, so it is at least their average, which is $4^n / (2n + 1)$.
:::

::: lean prop:central-binomial-bounds
:::

The proof uses two facts only, the sum of the row and the place of its peak. @fig:central-binomial shows them in row 20: the bars add up to $2^{20}$, their average height is $2^{20}/21$, and the middle bar stands above the average.

::: figure fig:central-binomial {fig=d1-central-binomial width=0.9}
Row 20 of Pascal's triangle as a bar chart. The bar at $k$ has height $\binom{20}{k}$, and the tallest bar is $\binom{20}{10} = 184\,756$. The dashed line is the average height $2^{20}/21 \approx 49\,932$, the lower bound of @prop:central-binomial-bounds for $n = 10$. The upper bound $4^{10} = 1\,048\,576$ is far above the top of the chart.
:::

The two bounds differ by a factor $2n + 1$. To find the true size, write the central coefficient as a product. Since $(2n)! = (2 \cdot 4 \cdots 2n) \cdot (1 \cdot 3 \cdots (2n-1)) = 2^n n! \cdot (1 \cdot 3 \cdots (2n-1))$,
$$ \binom{2n}{n} = \frac{(2n)!}{n!\,n!} = \frac{2^n \cdot 1 \cdot 3 \cdots (2n-1)}{n!} = 4^n \prod_{k=1}^{n} \frac{2k-1}{2k} . $$ {#eq:bin-central-product}
For $n = 3$: $64 \cdot \frac12 \cdot \frac34 \cdot \frac56 = 20$. @exr:bin-central-sharp uses @eq:bin-central-product to prove
$$ \frac{4^n}{2\sqrt{n}} \le \binom{2n}{n} \le \frac{4^n}{\sqrt{2n+1}} \qquad (n \ge 1) . $$
Stirling's formula of N1 Chapter 12 gives the limit: $\binom{2n}{n} \sqrt{\pi n} / 4^n \to 1$. So the true size is about $4^n / \sqrt{\pi n}$, close to the geometric mean of the two bounds of @prop:central-binomial-bounds.

::: example ex:bin-coin-tosses (Exactly half heads)
Toss a fair coin $2n$ times. All $4^n$ sequences of heads and tails are equally likely, and $\binom{2n}{n}$ of them have exactly $n$ heads. So the chance of exactly $n$ heads is $\binom{2n}{n}/4^n$. For 100 tosses, $n = 50$, the bounds above give a chance between $1/(2\sqrt{50}) \approx 0.071$ and $1/\sqrt{101} \approx 0.0995$. The exact value is $0.0796$, and $1/\sqrt{50\pi} \approx 0.0798$. The most likely result happens less than one time in twelve.
:::

## Primes in the middle

The central coefficient also carries information about primes. Each prime $p$ with $n < p \le 2n$ divides $\binom{2n}{n}$. Indeed $p$ divides the numerator $(2n)!$, since $p$ is one of its factors. But $p$ does not divide $n!\,n!$, since all factors of $n!$ are less than $p$, and a prime that divides a product divides a factor (F1 Chapter 9). Since $\binom{2n}{n}\,n!\,n! = (2n)!$, the prime $p$ divides $\binom{2n}{n}$.

::: example ex:bin-primes-middle (The primes between 10 and 20)
The primes $p$ with $10 < p \le 20$ are 11, 13, 17 and 19, with product $46\,189$. And $\binom{20}{10} = 184\,756 = 4 \cdot 46\,189$.
:::

When several different primes divide a number, so does their product (F1 Chapter 9). So the product of the primes in $(n, 2n]$ divides $\binom{2n}{n}$ and is at most $4^n$. A product of many primes larger than $n$ cannot be that small, so there cannot be too many primes between $n$ and $2n$. @exr:bin-primes-product follows this idea to a bound on the product of all primes up to $m$. P. Erdős used the same coefficient to prove that there is always a prime between $n$ and $2n$ (see the notes).

::: check chk:bin-central
1. Check @prop:central-binomial-bounds for $n = 4$.
2. Which entries of row 9 are the largest? Use @prop:bin-unimodal.
3. Compute $\binom{8}{4}$ from @eq:bin-central-product.
:::
