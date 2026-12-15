---
title: Testing a generator and a sampler
---

Each method of this chapter is correct for ideal uniform numbers, and each program can still be wrong. The generator can be weak, the sampler can have a bug, an envelope can be too low (@pit:sim-wrong-envelope). Tests find such faults. They compare the output of a program with the law that it should have. A test can show that a sampler is wrong. It can never show that a sampler is right; it can only fail to find a fault. This section gives two tests of a sampler and one famous failure of a generator.

## The chi-squared statistic

Let a sampler draw $n$ values, each in one of $k$ cells, such as the faces of a die or the values of a discrete law. The law says that a value falls in the cell $i$ with the probability $p_i$. Let $O_i$ be the number of values in the cell $i$, the observed count, and $E_i = n p_i$ the expected count.

::: definition def:sim-chi-squared (Chi-squared statistic)
The **chi-squared statistic** of the counts $O_1, \dots, O_k$ against the probabilities $p_1, \dots, p_k$ is
$$ X^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i} , \qquad E_i = n p_i . $$
:::

A large $X^2$ says that some counts are far from their expected values, measured in the natural scale of each cell. How large is large? The mean of $X^2$ is easy.

::: proposition prop:sim-chi-squared-mean (The mean of the statistic)
If the $n$ values are independent and each falls in the cell $i$ with the probability $p_i > 0$, then $\mathbb{E}[X^2] = k - 1$.
:::

::: proof
Each $O_i$ is the number of successes in $n$ independent trials with the probability $p_i$, so $O_i$ is binomial with the mean $n p_i$ and the variance $n p_i (1 - p_i)$ (@thm:binomial-mean-variance). So $\mathbb{E}[(O_i - E_i)^2] = n p_i (1 - p_i)$, and
$$ \mathbb{E}[X^2] = \sum_{i=1}^{k} \frac{n p_i (1 - p_i)}{n p_i} = \sum_{i=1}^{k} (1 - p_i) = k - 1 . $$
:::

The mean is $k - 1$ and not $k$ because the counts add up to $n$: once $k - 1$ of them are known, the last one is fixed. Karl Pearson proved in 1900 that the law of $X^2$ tends to the chi-squared law with $k - 1$ degrees of freedom, $\chi^2(k - 1)$ of @def:cl-chi-squared, as $n \to \infty$ [@pearson1900]. We state this without proof. The approximation is good when each $E_i$ is at least 5. The 95 percent points of these laws, the numbers $c$ with $\mathbb{P}(\chi^2(k - 1) > c) = 0.05$, are:

| $k - 1$ | 1 | 2 | 3 | 4 | 5 | 9 |
|---|---:|---:|---:|---:|---:|---:|
| $c$ | $3.84$ | $5.99$ | $7.81$ | $9.49$ | $11.07$ | $16.92$ |

The test rejects the law at the level $0.05$ when $X^2 > c$. A correct sampler fails it in 5 percent of the runs, by bad luck. The function `ChiSquared` of the package computes $X^2$.

::: example ex:sim-die-test (A worked example: a fair die and a loaded die)
The test of the package rolls two dice 6000 times each, with $E_i = 1000$. The first die is fair. The second shows 6 in place of 1 one time in ten, so $p_1 = 0.15$ and $p_6 = 0.1833$ in truth. The counts are:

| face | 1 | 2 | 3 | 4 | 5 | 6 | $X^2$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| fair | 1046 | 990 | 958 | 1013 | 1019 | 974 | $5.19$ |
| loaded | 908 | 1025 | 986 | 1017 | 981 | 1083 | $16.82$ |

For the fair die, $X^2 = (46^2 + 10^2 + 42^2 + 13^2 + 19^2 + 26^2) / 1000 = 5.19$, close to its mean 5. For the loaded die, $X^2 = 16.82 > 11.07$, and the test rejects the fair law. The defect moves $\frac{1000}{6} \approx 167$ expected rolls in each of the two cells, about 5 standard deviations of a count of 1000.
:::

A value of $X^2$ that is too small is suspicious too. For $k - 1 = 5$, the probability that $X^2 < 0.55$ is only $0.01$. Counts that fit too well suggest that the numbers were made to fit. Ronald Fisher found in 1936 that the counts of Gregor Mendel's experiments with peas fit his laws better than chance allows.

## The empirical distribution function

For a continuous law there are no cells. Chapter 3 compared a sample $x_1, \dots, x_n$ with $F$ through the empirical distribution function $F_n(x) = \frac1n \#\{k : x_k \le x\}$ and the distance
$$ D_n = \sup_x |F_n(x) - F(x)| , $$
which a program computes from the sorted sample (@fig:rv-ecdf). The function `KS` of `examples/P1/sampling` computes it. By the strong law, $F_n(x) \to F(x)$ for each $x$ with probability 1 (@sec:lln-strong-law). Valery Glivenko and Francesco Cantelli proved in 1933 that $D_n \to 0$ with probability 1, so the convergence is uniform in $x$. The test needs to know how large $D_n$ is for a correct sampler, and the inverse transform answers a part of this question.

