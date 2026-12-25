---
title: The four functions theorem
---

Harris's inequality compares $\mathcal{A} \cap \mathcal{B}$ with $\mathcal{A}$ and $\mathcal{B}$. For families that are not monotone, other families take its place. For two families $\mathcal{A}, \mathcal{B}$ of subsets of $[n]$ let
$$ \mathcal{A} \vee \mathcal{B} = \{ S \cup T : S \in \mathcal{A}, \ T \in \mathcal{B} \} , \qquad \mathcal{A} \wedge \mathcal{B} = \{ S \cap T : S \in \mathcal{A}, \ T \in \mathcal{B} \} , $$
the family of the *joins* and the family of the *meets*. For a function $\varphi \colon \mathcal{P}([n]) \to [0, \infty)$ and a family $\mathcal{A}$ write $\varphi(\mathcal{A}) = \sum_{S \in \mathcal{A}} \varphi(S)$, as for measures.

## The theorem

The proof of the theorem below rests on the case of one point, where each function has two values.

::: lemma lem:corr-four-one (The case of one point)
Let $\alpha_j, \beta_j, \gamma_j, \delta_j \ge 0$ for $j = 0, 1$, with
$$ \alpha_0 \beta_0 \le \gamma_0 \delta_0 , \quad \alpha_0 \beta_1 \le \gamma_1 \delta_0 , \quad \alpha_1 \beta_0 \le \gamma_1 \delta_0 , \quad \alpha_1 \beta_1 \le \gamma_1 \delta_1 . $$
Then $(\alpha_0 + \alpha_1)(\beta_0 + \beta_1) \le (\gamma_0 + \gamma_1)(\delta_0 + \delta_1)$.
:::

::: proof
Let $a = \alpha_0 \beta_0$, $b = \alpha_1 \beta_1$, $c = \alpha_0 \beta_1$ and $d = \alpha_1 \beta_0$, so that $ab = cd$ and the left side is $a + b + c + d$. Let $x = \gamma_1 \delta_0$. If $x = 0$, then $c = d = 0$, and the left side is $a + b \le \gamma_0 \delta_0 + \gamma_1 \delta_1$, which is at most the right side.

Let $x > 0$. Then $\gamma_1 > 0$ and $\delta_0 > 0$, and $\gamma_0 \delta_1 = (\gamma_0 \delta_0)(\gamma_1 \delta_1)/x \ge ab/x$. So the right side is
$$ \gamma_0 \delta_0 + \gamma_1 \delta_1 + \gamma_1 \delta_0 + \gamma_0 \delta_1 \ge a + b + x + \frac{ab}{x} = a + b + x + \frac{cd}{x} . $$
Since $c \le x$ and $d \le x$, we have $x + cd/x - c - d = (x - c)(x - d)/x \ge 0$. So the right side is at least $a + b + c + d$.
:::

::: lean lem:corr-four-one
:::

The **four functions theorem** of Ahlswede and Daykin, also called the Ahlswede-Daykin inequality, turns an inequality at each pair of sets into an inequality for each pair of families.

