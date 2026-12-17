---
title: Laws on the line
---

Here is a law built from three pieces. Toss a three-sided coin with the probabilities $0.3$, $0.4$ and $0.3$. On the first face, output the value $1$. On the second, output a uniform point of $[0, 2]$. On the third, output $2 + C$, where $C$ has the Cantor law of this section. A program draws $n = 20000$ values with seed $5$, by the method of Section 1.6.

::: example ex:pspace-mixed-simulation (A sample from the mixed law)
The exact mean is $0.3 \cdot 1 + 0.4 \cdot 1 + 0.3 \cdot 2.5 = 1.45$, and the exact variance is $0.64333\ldots$ (@exr:pspace-mixture-cdf). The sample gives:

| quantity | sample | exact |
| --- | --- | --- |
| mean | $1.4504$ | $1.45$ |
| variance | $0.6454$ | $0.6433$ |
| fraction of values equal to $1$ | $0.2972$ | $0.3$ |

About $30$ percent of the values are exactly $1$. No other value appears twice. The values above $2$ fill only a small part of $[2, 3]$: none of them falls in $(2 + 1/3, 2 + 2/3)$, which is a third of that interval. The three pieces are laws of three different types, and this section shows that every law on $\mathbb{R}$ is made of these three kinds.
:::

## Distribution functions

P1 showed that the distribution function $F(x) = \mathbb{P}(X \le x)$ determines the law of a random variable (P1, @thm:cdf-determines-distribution), and @thm:pspace-law-unique gave the reason with the π-λ theorem. N6 gives the converse, which lets us build laws from functions.

Recall (N6, @thm:omeas-stieltjes). Let $F \colon \mathbb{R} \to [0, 1]$ be nondecreasing and right-continuous, with $F(x) \to 0$ as $x \to -\infty$ and $F(x) \to 1$ as $x \to \infty$. Then there is exactly one probability $\mu$ on the Borel sets of $\mathbb{R}$ with $\mu((-\infty, x]) = F(x)$ for all $x$.

So a law on $\mathbb{R}$ and a distribution function are the same data. The jumps of $F$ are the atoms of the law: $\mu(\{x\}) = F(x) - F(x-)$, by the continuity of probability (P1, @thm:continuity-of-probability). There are at most $n$ atoms of mass more than $1/n$, so the atoms form a countable set.

::: definition def:pspace-singular-law (Three kinds of laws)
Let $\mu$ be a finite measure on the Borel sets of $\mathbb{R}$, and let $\lambda$ be Lebesgue measure.

1. The measure $\mu$ is *discrete* if $\mu(\mathbb{R} \setminus A) = 0$ for a countable set $A$.
2. The measure $\mu$ is *absolutely continuous* if $\mu(B) = 0$ for each Borel set $B$ with $\lambda(B) = 0$.
3. The measure $\mu$ is *singular continuous* if $\mu(\{x\}) = 0$ for each $x$ and $\mu(\mathbb{R} \setminus N) = 0$ for a Borel set $N$ with $\lambda(N) = 0$.

A probability of the third kind is a **singular continuous law**.
:::

By the Radon-Nikodym theorem (N6, @thm:radn-radon-nikodym), $\mu$ is absolutely continuous exactly when it has a density: a Borel function $f \ge 0$ with $\mu(B) = \int_B f \, d\lambda$ for all Borel $B$. The first two kinds are the discrete and the continuous laws of P1. The third kind is new. Its distribution function is continuous, but it has no density.

## The Cantor law

