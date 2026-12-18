---
title: "Link: independence and infinite products"
---

P1 used sequences of independent random variables from its second chapter on, and it promised that they exist. This section builds them on $[0, 1)$ with Lebesgue measure, from the binary digits of one number. The later chapters do not depend on it.

## Independence as a product {#sec:fub-probability link=P1}

### The joint law of independent variables

Let $X_1, \dots, X_n$ be random variables with the laws $\mu_1, \dots, \mu_n$ (@def:distribution). The law of the random vector $(X_1, \dots, X_n)$ (@def:random-vector) is the measure $B \mapsto \mathbb{P}((X_1, \dots, X_n) \in B)$ on $\mathcal{B}(\mathbb{R}^n)$. By @def:independent-random-variables, the variables are independent exactly when this law gives each box $B_1 \times \cdots \times B_n$ of Borel sets the value $\mu_1(B_1) \cdots \mu_n(B_n)$. The product measure $\mu_1 \otimes \cdots \otimes \mu_n$, built one factor at a time, does the same. These boxes form a π-system that generates $\mathcal{B}(\mathbb{R}^n)$ (@prop:fub-borel-plane). So by @thm:salg-uniqueness, $X_1, \dots, X_n$ are independent if and only if their joint law is $\mu_1 \otimes \cdots \otimes \mu_n$.

Tonelli's and Fubini's theorems then compute expectations. For independent $X$ and $Y$ and Borel functions $g, h \ge 0$, the change of variable of @prop:lint-translation and Tonelli's theorem give
$$ \mathbb{E}[g(X) h(Y)] = \int\!\!\int g(x) h(y) \, d\mu_X(x) \, d\mu_Y(y) = \mathbb{E}[g(X)] \, \mathbb{E}[h(Y)] . $$
This is @thm:expectation-product-independent again, with a proof that needs no rounding functions as in P1.

### The binary digits are independent

For $x \in [0, 1)$, let $d_k(x) = \lfloor 2^k x \rfloor - 2 \lfloor 2^{k-1} x \rfloor$ be its $k$-th binary digit, so that $x = \sum_k d_k(x) 2^{-k}$. This is the expansion that does not end in $1, 1, 1, \dots$. @fig:fub-binary-digits draws the first three digits.

::: figure fig:fub-binary-digits {fig=n6-fub-binary-digits width=0.95}
The digits $d_1$, $d_2$ and $d_3$ as functions on $[0, 1)$. The digit $d_k$ is $0$ and $1$ in turn on the intervals of length $2^{-k}$. The set where $d_1 = a_1$, $d_2 = a_2$ and $d_3 = a_3$ is one interval of length $\frac18$, for each choice of the three digits.
:::

::: theorem thm:fub-binary-digits (The digits are fair coins)
Under Lebesgue measure $m$ on $[0, 1)$, the digits $d_1, d_2, \dots$ are independent random variables, and $m\{d_k = 1\} = \frac12$ for every $k$.
:::

::: proof
For digits $a_1, \dots, a_n \in \{0, 1\}$, the set $\{d_1 = a_1, \dots, d_n = a_n\}$ is the interval $[s, s + 2^{-n})$ with $s = \sum_{k \le n} a_k 2^{-k}$. So its measure is $2^{-n}$. Summing over the digits $a_k$ that we do not fix, we get $m\{d_k = a\} = \frac12$, and for any $k_1 < \dots < k_j \le n$
$$ m\{d_{k_1} = a_{k_1}, \dots, d_{k_j} = a_{k_j}\} = 2^{n - j} \cdot 2^{-n} = 2^{-j} = \prod_{i \le j} m\{d_{k_i} = a_{k_i}\} . $$
For variables with values in $\{0, 1\}$ this is independence.
:::

So Lebesgue measure on $[0, 1)$ is a model of infinite tossing of a fair coin. The map $x \mapsto (d_1(x), d_2(x), \dots)$ carries $m$ to the probability of @thm:cp-coin-tossing for $p = \frac12$.

### Infinitely many independent variables

To get many uniform numbers from one, deal out its digits. Each $r \ge 1$ is $r = 2^i (2j + 1)$ for exactly one pair $i, j \ge 0$. Give the digit $d_r$ to the number $U_i$, as its digit number $j + 1$:
$$ U_i = \sum_{j \ge 0} d_{2^i (2j + 1)} \, 2^{-(j + 1)}, \qquad i = 0, 1, 2, \dots $$
So $U_0$ takes the digits $d_1, d_3, d_5, \dots$, $U_1$ takes $d_2, d_6, d_{10}, \dots$, and $U_2$ takes $d_4, d_{12}, d_{20}, \dots$.

