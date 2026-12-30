---
title: Conditional independence
---

A machine makes coins, and each coin has its own bias $U$, uniform on $(0, 1)$. Take one coin and toss it again and again. The Go function `BiasRuns` simulates $10^6$ coins with seed $1$, and tosses each six times. Each toss is a head with the probability $\frac12$. The first two tosses are both heads in the fraction $0.33278$ of the runs, not $\frac14$. Among the runs whose first five tosses are heads, the sixth toss is a head in the fraction $0.85673$. So the tosses are not independent: heads make the next head more likely. Given the bias, they are independent. This section makes "independent given the information" precise.

::: definition def:cexp-conditional-independence (Conditional independence)
Let $\mathcal{A}$, $\mathcal{B}$ and $\mathcal{G}$ be σ-algebras in $\mathcal{F}$. Then $\mathcal{A}$ and $\mathcal{B}$ are **conditionally independent** given $\mathcal{G}$ if
$$ \mathbb{P}(A \cap B \mid \mathcal{G}) = \mathbb{P}(A \mid \mathcal{G}) \, \mathbb{P}(B \mid \mathcal{G}) \qquad \text{for all } A \in \mathcal{A}, \ B \in \mathcal{B} . $$
Random elements are conditionally independent given $\mathcal{G}$ when their σ-algebras are. For more than two σ-algebras, require the product rule for each finite subfamily.
:::

::: lean def:cexp-conditional-independence
:::

For $\mathcal{G} = \{\emptyset, \Omega\}$ this is independence. A second form says that once $\mathcal{G}$ is known, $\mathcal{B}$ adds nothing about $\mathcal{A}$.

::: proposition prop:cexp-ci-forms (A second form of conditional independence)
$\mathcal{A}$ and $\mathcal{B}$ are conditionally independent given $\mathcal{G}$ if and only if
$$ \mathbb{P}\big(A \bigm| \sigma(\mathcal{G}, \mathcal{B})\big) = \mathbb{P}(A \mid \mathcal{G}) \qquad \text{for all } A \in \mathcal{A} . $$
:::

::: proof
Suppose the formula holds. For $A \in \mathcal{A}$ and $B \in \mathcal{B}$ the tower rule and taking out what is known give
$$ \mathbb{P}(A \cap B \mid \mathcal{G}) = \mathbb{E}\big[\mathbf{1}_B \, \mathbb{P}(A \mid \sigma(\mathcal{G}, \mathcal{B})) \bigm| \mathcal{G}\big] = \mathbb{E}\big[\mathbf{1}_B \, \mathbb{P}(A \mid \mathcal{G}) \bigm| \mathcal{G}\big] = \mathbb{P}(A \mid \mathcal{G}) \, \mathbb{P}(B \mid \mathcal{G}) . $$
Conversely, suppose the product rule, and fix $A \in \mathcal{A}$. The variable $Y = \mathbb{P}(A \mid \mathcal{G})$ is $\sigma(\mathcal{G}, \mathcal{B})$-measurable. For $G \in \mathcal{G}$ and $B \in \mathcal{B}$,
$$ \mathbb{E}[Y \mathbf{1}_{G \cap B}] = \mathbb{E}\big[Y \mathbf{1}_G \, \mathbb{P}(B \mid \mathcal{G})\big] = \mathbb{E}\big[\mathbf{1}_G \, \mathbb{P}(A \cap B \mid \mathcal{G})\big] = \mathbb{P}(A \cap B \cap G) . $$
The first step conditions on $\mathcal{G}$ inside the expectation, and the second is the product rule. The sets $G \cap B$ form a π-system that contains $\Omega$ and generates $\sigma(\mathcal{G}, \mathcal{B})$. As in the proof of @prop:cexp-independent, @thm:pspace-law-unique extends the equality $\mathbb{E}[Y \mathbf{1}_C] = \mathbb{P}(A \cap C)$ to all $C \in \sigma(\mathcal{G}, \mathcal{B})$, when $\mathbb{P}(A) > 0$. If $\mathbb{P}(A) = 0$, both sides of the formula are $0$.
:::

::: lean prop:cexp-ci-forms
:::

## The coin with a random bias

