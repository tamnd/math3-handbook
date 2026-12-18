---
title: Product measures and existence
---

Independence is a property of the joint law. For two random variables it says that the joint law is the product of the two laws, and products of measures are the subject of N6, Chapter 7. This section joins the two languages, and it asks which independent families exist.

::: example ex:indep-diagonal (A product law and a diagonal law)
Let $X$ and $Y$ be independent and uniform on $(0, 1)$. The pair $(X, Y)$ is uniform on the unit square: its law gives each rectangle $(a, b] \times (c, d]$ the probability $(b - a)(d - c)$, which is its area. So $\mathbb{P}(X + Y \le 1) = \frac12$, the area of a triangle, and
$$ \mathbb{E}[XY] = \int_0^1 \int_0^1 xy \, dx \, dy = \frac12 \cdot \frac12 = \frac14 . $$
Now put $Y' = X$. Then $Y'$ is again uniform on $(0, 1)$, but the pair $(X, Y')$ lies on the diagonal of the square, a set of area $0$. Its law is not the product of the two uniform laws, $\mathbb{P}(X + Y' \le 1) = \mathbb{P}(X \le \frac12) = \frac12$ by chance, and $\mathbb{E}[XY'] = \mathbb{E}[X^2] = \frac13$. The two pairs have the same marginal laws and different joint laws.
:::

## The law of an independent pair

Let $X$ be a random element of $(E, \mathcal{E})$ and $Y$ a random element of $(G, \mathcal{G})$, on one probability space. The pair $(X, Y)$ is a random element of $E \times G$ with the product σ-algebra $\mathcal{E} \otimes \mathcal{G}$ of N6 (@def:fub-product-sigma). Its law $\mu_{(X, Y)}$ is the joint law, and the product measure $\mu_X \otimes \mu_Y$ is the measure of N6, @def:fub-product-measure.

::: proposition prop:indep-product-law (Independence is a product law)
The random elements $X$ and $Y$ are independent if and only if $\mu_{(X, Y)} = \mu_X \otimes \mu_Y$ on $\mathcal{E} \otimes \mathcal{G}$. The same holds for $n$ random elements $X_1, \ldots, X_n$ and the product of their $n$ laws.
:::

::: proof
For a rectangle $B \times C$ with $B \in \mathcal{E}$ and $C \in \mathcal{G}$,
$$ \mu_{(X, Y)}(B \times C) = \mathbb{P}(X \in B, Y \in C), \qquad (\mu_X \otimes \mu_Y)(B \times C) = \mathbb{P}(X \in B) \, \mathbb{P}(Y \in C) . $$
If the two laws are equal, these two numbers are equal for all $B$ and $C$, and this is the independence of $\sigma(X)$ and $\sigma(Y)$. Conversely, if $X$ and $Y$ are independent, the two probabilities agree on the rectangles. The rectangles form a π-system that generates $\mathcal{E} \otimes \mathcal{G}$, so the two probabilities agree on $\mathcal{E} \otimes \mathcal{G}$ by @thm:pspace-law-unique. The proof for $n$ factors is the same, with the boxes $B_1 \times \cdots \times B_n$.
:::

The proposition turns each question about an independent pair into a question about a product measure. Then Tonelli's and Fubini's theorems of N6 (@thm:fub-tonelli, @thm:fub-fubini) compute the means as iterated integrals. P1 proved the next result by an approximation with discrete variables (@thm:expectation-product-independent). Here is a second proof, from the product law and Fubini's theorem.

::: proposition prop:indep-mean-product (The mean of a product)
Let $X$ and $Y$ be independent real random variables.

1. If $X, Y \ge 0$, then $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$, with values in $[0, \infty]$.
2. If $X$ and $Y$ are integrable, then $XY$ is integrable and $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$.
3. If $f$ and $g$ are Borel functions with $f(X)$ and $g(Y)$ integrable, then $\mathbb{E}[f(X) g(Y)] = \mathbb{E}[f(X)] \, \mathbb{E}[g(Y)]$.
:::

::: proof
By the change of variables formula (@thm:pexp-change-variables) for the pair $(X, Y)$ and the function $h(x, y) = xy$, and by @prop:indep-product-law,
$$ \mathbb{E}[XY] = \int_{\mathbb{R}^2} xy \, d\mu_{(X, Y)}(x, y) = \int_{\mathbb{R}^2} xy \, d(\mu_X \otimes \mu_Y)(x, y) . $$
For part 1 the integrand is nonnegative on the support of the product law, and Tonelli's theorem gives $\int \big( \int xy \, d\mu_Y(y) \big) d\mu_X(x) = \int x \, \mathbb{E}[Y] \, d\mu_X(x) = \mathbb{E}[X] \, \mathbb{E}[Y]$. For part 2, part 1 applied to $|X|$ and $|Y|$ gives $\mathbb{E}|XY| = \mathbb{E}|X| \, \mathbb{E}|Y| < \infty$. So $xy$ is integrable for the product law, and Fubini's theorem gives the same iterated integral. Part 3 is part 2 for the variables $f(X)$ and $g(Y)$, which are independent, since $\sigma(f(X)) \subseteq \sigma(X)$ and $\sigma(g(Y)) \subseteq \sigma(Y)$.
:::

In @ex:indep-diagonal the pair $(X, Y')$ has $\mathbb{E}[XY'] = \frac13 \ne \frac14$, so $X$ and $Y'$ are not independent. The converse of part 2 is false: $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ says only that $X$ and $Y$ are uncorrelated. Part 3 for all bounded $f$ and $g$ is equivalent to independence, since the indicators $f = \mathbf{1}_B$ and $g = \mathbf{1}_C$ give the product rule.

## Independent sequences exist

The strong law, the 0-1 laws and the random series of the next chapter all start from a sequence $X_1, X_2, \ldots$ of independent random variables with given laws. Such a sequence exists. Chapter 1 built it on $[0, 1)$ with Lebesgue measure (part 2 of @prop:pspace-quantile-sample). It deals the binary digits of one uniform number to infinitely many players, and each player turns its digits into a variable by the quantile transform.

N6 gives a second construction with the infinite product of probabilities (@prop:fub-independent-sequences). For laws $\mu_1, \mu_2, \ldots$ on $\mathbb{R}$ there is one probability $\bigotimes_n \mu_n$ on $\mathbb{R}^{\mathbb{N}}$ with the product σ-algebra, for which the coordinates $x \mapsto x_n$ are independent and $x_n$ has the law $\mu_n$. It gives each box $B_1 \times \cdots \times B_n \times \mathbb{R} \times \mathbb{R} \times \cdots$ the probability $\mu_1(B_1) \cdots \mu_n(B_n)$. By @thm:pspace-law-unique each independent sequence with these laws has the law $\bigotimes_n \mu_n$. So the two constructions give the same law.

Many sequences in probability are not independent: the positions of a random walk, the states of a Markov chain, the values of Brownian motion at many times. Each is given by its finite-dimensional laws, as in Chapter 1. The question is which families of finite-dimensional laws come from one random sequence. Kolmogorov's answer is the extension theorem.

::: theorem thm:indep-kolmogorov-extension (Kolmogorov's extension theorem)
For each $n \ge 1$ let $\nu_n$ be a probability on $\mathbb{R}^n$ with the Borel sets. Suppose that the family is consistent: for each $n$ and each Borel set $B \subseteq \mathbb{R}^n$,
$$ \nu_{n+1}(B \times \mathbb{R}) = \nu_n(B) . $$
Then there is exactly one probability $\nu$ on $\mathbb{R}^{\mathbb{N}}$ with the product σ-algebra such that $\nu(B \times \mathbb{R} \times \mathbb{R} \times \cdots) = \nu_n(B)$ for each $n$ and each Borel set $B \subseteq \mathbb{R}^n$.
:::

We do not prove the theorem here. Uniqueness follows from @thm:pspace-law-unique, since the cylinders $B \times \mathbb{R} \times \cdots$ form a π-system. The existence is the hard part: $\nu$ is defined on the cylinders by the formula of the theorem, and the extension theorem of Carathéodory (N6, Chapter 3) needs countable additivity on the cylinders. The proof of this uses that a Borel probability on $\mathbb{R}^n$ is inner regular, with compact sets. P4, Chapter 1 proves the theorem for laws on Polish spaces and for index sets other than $\mathbb{N}$. For product laws, $\nu_n = \mu_1 \otimes \cdots \otimes \mu_n$, the theorem gives the infinite product of N6.

::: example ex:indep-markov-consistent (The laws of a random walk are consistent)
Let $\nu_n$ be the law of $(S_1, \ldots, S_n)$ for a simple random walk with steps $\pm 1$, each with probability $\frac12$: $\nu_n$ gives each path $(s_1, \ldots, s_n)$ with steps $\pm 1$ from $s_0 = 0$ the probability $2^{-n}$. The consistency holds: a path of length $n$ has exactly two extensions to length $n + 1$, each with probability $2^{-n-1}$. Here the extension theorem is not needed, since $S_n = X_1 + \cdots + X_n$ with independent steps. For a Markov chain the laws $\nu_n$ are given by a product of transition probabilities, and the consistency is the fact that each row of the matrix sums to $1$. Chapter 12 uses this.
:::

::: check chk:indep-products
1. Let $X$ and $Y$ be independent and exponential with mean $1$. Compute $\mathbb{P}(X \le Y)$ as an integral against the product law.
2. Let $X$ be uniform on $\{-1, 0, 1\}$ and $Y = X^2$. Show that $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$, and that $X$ and $Y$ are not independent.
3. Let $\nu_1$ be the uniform law on $[0, 1]$, and $\nu_2$ the uniform law on the diagonal $\{(t, t) : 0 \le t \le 1\}$. Do they satisfy the consistency condition for $n = 1$? Which random sequence do they start?
:::