::: algorithm alg:fub-digits (Independent uniform numbers from the digits of one)
1. given the digits $d_1, d_2, \dots$, a number $k$ of outputs and a number $b$ of digits for each
2. for $i = 0, \dots, k - 1$
3. | set $U_i = \sum_{j < b} d_{2^i (2j + 1)} 2^{-(j + 1)}$
4. return $U_0, \dots, U_{k-1}$
:::

```go file=examples/N6/fubini/fubini.go region=digits
u := make([]float64, k)
for i := 0; i < k; i++ {
    w := 0.5
    for j := 0; j < b; j++ {
        r := (1 << i) * (2*j + 1) // the digit d_r goes to U_i
        u[i] += float64(d[r-1]) * w
        w /= 2
    }
}
return u
```

The tests of the package check that each digit is used at most once. Over $20\,000$ streams of random digits, they also check that $U_0, \dots, U_3$ have means within $0.01$ of $\frac12$, second moments within $0.01$ of $\frac13$, and correlations below $0.03$.

::: proposition prop:fub-independent-sequences
Let $F_1, F_2, \dots$ be distribution functions. On $([0, 1), \mathcal{B}, m)$ there are independent random variables $X_1, X_2, \dots$ such that $X_i$ has the distribution function $F_i$.
:::

::: proof
Each $U_i$ is a limit of step functions, so it is measurable. Fix $n$ and dyadic intervals $I_0, \dots, I_n$ of length $2^{-b}$. Outside a null set, $U_i \in I_i$ says exactly which values the first $b$ digits of $U_i$ take. The null set is where the digits of some $U_i$ end in $1, 1, 1, \dots$. These are $n + 1$ conditions on $(n + 1) b$ different digits. By @thm:fub-binary-digits,
$$ m\{U_0 \in I_0, \dots, U_n \in I_n\} = 2^{-(n + 1) b} = m(I_0) \cdots m(I_n) . $$
The boxes $I_0 \times \cdots \times I_n$ of dyadic intervals, with the empty set, form a π-system that generates the Borel sets of $[0, 1)^{n+1}$. So by @thm:salg-uniqueness the joint law of $U_0, \dots, U_n$ is $m \otimes \cdots \otimes m$. Each $U_i$ is uniform, and $U_0, U_1, \dots$ are independent. Last, let $G_i$ be the quantile function of $F_i$, and put $X_i = G_i(U_{i-1})$, with $X_i = 0$ on the null set where $U_{i-1} \notin (0, 1)$. Then $X_i$ has the law $F_i$ by @prop:omeas-quantile. The $X_i$ are independent, since $\{X_i \in B\} = \{U_{i-1} \in G_i^{-1}(B)\}$ and $G_i^{-1}(B)$ is a Borel set.
:::

Let each $F_i$ be the distribution function of a coin with $\mathbb{P}(1) = p$. The map $x \mapsto (X_1(x), X_2(x), \dots)$ carries $m$ to a probability on $\{0, 1\}^{\mathbb{N}_{\ge 1}}$ with the values of @thm:cp-coin-tossing. So the model of infinite coin tossing exists for each $p$. Its uniqueness follows from @thm:salg-uniqueness, since the sets $[a_1 \dots a_n]$ with the empty set form a π-system.

### The tail formula

::: proposition prop:fub-tail-formula
Let $X \ge 0$ be a random variable. Then, in $[0, \infty]$,
$$ \mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t) \, dt . $$
:::

::: proof
This is the layer-cake formula @eq:fub-layer-cake for the finite measure $\mathbb{P}$.
:::

Chapter 6 proved part 1 of @prop:tail-formula. Now part 2 holds for every $X \ge 0$, with or without a density.

::: check chk:fub-link-p1
1. Which digits of $x$ make up $U_3$? Find the first three.
2. Let $x = 0.1011\,0110\ldots$ in binary. Find the first two digits of $U_0$ and of $U_1$.
3. Let $X$ be uniform on $\{1, 2, 3\}$. Check @prop:fub-tail-formula.
:::