Let $U$ be uniform on $(0, 1)$, and let $X_1, X_2, \ldots$ take the values $0$ and $1$, with
$$ \mathbb{P}(X_1 = x_1, \ldots, X_n = x_n \mid U) = U^{k} (1 - U)^{n - k} , \qquad k = x_1 + \cdots + x_n , $$ {#eq:cexp-bias-model}
for each $n$ and each $x \in \{0, 1\}^n$. Such a sequence exists. Take independent uniform $U, V_1, V_2, \ldots$, and put $X_i = \mathbf{1}\{V_i < U\}$. For a Borel set $B$, the product law of $(U, V_1, \ldots, V_n)$ (@prop:indep-product-law) and Tonelli's theorem (N6, @thm:fub-tonelli) give $\mathbb{P}(X_1 = x_1, \ldots, X_n = x_n, U \in B) = \int_B u^k (1 - u)^{n - k} \, du$, which is @eq:cexp-bias-model. By @eq:cexp-bias-model, the $X_i$ are conditionally independent given $\sigma(U)$, each a head with the probability $U$.

::: proposition prop:cexp-random-bias (The coin with a random bias) {lean="none: this library has not defined the model of coins that are independent given the random bias yet"}
Let $S_n = X_1 + \cdots + X_n$.

1. $\mathbb{P}(X_1 = x_1, \ldots, X_n = x_n) = \dfrac{k! \, (n - k)!}{(n + 1)!}$ with $k = x_1 + \cdots + x_n$. So the law of $(X_1, \ldots, X_n)$ depends only on $k$, and $\mathbb{P}(S_n = k) = \frac{1}{n + 1}$ for $k = 0, \ldots, n$.
2. $\mathbb{P}(X_1 = X_2 = 1) = \frac13$, so $X_1$ and $X_2$ are not independent.
3. $\mathbb{P}(X_{n+1} = 1 \mid X_1, \ldots, X_n) = \dfrac{S_n + 1}{n + 2}$.
4. Given $X_1, \ldots, X_n$, the law of $U$ has the density $\dfrac{(n + 1)!}{S_n! \, (n - S_n)!} \, u^{S_n} (1 - u)^{n - S_n}$ on $(0, 1)$: the beta law with the parameters $S_n + 1$ and $n - S_n + 1$.
:::

::: proof
1. Take expectations in @eq:cexp-bias-model, and use the beta integral $\int_0^1 u^k (1 - u)^{n - k} \, du = \frac{k! \, (n - k)!}{(n + 1)!}$. There are $\binom{n}{k}$ sequences with $k$ ones, and $\binom{n}{k} \frac{k! (n - k)!}{(n + 1)!} = \frac{1}{n + 1}$.

2. This is part 1 with $n = k = 2$. Since $\mathbb{P}(X_1 = 1) = \frac12$, the product rule would give $\frac14$.

3. The variable $(X_1, \ldots, X_n)$ is discrete. By part 1, on the event $\{X_1 = x_1, \ldots, X_n = x_n\}$ with $k$ ones the conditional probability is
$$ \frac{(k + 1)! \, (n - k)!/(n + 2)!}{k! \, (n - k)!/(n + 1)!} = \frac{k + 1}{n + 2} . $$

4. For $t \in (0, 1)$, @eq:cexp-defining with $G = \{U \le t\}$ and @eq:cexp-bias-model give $\mathbb{P}(U \le t, X_1 = x_1, \ldots, X_n = x_n) = \int_0^t u^k (1 - u)^{n - k} \, du$. Divide by part 1.
:::

The simulation agrees: $\frac13$ against $0.33278$, and $\frac{6}{7} = 0.85714$ against $0.85673$. Part 3 is the rule of succession of Laplace, who used it to compute the probability that the sun rises tomorrow [@laplace1814]. By part 1 the law of $(X_1, \ldots, X_n)$ does not change when the tosses are permuted. @exr:cexp-exchangeable takes this up.

@fig:cexp-random-bias shows both sides of the story. The fraction of heads in a run settles at the bias of the coin, which differs from run to run. Given the tosses, the law of the bias concentrates near that fraction.

::: figure fig:cexp-random-bias {fig=p3-cexp-random-bias width=1.0 panels=2}
Coins with a uniform random bias. (a) The fraction of heads $S_n/n$ against $n$ for five coins, with the bias of each coin dashed. The limits differ, so the tosses are not independent. (b) The density of the conditional law of $U$ given the tosses of one coin, after $0$, $5$ and $50$ tosses (part 4 of @prop:cexp-random-bias). The dashed line is the bias of the coin.
:::

## The Markov property

Conditional independence is the language of the Markov property. Let $(X_n)$ be a Markov chain on a countable set $S$ with the transition matrix $P$ (P1, @def:markov-chain), and let $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$. The partition of $\Omega$ by the values of $(X_0, \ldots, X_n)$ generates $\mathcal{F}_n$, and on each cell of positive probability, @eq:markov-property gives $\mathbb{P}(X_{n+1} = j \mid \mathcal{F}_n) = P(X_n, j)$. The right side is $\sigma(X_n)$-measurable, so by the tower rule it is also $\mathbb{P}(X_{n+1} = j \mid X_n)$. Now, for $n \ge 1$, @prop:cexp-ci-forms with $\mathcal{G} = \sigma(X_n)$ and $\mathcal{B} = \mathcal{F}_{n-1}$ says that the next state is conditionally independent of the past given the present. Chapter 12 extends this to the whole future.

::: check chk:cexp-conditional-independence
1. Show that any $\mathcal{A}$ and $\mathcal{B}$ are conditionally independent given $\mathcal{G} = \mathcal{F}$.
2. For the coin with a random bias, find $\mathbb{P}(S_3 = 3)$ and $\mathbb{P}(X_4 = 1 \mid S_3 = 3)$.
3. In part 3 of @prop:cexp-random-bias, what is the probability of a head after $n$ tosses that were all heads, as $n \to \infty$?
:::