::: theorem thm:corr-four-functions (The four functions theorem)
Let $n \ge 0$, and let $\alpha, \beta, \gamma, \delta \colon \mathcal{P}([n]) \to [0, \infty)$ satisfy
$$ \alpha(S) \, \beta(T) \le \gamma(S \cup T) \, \delta(S \cap T) \qquad \text{for all } S, T \subseteq [n] . $$ {#eq:corr-four-hyp}
Then for all families $\mathcal{A}, \mathcal{B}$ of subsets of $[n]$,
$$ \alpha(\mathcal{A}) \, \beta(\mathcal{B}) \le \gamma(\mathcal{A} \vee \mathcal{B}) \, \delta(\mathcal{A} \wedge \mathcal{B}) . $$ {#eq:corr-four}
:::

::: proof
The plan: reduce to $\mathcal{A} = \mathcal{B} = \mathcal{P}([n])$, and then use induction on $n$ with @lem:corr-four-one.

First the reduction. Let $\alpha' = \alpha \, \mathbf{1}_{\mathcal{A}}$, $\beta' = \beta \, \mathbf{1}_{\mathcal{B}}$, $\gamma' = \gamma \, \mathbf{1}_{\mathcal{A} \vee \mathcal{B}}$ and $\delta' = \delta \, \mathbf{1}_{\mathcal{A} \wedge \mathcal{B}}$. These satisfy @eq:corr-four-hyp. If $S \notin \mathcal{A}$ or $T \notin \mathcal{B}$, the left side is $0$. Otherwise $S \cup T \in \mathcal{A} \vee \mathcal{B}$ and $S \cap T \in \mathcal{A} \wedge \mathcal{B}$, so both sides keep their values. Now @eq:corr-four for $\alpha, \beta, \gamma, \delta, \mathcal{A}, \mathcal{B}$ is the case $\mathcal{A} = \mathcal{B} = \mathcal{P}([n])$ for $\alpha', \beta', \gamma', \delta'$.

So we prove $\alpha(\mathcal{P}([n])) \, \beta(\mathcal{P}([n])) \le \gamma(\mathcal{P}([n])) \, \delta(\mathcal{P}([n]))$ by induction on $n$. For $n = 0$ this is @eq:corr-four-hyp for $S = T = \emptyset$. Let $n \ge 1$. For each $\varphi \in \{\alpha, \beta, \gamma, \delta\}$ and $S \subseteq [n - 1]$ let $\varphi^*(S) = \varphi(S) + \varphi(S \cup \{n\})$. Then $\varphi^*(\mathcal{P}([n - 1])) = \varphi(\mathcal{P}([n]))$, and by the induction hypothesis it suffices to show @eq:corr-four-hyp for $\alpha^*, \beta^*, \gamma^*, \delta^*$ on $\mathcal{P}([n - 1])$.

Fix $S, T \subseteq [n - 1]$, and write $S + n$ for $S \cup \{n\}$. Apply @lem:corr-four-one with $\alpha_0, \alpha_1$ the values of $\alpha$ at $S$ and $S + n$, and with $\beta_0, \beta_1$ those of $\beta$ at $T$ and $T + n$. Take $\gamma_0, \gamma_1$ the values of $\gamma$ at $S \cup T$ and $S \cup T + n$, and $\delta_0, \delta_1$ those of $\delta$ at $S \cap T$ and $S \cap T + n$. Its four hypotheses are @eq:corr-four-hyp for the pairs $(S, T)$, $(S, T + n)$, $(S + n, T)$ and $(S + n, T + n)$. For example $S \cup (T + n) = S \cup T + n$ and $S \cap (T + n) = S \cap T$, since $n \notin S$. The lemma gives $\alpha^*(S) \, \beta^*(T) \le \gamma^*(S \cup T) \, \delta^*(S \cap T)$.
:::

::: lean thm:corr-four-functions
:::

@fig:corr-four-functions checks the hypothesis by hand. Here $\alpha(S) \beta(T) = f(S) g(T) \le f(S \cup T) \, g(S \cup T)$, since $f$ and $g$ are increasing. Divided by $16$, the conclusion reads $\mathbb{E}[f] \, \mathbb{E}[g] = 4 \le 4.5 = \mathbb{E}[fg]$ under the uniform measure. @sec:corr-fkg turns this example into a proof.

::: figure fig:corr-four-functions {fig=d4-corr-four-functions width=1}
The four functions $\alpha = f$, $\beta = g$, $\gamma = fg$ and $\delta = 1$ on $\mathcal{P}([2])$, for the increasing functions $f = (1, 2, 2, 3)$ and $g = (1, 1, 3, 3)$ on $\emptyset, \{1\}, \{2\}, [2]$. (a) The values $(\alpha, \beta, \gamma, \delta)$ at each set. (b) The hypothesis @eq:corr-four-hyp at each of the $16$ pairs $(S, T)$, with the $6$ equalities in the accent color. The conclusion for $\mathcal{A} = \mathcal{B} = \mathcal{P}([2])$ is $8 \cdot 8 = 64 \le 72 = 18 \cdot 4$.
:::

## Log-supermodular functions

The case $\alpha = \beta = \gamma = \delta$ has a name.

::: definition def:corr-log-supermodular (Log-supermodular function)
Let $n \ge 0$. A function $\varphi \colon \mathcal{P}([n]) \to [0, \infty)$ is a **log-supermodular function** when
$$ \varphi(S) \, \varphi(T) \le \varphi(S \cup T) \, \varphi(S \cap T) \qquad \text{for all } S, T \subseteq [n] . $$ {#eq:corr-lsm}
A measure on $\mathcal{P}([n])$ is log-supermodular when it is a log-supermodular function.
:::

::: lean def:corr-log-supermodular
:::

When $\varphi > 0$, the condition says that $\log \varphi(S \cup T) + \log \varphi(S \cap T) \ge \log \varphi(S) + \log \varphi(T)$, so $\log \varphi$ is *supermodular*. If $S \subseteq T$, then @eq:corr-lsm is an equality, so the condition says something only for sets that are not comparable.

Each product measure is log-supermodular, with equality in @eq:corr-lsm. A point $i$ gives the same factor to both sides of @eq:corr-lsm for $\varphi = \mu_p$. It gives $p_i^2$ if $i \in S \cap T$, $p_i (1 - p_i)$ if $i$ lies in exactly one of $S, T$, and $(1 - p_i)^2$ if $i$ lies in neither. For positive measures the converse holds (@exr:corr-product-lsm). A function with $\varphi(\{1\}) \, \varphi(\{2\}) > \varphi([2]) \, \varphi(\emptyset)$ is not log-supermodular, such as the indicator of the family of the sets of size $1$.

For a log-supermodular $\varphi$, @thm:corr-four-functions with four copies of $\varphi$ gives $\varphi(\mathcal{A}) \, \varphi(\mathcal{B}) \le \varphi(\mathcal{A} \vee \mathcal{B}) \, \varphi(\mathcal{A} \wedge \mathcal{B})$ for all families. With $\varphi = 1$ this is a statement about the sizes of families.

::: corollary cor:corr-daykin (Daykin's inequality)
Let $n \ge 0$. For all families $\mathcal{A}, \mathcal{B}$ of subsets of $[n]$,
$$ |\mathcal{A}| \, |\mathcal{B}| \le |\mathcal{A} \vee \mathcal{B}| \, |\mathcal{A} \wedge \mathcal{B}| . $$ {#eq:corr-daykin}
:::

::: proof
The function $\varphi = 1$ satisfies @eq:corr-four-hyp with $\alpha = \beta = \gamma = \delta = \varphi$, and $\varphi(\mathcal{A}) = |\mathcal{A}|$. Apply @thm:corr-four-functions.
:::

::: lean cor:corr-daykin
:::

@fig:corr-daykin shows an example. For two down-sets @cor:corr-daykin gives Kleitman's form @eq:corr-kleitman again, as @exr:corr-daykin-downsets shows.

::: figure fig:corr-daykin {fig=d4-corr-daykin width=1}
(a) The families $\mathcal{A} = \{1, 12, 13\}$ and $\mathcal{B} = \{2, 12, 23\}$ on the cube $\mathcal{P}([3])$. (b) The joins $\mathcal{A} \vee \mathcal{B} = \{12, 123\}$ and the meets $\mathcal{A} \wedge \mathcal{B} = \{\emptyset, 1, 2, 3, 12\}$. Then $|\mathcal{A}| \, |\mathcal{B}| = 9 \le 2 \cdot 5$.
:::

## Checking the theorem by a program

The package checks the hypothesis at all $4^n$ pairs of sets and then compares the two sides of @eq:corr-four. A relative tolerance absorbs the rounding of the products.

::: algorithm alg:corr-check-four (Check the four functions theorem)
1. for each pair $(S, T)$ of subsets of $[n]$, compare $\alpha(S) \beta(T)$ with $\gamma(S \cup T) \delta(S \cap T)$, and record a failure when the left side is larger
2. form the families $\mathcal{A} \vee \mathcal{B}$ and $\mathcal{A} \wedge \mathcal{B}$
3. return whether the hypothesis holds, and the two sides of @eq:corr-four
:::

```go file=examples/D4/correlation/correlation.go region=check-four
hyp = true
for s := range alpha {
    for t := range beta {
        if alpha[s]*beta[t] > gamma[s|t]*delta[s&t]*(1+tol) {
            hyp = false // a pair (S, T) breaks the hypothesis
        }
    }
}
lhs = sumOn(alpha, a) * sumOn(beta, b)
rhs = sumOn(gamma, Join(a, b)) * sumOn(delta, Meet(a, b))
return hyp, lhs, rhs
```

The test draws $\alpha$, $\beta$ and $\delta$ at random and takes each $\gamma(C)$ at least the largest $\alpha(S) \beta(T)/\delta(S \cap T)$ with $S \cup T = C$. The conclusion holds on $1000$ such cases with random families. The data $\alpha = (1, 2)$ and $\beta = \gamma = \delta = (1, 1)$ on $\mathcal{P}([1])$ break the hypothesis, and the program detects it.

::: check chk:corr-four-functions
1. Find $\mathcal{A} \vee \mathcal{B}$ and $\mathcal{A} \wedge \mathcal{B}$ for $\mathcal{A} = \{\emptyset\}$ and any family $\mathcal{B}$. What does @eq:corr-daykin say then?
2. Which of the four hypotheses of @lem:corr-four-one fails for $\alpha_0 = \alpha_1 = \beta_0 = \beta_1 = 1$, $\gamma = (1, 1)$ and $\delta = (2, 0)$? Does the conclusion hold?
3. Is the function $\varphi(S) = 2^{|S|^2}$ on $\mathcal{P}([n])$ log-supermodular?
:::