::: proposition prop:sim-ks-free (The law of the distance does not depend on F)
Let $X_1, \dots, X_n$ be independent with a continuous distribution function $F$. Then the law of $D_n$ is the same for all such $F$: it is the law of $\sup_{0 \le t \le 1} |G_n(t) - t|$, where $G_n$ is the empirical distribution function of $n$ independent uniform variables on $(0, 1)$.
:::

::: proof
The law of $D_n$ depends only on the joint law of $X_1, \dots, X_n$. By @thm:inverse-transform we may take $X_k = F^{-1}(U_k)$ with $U_1, \dots, U_n$ independent and uniform. By the switching rule, $X_k \le x$ exactly when $U_k \le F(x)$. So $F_n(x) = G_n(F(x))$ for all $x$, and
$$ D_n = \sup_{x} \big| G_n(F(x)) - F(x) \big| = \sup_{t \in F(\mathbb{R})} |G_n(t) - t| . $$
Since $F$ is continuous with the limits 0 and 1, its values $F(\mathbb{R})$ contain the interval $(0, 1)$ by the intermediate value theorem, and they lie in $[0, 1]$. With probability 1 no $U_k$ is 0 or 1, so $G_n(t) - t$ is 0 at $t = 0$ and $t = 1$ and is continuous from the inside there. So the supremum over $F(\mathbb{R})$ is the supremum over $[0, 1]$.
:::

So one table serves all continuous laws. Andrey Kolmogorov found the limit in 1933 [@kolmogorov1933b]: for each $x > 0$,
$$ \mathbb{P}\big( \sqrt n \, D_n \le x \big) \to K(x) = 1 - 2 \sum_{j=1}^{\infty} (-1)^{j-1} e^{-2 j^2 x^2} . $$
We state this without proof. Since $K(1.36) \approx 0.95$, the Kolmogorov-Smirnov test rejects at the level $0.05$ when $D_n > 1.36 / \sqrt n$. For $n = 10^5$ the bound is $0.00430$. The samplers of this chapter pass:

| sampler | law | $D_n$ for $n = 10^5$ |
|---|---|---:|
| inverse transform | $\operatorname{Exp}(2)$ | $0.00209$ |
| rejection from the exponential | $\mathcal N(0, 1)$ | $0.00173$ |
| Box-Muller, first coordinate | $\mathcal N(0, 1)$ | $0.00142$ |

The test needs a fixed law. Sometimes the parameters of $F$, such as the mean and the variance of a normal law, are estimated from the same sample. Then $D_n$ is smaller than the table says, and the bound $1.36 / \sqrt n$ is too generous.

## The quantile-quantile plot

A number such as $D_n$ says how far a sample is from a law, but not in which way. A picture shows it. Sort the sample, $x_{(1)} \le \dots \le x_{(n)}$, and plot the points
$$ \Big( F^{-1}\Big( \frac{k - \frac12}{n} \Big), \ x_{(k)} \Big) , \qquad k = 1, \dots, n . $$
The $k$-th smallest of $n$ values should be near the quantile of the order $\frac{k - 1/2}{n}$, so for a sample from $F$ the points lie near the line $y = x$. This is the quantile-quantile plot, or Q-Q plot (@fig:qq-plot). The shape of a departure tells its kind. A convex curve, above the line at both ends, means a long right tail and a short left tail. The law is skewed to the right. An S-shaped curve means tails that are too heavy or too light on both sides. A line with another slope means a wrong scale.

::: figure fig:qq-plot {fig=p1-qq-plot width=0.9}
Quantile-quantile plots against $\mathcal N(0, 1)$, with the line $y = x$ (dashed). (a) 200 Box-Muller samples: the points follow the line. (b) 200 samples $E - 1$ with $E \sim \operatorname{Exp}(1)$, of the mean 0 and the variance 1. The left end stays above $-1$, and the right end rises far above the line, the sign of a long right tail.
:::

For a law with an unknown location and scale, the plot against $\mathcal N(0, 1)$ is still a line, of the slope $\sigma$ and the intercept $\mu$ (@thm:normal-affine). So the Q-Q plot also checks the shape of a law when its parameters are unknown.

## A bad generator: RANDU

Tests of a sampler assume a good generator. Tests of a generator check that its numbers behave like independent uniform numbers: the frequencies of values, of pairs, of triples, the lengths of runs, the gaps between repeats, and many more. Donald Knuth collected such tests in 1969 [@knuth1997]. George Marsaglia published the Diehard suite in 1995, and Pierre L'Ecuyer and Richard Simard the TestU01 library in 2007 [@lecuyer2007]. Its largest battery, BigCrush, runs 106 tests. The generators of Go pass it.

