---
title: Derivative and Fourier formulas
---

A count of pivotal coordinates works for Boolean functions. For a function with real values we need a number that measures how much the value moves when $x_i$ changes. The derivative gives it, and the Fourier expansion of the derivative gives a formula with coefficients.

::: definition def:infl-derivative (Derivative and Laplacian) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $i \in [n]$. The **discrete derivative** of $f$ in the direction $i$ is

$$ D_i f(x) = \frac{f(x^{i \to 1}) - f(x^{i \to -1})}{2} , $$

and the Laplacian in the direction $i$ is $L_i f = f - \mathbb{E}_i f$. For real $f$ the influence of $i$ is $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2]$, and $\mathbf{I}[f] = \sum_i \operatorname{Inf}_i[f]$.
:::

The function $D_i f$ does not depend on $x_i$. At each point, $\mathbb{E}_i f = \frac{1}{2}(f(x^{i \to 1}) + f(x^{i \to -1}))$, so

$$ f = \mathbb{E}_i f + x_i D_i f , \qquad L_i f = x_i D_i f . $$

Check it at a point with $x_i = 1$ and at a point with $x_i = -1$. Since $x_i^2 = 1$, $(L_i f)^2 = (D_i f)^2$, and $\operatorname{Inf}_i[f] = \mathbb{E}[(L_i f)^2]$ as well.

For a Boolean $f$ the two definitions of influence agree. The value $D_i f(x)$ is $0$ when $f(x^{i \to 1}) = f(x^{i \to -1})$, and $\pm 1$ otherwise. So $(D_i f)^2$ is the indicator of the points where $i$ is a pivotal coordinate, and its mean is the probability of @def:infl-influence.

::: pitfall pit:infl-zero-one (Values 0 and 1)
For a function $g$ with values $0$ and $1$, the value $D_i g(x)$ is $0$ or $\pm \frac{1}{2}$. So $\mathbb{E}[(D_i g)^2]$ is one quarter of the probability that $i$ is a pivotal coordinate for $g$. If $f = 1 - 2g$ is the same function in signs, then $\operatorname{Inf}_i[f] = 4 \, \mathbb{E}[(D_i g)^2]$. Each later chapter says which range it uses.
:::

## The formulas with coefficients

On characters the derivative has a short formula. If $i \notin S$, then $\chi_S$ does not depend on $x_i$ and $D_i \chi_S = 0$. If $i \in S$, then $\chi_S = x_i \chi_{S \setminus \{i\}}$, and $D_i \chi_S = \frac{1}{2}(1 - (-1)) \chi_{S \setminus \{i\}} = \chi_{S \setminus \{i\}}$. The map $D_i$ is linear, so the expansion of @thm:wcub-expansion gives