Toss a fair coin again and again, with tosses $b_1, b_2, \ldots$ in $\{0, 1\}$, and put
$$ C = \sum_{j=1}^{\infty} \frac{2 b_j}{3^j} . $$ {#eq:pspace-cantor-sum}
The ternary digits of $C$ are $2 b_1, 2 b_2, \ldots$, so they are all $0$ or $2$. The law of $C$ is the *Cantor law*. @fig:pspace-cantor shows its distribution function and a histogram of a sample.

::: figure fig:pspace-cantor {fig=p3-pspace-cantor width=1.0 panels=2}
The Cantor law. (a) Its distribution function is the [[cantor-function|Cantor function]]: it is continuous, it rises from $0$ to $1$, and it is flat on each removed middle third. (b) A histogram of $10000$ values from @alg:pspace-cantor, with seed $4$ and $81$ bins of width $1/81$. All the values fall in the $16$ bins that meet the fourth stage of the [[cantor-set|Cantor set]], about $625$ in each.
:::

::: algorithm alg:pspace-cantor (Sample the Cantor law and compute its distribution function)
1. To draw a value, toss $k$ fair coins $b_1, \ldots, b_k$ and output $\sum_{j \le k} 2 b_j 3^{-j}$.
2. To compute $F(x)$ for $x$ in $[0, 1)$, read the ternary digits $a_1, a_2, \ldots$ of $x$ in turn, with the weight $w = 1/2$ at the start and the sum $f = 0$.
3. At a digit $0$, add nothing. At a digit $2$, add $w$ to $f$. In both cases, halve $w$ and go on.
4. At the first digit $1$, stop and output $f + w$. After $n$ digits with no $1$, output $f$.
:::

In step 1 the output differs from @eq:pspace-cantor-sum by at most $3^{-k}$. Step 4 stops at a digit $1$ because $x$ is then in a removed middle third, where $F$ is constant. Otherwise the error is at most $2^{-n}$. Here are the two steps in Go.

```go file=examples/P3/laws/laws.go region=cantor
x, w := 0.0, 1.0
for range k {
    w /= 3
    if rng.Uint64()>>63 == 1 {
        x += 2 * w
    }
}
return x
```

```go file=examples/P3/laws/laws.go region=cantorcdf
f, w := 0.0, 0.5
for range n {
    x *= 3
    d := math.Floor(x)
    x -= d
    switch d {
    case 1:
        return f + w
    case 2:
        f += w
    }
    w /= 2
}
return f
```

For $x = 1/4 = 0.020202\ldots$ in base $3$, step 3 adds $1/4 + 1/16 + 1/64 + \cdots = 1/3$, so $F(1/4) = 1/3$. The program gives $F(1/4) = 0.333333$, $F(3/4) = 0.666667$ and $F(1/10) = 0.2$. A sample of $n$ values with $k = 30$ and seed $4$ gives these numbers, where $D_n$ is the largest gap between the fraction of the sample in $(-\infty, x]$ and $F(x)$:

| $n$ | mean | variance | $D_n$ | $\sqrt{n} \, D_n$ |
| --- | --- | --- | --- | --- |
| $100$ | $0.4894$ | $0.1251$ | $0.0605$ | $0.605$ |
| $1000$ | $0.4889$ | $0.1234$ | $0.0228$ | $0.721$ |
| $10000$ | $0.5011$ | $0.1256$ | $0.0073$ | $0.728$ |
| $100000$ | $0.5018$ | $0.1252$ | $0.0034$ | $1.063$ |

The mean is near $1/2$ and the variance near $1/8$. The gap $D_n$ shrinks like $1/\sqrt{n}$, since $\sqrt{n} \, D_n$ stays near $1$. Chapter 4 proves that $D_n \to 0$ for every law.

::: proposition prop:pspace-cantor-law (The Cantor law)
Let $C$ be as in @eq:pspace-cantor-sum, and let $K$ be the Cantor set.

1. $\mathbb{P}(C \in K) = 1$, and $\lambda(K) = 0$.
2. $\mathbb{P}(C = x) = 0$ for each real $x$.
3. The distribution function of $C$ is the Cantor function $G$.
4. $\mathbb{E}[C] = 1/2$ and $\operatorname{Var}(C) = 1/8$.

So the Cantor law is a singular continuous law.
:::

::: proof
*Part 1.* Each value of $C$ has a ternary expansion with digits $0$ and $2$ only, so it is in $K$. The set $K$ is in the union of $2^k$ intervals of length $3^{-k}$, for each $k$. So $\lambda(K) \le (2/3)^k$ for all $k$, and $\lambda(K) = 0$.

*Part 2.* A point of $K$ has exactly one ternary expansion with digits $0$ and $2$ only. So $C = x$ forces the first $k$ tosses to take fixed values, and $\mathbb{P}(C = x) \le 2^{-k}$ for all $k$. A point outside $K$ has probability $0$, by part 1.

*Part 3.* Write $C = (2 b_1 + C')/3$, with $C' = \sum_{j \ge 1} 2 b_{j+1} 3^{-j}$. The variable $C'$ has the same law as $C$, and it is independent of $b_1$, by P1, @prop:jd-functions-independent. Let $F$ be the distribution function of $C$. If $b_1 = 0$, then $C \le 1/3$. If $b_1 = 1$, then $C \ge 2/3$. By part 2 and the independence,
$$ F(x) = \begin{cases} \tfrac12 F(3x) & \text{for } 0 \le x \le \tfrac13, \\ \tfrac12 & \text{for } \tfrac13 \le x \le \tfrac23, \\ \tfrac12 + \tfrac12 F(3x - 2) & \text{for } \tfrac23 \le x \le 1. \end{cases} $$ {#eq:pspace-cantor-self}
The Cantor function $G$ satisfies the same three equations, and they are the rule of @alg:pspace-cantor. Let $D = \sup_{[0, 1]} |F - G|$. The equations give $|F(x) - G(x)| \le D/2$ for each $x$ in $[0, 1]$, so $D \le D/2$, and $D = 0$. Both functions are $0$ for $x < 0$ and $1$ for $x \ge 1$.

*Part 4.* Let $C_k$ be the sum of the first $k$ terms of @eq:pspace-cantor-sum, so $|C - C_k| \le 3^{-k}$. The terms are independent, with means $3^{-j}$ and variances $4 \cdot \tfrac14 \cdot 9^{-j} = 9^{-j}$. So $\mathbb{E}[C_k] = \sum_{j \le k} 3^{-j}$ and $\operatorname{Var}(C_k) = \sum_{j \le k} 9^{-j}$, by P1, @thm:variance-of-sum. Since $C_k \to C$ uniformly and all the values lie in $[0, 1]$, the means and the second moments converge. The limits are $\sum_j 3^{-j} = 1/2$ and $\sum_j 9^{-j} = 1/8$.

By parts 1 and 2, the Cantor law has no atoms and lives on the null set $K$, so it is singular continuous.
:::

::: pitfall pit:pspace-continuous-not-density (A continuous distribution function need not have a density)
P1 called a law continuous when it had a density. A continuous distribution function is not enough for that. The Cantor function is continuous, and its derivative is $0$ at each point outside $K$, so almost everywhere. If the Cantor law had a density $f$, then $\mathbb{P}(C \in K) = \int_K f \, d\lambda = 0$, since $\lambda(K) = 0$. This is false by part 1. So you cannot get the law back from the derivative of $F$ here: the integral of $F'$ is $0$, not $F$.
:::

## The Lebesgue decomposition

The three kinds of @def:pspace-singular-law are the only ones. @fig:pspace-three-laws shows the parts of the mixed law of @ex:pspace-mixed-simulation.

::: figure fig:pspace-three-laws {fig=p3-pspace-three-laws width=1.0 panels=4}
The mixed law and its three parts. (a) The discrete part: a jump of $0.3$ at $x = 1$. (b) The absolutely continuous part: a ramp of slope $0.2$ on $[0, 2]$. (c) The singular continuous part: $0.3$ times the Cantor function, moved to $[2, 3]$. (d) Their sum $F$, with $F(1-) = 0.2$, $F(1) = 0.5$, $F(2) = 0.7$ and $F(2.25) = 0.8$.
:::

::: theorem thm:pspace-lebesgue-decomposition-law (Lebesgue decomposition of a law)
Each probability $\mu$ on the Borel sets of $\mathbb{R}$ is a sum
$$ \mu = \mu_d + \mu_{ac} + \mu_{sc} $$ {#eq:pspace-decomposition}
of three measures: $\mu_d$ discrete, $\mu_{ac}$ absolutely continuous, and $\mu_{sc}$ singular continuous. The three measures are unique.
:::

::: proof
We prove that the parts exist. @exr:pspace-decomposition-unique asks for the uniqueness.

*The discrete part.* Let $A$ be the countable set of atoms of $\mu$. Put $\mu_d(B) = \mu(B \cap A)$ and $\nu = \mu - \mu_d$, so $\nu(B) = \mu(B \setminus A)$. Then $\mu_d$ is discrete, and $\nu$ is a finite measure with no atoms.

*A density with respect to a larger measure.* Let $\gamma$ be the standard normal law, with the density $e^{-x^2/2} / \sqrt{2 \pi} > 0$. A Borel set has $\gamma(B) = 0$ exactly when $\lambda(B) = 0$. Put $\rho = \nu + \gamma$, a finite measure. If $\rho(B) = 0$, then $\nu(B) = 0$. So the Radon-Nikodym theorem (N6, @thm:radn-radon-nikodym) gives a Borel $h \ge 0$ with $\nu(B) = \int_B h \, d\rho$ for all $B$. Since $\nu(B) \le \rho(B)$ for all $B$, we can take $0 \le h \le 1$.

*The singular part.* Let $S = \{ h = 1 \}$. Then $\nu(S) = \int_S h \, d\rho = \rho(S) = \nu(S) + \gamma(S)$, so $\gamma(S) = 0$, and $\lambda(S) = 0$. Put $\mu_{sc}(B) = \nu(B \cap S)$. It has no atoms, since $\nu$ has none, and it lives on the null set $S$.

*The absolutely continuous part.* Put $\mu_{ac}(B) = \nu(B \setminus S)$. Let $\lambda(B) = 0$ and $B' = B \setminus S$. Then $\gamma(B') = 0$, and
$$ \nu(B') = \int_{B'} h \, d\nu + \int_{B'} h \, d\gamma = \int_{B'} h \, d\nu . $$
So $\int_{B'} (1 - h) \, d\nu = 0$. Since $1 - h > 0$ on $B'$, this gives $\nu(B') = 0$. So $\mu_{ac}$ is absolutely continuous, and $\mu = \mu_d + \mu_{ac} + \mu_{sc}$.
:::

The trick of adding $\gamma$ to $\nu$ comes from von Neumann's proof of the Radon-Nikodym theorem. It turns a question about two measures into one Radon-Nikodym derivative. The same proof works for laws on $\mathbb{R}^n$, with the standard normal law of $\mathbb{R}^n$ as $\gamma$.

::: example ex:pspace-mixed-parts (The parts of the mixed law)
For the mixed law, $\mu_d$ is the mass $0.3$ at $1$. The part $\mu_{ac}$ has the density $0.2$ on $[0, 2]$. The part $\mu_{sc}$ is $0.3$ times the Cantor law moved to $[2, 3]$, and it lives on the null set $2 + K$. You can read the parts from $F$. The jump $F(1) - F(1-) = 0.5 - 0.2 = 0.3$ is the atom. The slope $0.2$ on $(0, 2)$ is the density. The rise $F(3) - F(2) = 0.3$ happens on $2 + K$, where $F$ has no slope.
:::

::: check chk:pspace-line
1. For the mixed law, find $\mathbb{P}(X < 1)$, $\mathbb{P}(X \le 1)$ and $\mathbb{P}(2 \le X \le 2.25)$.
2. The point $3/4$ is $0.202020\ldots$ in base $3$. Use @alg:pspace-cantor to find the Cantor function at $3/4$.
3. Let $C$ have the Cantor law. Which of the three kinds is the law of $C/2$? The law of $1 - C$?
:::