A famous failure shows why the tests look at triples. The IBM System/360 computers of the 1960s came with a library that contained the generator RANDU:
$$ x_{k+1} = 65539 \, x_k \bmod 2^{31} , \qquad u_k = \frac{x_k}{2^{31}} , $$
from an odd seed. It is @eq:sim-lcg with $a = 65539$, $c = 0$ and $m = 2^{31}$.

::: algorithm alg:randu (The generator RANDU)
Input: an odd seed $x_0 < 2^{31}$. Output: the numbers $u_1, u_2, \dots$ in $(0, 1)$.

1. For $k = 0, 1, 2, \dots$:
2. | Set $x_{k+1} = 65539 \, x_k \bmod 2^{31}$ and return $u_{k+1} = x_{k+1} / 2^{31}$.
:::

```go file=examples/P1/randu/randu.go region=randu
g.x = a * g.x % m
return g.x
```

The multiplier was chosen because $65539 = 2^{16} + 3$, so that the product is a shift and two additions, fast on the machines of the time. It has a fatal property. Its square is
$$ 65539^2 = 2^{32} + 6 \cdot 2^{16} + 9 \equiv 6 \cdot 2^{16} + 9 = 6 \cdot 65539 - 9 \pmod{2^{31}} , $$
since $2^{32}$ is a multiple of $2^{31}$. So $x_{k+2} = 65539^2 x_k \equiv 6 x_{k+1} - 9 x_k$, and the number $9 x_k - 6 x_{k+1} + x_{k+2}$ is a multiple of $2^{31}$. Divide by $2^{31}$:
$$ 9 u_k - 6 u_{k+1} + u_{k+2} \in \mathbb{Z} \quad \text{for all } k . $$ {#eq:sim-randu-planes}
Each triple $(u_k, u_{k+1}, u_{k+2})$ lies on a plane $9x - 6y + z = c$ with an integer $c$. The left side of @eq:sim-randu-planes lies strictly between $-6$ and $10$, so $c$ is one of the 15 integers from $-5$ to 9. @exr:sim-randu-planes shows that all 15 planes occur. The function `Plane` of `examples/P1/randu` computes $c$ for a triple of integers and checks that the division is exact.

```go file=examples/P1/randu/randu.go region=plane
s := 9*int64(x0) - 6*int64(x1) + int64(x2)
return s / m, s%m == 0
```

The test of the package runs $10^6$ triples from the seed 1. Every triple satisfies @eq:sim-randu-planes, and the values of $c$ are the 15 integers from $-5$ to 9. The planes in the middle hold more triples than the planes at the ends: the plane $c = 2$ holds 111655 triples, and the plane $c = -5$ holds 9356. The period from the seed 1 is $2^{29}$, a quarter of the modulus. @fig:bad-generator shows the triples. From a general direction the cube looks evenly filled. From a direction inside the planes, the 15 planes show as 15 lines with nothing between them. The gap between two planes is $1/\sqrt{9^2 + 6^2 + 1} = 1/\sqrt{118} \approx 0.092$, so a ball of the radius $0.04$ between two planes holds no triple at all.

::: figure fig:bad-generator {fig=p1-bad-generator width=1}
3000 triples $(u_{3k}, u_{3k+1}, u_{3k+2})$ of RANDU from the seed 1. (a) The cube from a general direction: the points look evenly scattered. (b) The same points seen along the planes $9x - 6y + z = c$: they lie on 15 planes, with empty space between them.
:::

A slab test makes the defect a number. Count the triples with $9 u_k - 6 u_{k+1} + u_{k+2}$ within $0.1$ of a half-integer. For uniform triples, the fractional part of this sum is uniform, so about one fifth of the triples should count. Of $3 \cdot 10^5$ triples, PCG puts $60132$ there, close to the expected $60000$. RANDU puts none there.

A simulation in three dimensions with RANDU sees a lattice in place of a cloud. Physicists used RANDU for years, and results that depended on triples, such as random walks in space, were wrong. Knuth called it truly horrible. Every linear congruential generator has a lattice of this kind, by a theorem of Marsaglia (1968) [@marsaglia1968], but a good multiplier makes the planes many and close together.

::: pitfall pit:sim-tests-not-proof (Passing tests is not a proof)
A sampler can pass the chi-squared test and the Kolmogorov-Smirnov test with $10^5$ samples and still be wrong. The fault can be in a far tail, in the dependence between consecutive samples, or at a parameter that the tests did not try. RANDU passes the chi-squared test of single values and of pairs, and it fails only when the test looks at triples. Prove the sampler correct, as this chapter does, and then test the program, as the examples do.
:::

::: check chk:sim-testing
1. A die is rolled 600 times with the counts $(90, 110, 100, 95, 105, 100)$. Compute $X^2$. Does the test reject at the level $0.05$?
2. For $n = 400$, which value of $D_n$ makes the Kolmogorov-Smirnov test reject at the level $0.05$?
3. A Q-Q plot against $\mathcal N(0, 1)$ is a straight line of the slope 2 through the point $(0, 3)$. What does this say about the sample?
:::