$$ D_i f = \sum_{S \ni i} \hat{f}(S) \, \chi_{S \setminus \{i\}} , \qquad L_i f = x_i D_i f = \sum_{S \ni i} \hat{f}(S) \, \chi_S . $$ {#eq:infl-derivative}

The second formula agrees with @prop:wcub-averaging: $\mathbb{E}_i f$ keeps the sets that miss $i$, and $L_i f$ keeps the others.

::: proposition prop:infl-fourier (Influences from coefficients) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
For each $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $i \in [n]$,

$$ \operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = \sum_{S \ni i} \hat{f}(S)^2 , \qquad \mathbf{I}[f] = \sum_{S \subseteq [n]} |S| \, \hat{f}(S)^2 = \sum_{k=0}^n k \, W^k[f] . $$
:::

::: proof
The sets $S \setminus \{i\}$ with $S \ni i$ are distinct, one for each set $T \subseteq [n] \setminus \{i\}$. So @eq:infl-derivative is the expansion of $D_i f$, with the coefficient $\hat{f}(T \cup \{i\})$ at $T$. Parseval's identity (@thm:wcub-parseval) gives $\mathbb{E}[(D_i f)^2] = \sum_{T} \hat{f}(T \cup \{i\})^2 = \sum_{S \ni i} \hat{f}(S)^2$. Sum over $i$. A set $S$ contains exactly $|S|$ of the coordinates, so the term $\hat{f}(S)^2$ comes $|S|$ times. Group the sets by their size to get the weights $W^k[f]$ of @def:wcub-weight.
:::

@fig:infl-lattice shows the sets that the influence of one coordinate adds up. For a Boolean $f$, the numbers $\hat{f}(S)^2$ are the law of the random set $\boldsymbol{S}$ of @sec:wcub-parseval. Then $\operatorname{Inf}_i[f] = \Pr[i \in \boldsymbol{S}]$, and $\mathbf{I}[f] = \mathbb{E}|\boldsymbol{S}|$ is the mean size of the random set.

::: figure fig:infl-lattice {fig=d9-infl-lattice width=0.8}
The sixteen subsets of $\{1, 2, 3, 4\}$, by size. The eight shaded sets contain $1$. The influence $\operatorname{Inf}_1[f]$ is the sum of $\hat{f}(S)^2$ over the shaded sets.
:::

::: example ex:infl-majority-five-fourier (The majority of five, by coefficients)
By @ex:wcub-majority-five the weights of $\mathrm{Maj}_5$ are $W^1 = \frac{45}{64}$, $W^3 = \frac{10}{64}$ and $W^5 = \frac{9}{64}$. So

$$ \mathbf{I}[\mathrm{Maj}_5] = 1 \cdot \frac{45}{64} + 3 \cdot \frac{10}{64} + 5 \cdot \frac{9}{64} = \frac{120}{64} = \frac{15}{8} , $$

the number of @ex:infl-majority-five. For the selector of @ex:wcub-selector, the sets that contain $1$ are $\{1, 2\}$ and $\{1, 3\}$, with coefficients $\pm \frac{1}{2}$. So $\operatorname{Inf}_1[f] = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$, as in @ex:infl-small.
:::

The program computes all coefficients with the fast transform of Chapter 1. Then it adds the squares over the sets that contain $i$. Here `t[s]` is $2^n \hat{f}(S)$, and `den` is $4^n$, so the result is exact.

```go file=examples/D9/influence/influence.go region=fourier
for i := range n {
    num := new(big.Int)
    for s, c := range t {
        if s&(1<<i) != 0 {
            num.Add(num, new(big.Int).Mul(big.NewInt(c), big.NewInt(c)))
        }
    }
    out[i] = new(big.Rat).SetFrac(num, den)
}
```

Its tests compare this sum with the count of edges on 200 random Boolean tables, and with $\mathbb{E}[(D_i f)^2]$ on 200 random tables with integer values from $-5$ to $5$. The numbers agree in every case.

## Increasing functions

Recall from @sec:wcub-cube that $f$ is increasing when $f(x) \le f(y)$ whenever $x_i \le y_i$ for each $i$. In bits, the set where an increasing Boolean function is "true" is an [[up-set|up-set]] (@def:corr-up-set). For such functions one coefficient gives the influence.

::: proposition prop:infl-monotone (Influence of an increasing function) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ be increasing. Then $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$ for each $i$. For every Boolean $f$, $|\hat{f}(\{i\})| \le \operatorname{Inf}_i[f]$.
:::

::: proof
By @eq:infl-derivative, $\mathbb{E}[D_i f] = \hat{f}(\{i\})$, since $\chi_{\emptyset} = 1$ is the only character with a nonzero mean. For a Boolean $f$ the values of $D_i f$ are $-1$, $0$ and $1$, so $|D_i f| = (D_i f)^2$. Then $|\hat{f}(\{i\})| \le \mathbb{E}|D_i f| = \mathbb{E}[(D_i f)^2] = \operatorname{Inf}_i[f]$. If $f$ is increasing, then $f(x^{i \to 1}) \ge f(x^{i \to -1})$, so $D_i f \ge 0$. Its values are $0$ and $1$, and $D_i f = (D_i f)^2$. So $\hat{f}(\{i\}) = \mathbb{E}[D_i f] = \operatorname{Inf}_i[f]$.
:::

For $\mathrm{Maj}_5$ the coefficient $\hat{f}(\{1\}) = \frac{3}{8}$ of @ex:wcub-majority-five is the influence of @ex:infl-majority-five. For the parity $x_1 x_2$ the coefficient at $\{1\}$ is $0$, but the influence is $1$. The parity is not increasing, and the proof fails because $D_1 f = x_2$ takes the value $-1$.

::: check chk:infl-derivative

1. Compute $D_1 f$ and $D_2 f$ for $f = 3 x_1 + x_1 x_2$, and find $\operatorname{Inf}_1[f]$ and $\operatorname{Inf}_2[f]$.
2. Use @prop:infl-fourier to find $\mathbf{I}[\mathrm{AND}_2]$ from the expansion of @ex:wcub-and-two.
3. Is $\mathrm{AND}_3$ increasing? Compare $\widehat{\mathrm{AND}_3}(\{1\})$ with $\operatorname{Inf}_1[\mathrm{AND}_3]$.
:::
