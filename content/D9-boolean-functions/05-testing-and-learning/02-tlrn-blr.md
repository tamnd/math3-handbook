---
title: The test of Blum, Luby and Rubinfeld
---

Take $\mathrm{Maj}_3$ and choose $x$ and $y$ at random. The test accepts when $\mathrm{Maj}_3(x) \, \mathrm{Maj}_3(y) \, \mathrm{Maj}_3(xy) = 1$. A count over the $64$ pairs gives $40$ accepted pairs, a probability of $\frac{5}{8}$. The closest parities to $\mathrm{Maj}_3$ are the three dictators, and each of them differs from $\mathrm{Maj}_3$ at $2$ of the $8$ points. So the test rejects with probability $\frac{3}{8}$, and the distance to the nearest parity is $\frac{1}{4}$. This section shows that the rejection probability is always at least the distance to the parities.

## Distance

::: definition def:tlrn-distance (Distance of two functions) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f, g \colon \{-1, 1\}^n \to \{-1, 1\}$. The *distance* of $f$ and $g$ is

$$ \operatorname{dist}(f, g) = \Pr_x [f(x) \ne g(x)] , $$

the fraction of the points where they differ. For a nonempty set $\mathcal{C}$ of such functions, $\operatorname{dist}(f, \mathcal{C})$ is the smallest distance from $f$ to a member of $\mathcal{C}$. For $\varepsilon \ge 0$, the function $f$ is *$\varepsilon$-close* to $g$ when $\operatorname{dist}(f, g) \le \varepsilon$, and *$\varepsilon$-far* from $g$ otherwise. The same words apply to $\mathcal{C}$.
:::

The distance is the Hamming distance of the two tables divided by $2^n$. It satisfies the triangle inequality, since a point where $f \ne h$ is a point where $f \ne g$ or $g \ne h$.

::: proposition prop:tlrn-distance (Coefficients as distances) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ and $S \subseteq [n]$. Then

$$ \hat{f}(S) = 1 - 2 \operatorname{dist}(f, \chi_S) . $$ {#eq:tlrn-distance}

So the parity closest to $f$ is a $\chi_S$ with the largest coefficient, and $\operatorname{dist}(f, \{\chi_S\}) = \frac{1}{2}(1 - \max_S \hat{f}(S))$.
:::

::: proof
By the definition of the coefficient, $\hat{f}(S) = \langle f, \chi_S \rangle$. For two Boolean functions, @prop:wcub-distance gives $\langle f, g \rangle = 1 - 2 \Pr[f \ne g]$. Take $g = \chi_S$. The second claim follows, since $1 - 2t$ decreases in $t$.
:::

The formula needs the values $-1$ and $1$. For $f$ with values $0$ and $1$ we must first pass to $1 - 2f$. The function $-\chi_S$ has $\operatorname{dist}(f, -\chi_S) = \frac{1}{2}(1 + \hat{f}(S))$. So a large negative coefficient says that $f$ is close to a negated parity, which is not a parity. For $n = 1$ the parities are $1$ and $x_1$, and the negated parities are $-1$ and $-x_1$; these four are all the functions of one bit.

## The test

::: definition def:tlrn-blr (The test of Blum, Luby and Rubinfeld) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
The **BLR test** gets access to a function $f \colon \{-1, 1\}^n \to \{-1, 1\}$ through its values. It chooses $x$ and $y$ independently and uniformly from $\{-1, 1\}^n$, reads $f(x)$, $f(y)$ and $f(xy)$, and accepts when $f(x) f(y) f(xy) = 1$. Otherwise it rejects.
:::

The random choice uses $2n$ fair bits. The test makes $3$ queries, and besides them it computes $xy$ with $n$ products of signs. In bits, where $-1$ is $1$ and the product is the addition modulo $2$, the test checks $f(x) + f(y) = f(x + y)$. A parity is a linear map from $\mathbb{F}_2^n$ to $\mathbb{F}_2$, so the test is also called the linearity test.

::: lemma lem:tlrn-blr-acceptance (Acceptance of the BLR test) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
For each $f \colon \{-1, 1\}^n \to \{-1, 1\}$,

$$ \Pr[\text{the BLR test accepts } f] = \frac{1}{2} + \frac{1}{2} \sum_{S \subseteq [n]} \hat{f}(S)^3 . $$ {#eq:tlrn-blr-acceptance}
:::

::: proof
The product $f(x) f(y) f(xy)$ is $1$ or $-1$, so the indicator of acceptance is $\frac{1}{2}(1 + f(x) f(y) f(xy))$. Its mean is the probability of acceptance, and we need $\mathbb{E}_{x, y}[f(x) f(y) f(xy)]$. Fix $x$ and take the mean over $y$ first. By the definition of the convolution (@def:wcub-convolution), $\mathbb{E}_y[f(y) f(xy)] = (f * f)(x)$. So the mean is $\mathbb{E}_x[f(x) (f * f)(x)] = \langle f, f * f \rangle$. By @prop:wcub-convolution, $f * f$ has the coefficients $\hat{f}(S)^2$. Plancherel's identity (@thm:wcub-parseval) then gives $\langle f, f * f \rangle = \sum_S \hat{f}(S) \hat{f}(S)^2$.
:::

For $\mathrm{Maj}_3$ the coefficients are $\frac{1}{2}$ at the three singletons and $-\frac{1}{2}$ at $\{1, 2, 3\}$. So $\sum_S \hat{f}(S)^3 = \frac{3}{8} - \frac{1}{8} = \frac{1}{4}$, and the acceptance is $\frac{1}{2} + \frac{1}{8} = \frac{5}{8}$, as the count gave. The constant $-1$ has the single coefficient $\hat{f}(\emptyset) = -1$, and the formula gives $0$: the product of three values $-1$ is always $-1$. The program in examples/D9/learn counts the accepted pairs for every function on at most $3$ bits and compares the count with @eq:tlrn-blr-acceptance.

```go file=examples/D9/learn/learn.go region=blr
var acc int64
for x := range v {
    for y := range v {
        if v[x]*v[y]*v[x^y] == 1 {
            acc++
        }
    }
}
```

::: theorem thm:tlrn-blr (Blum, Luby and Rubinfeld) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ and $0 \le \delta \le 1$. If the BLR test accepts $f$ with probability at least $1 - \delta$, then $f$ is $\delta$-close to some parity $\chi_S$. In other words,

$$ \Pr[\text{the BLR test rejects } f] \ge \operatorname{dist}(f, \{\chi_S : S \subseteq [n]\}) . $$
:::

::: proof
By @lem:tlrn-blr-acceptance, $\sum_S \hat{f}(S)^3 \ge 1 - 2\delta$. For each $S$, $\hat{f}(S)^3 = \hat{f}(S) \cdot \hat{f}(S)^2 \le M \hat{f}(S)^2$, where $M = \max_S \hat{f}(S)$, since $\hat{f}(S)^2 \ge 0$. With Parseval's identity $\sum_S \hat{f}(S)^2 = 1$,

$$ 1 - 2\delta \le \sum_S \hat{f}(S)^3 \le M \sum_S \hat{f}(S)^2 = M . $$

Take $S$ with $\hat{f}(S) = M$. By @prop:tlrn-distance, $\operatorname{dist}(f, \chi_S) = \frac{1}{2}(1 - M) \le \delta$.
:::

The proof has no case split. For $\delta \ge \frac{1}{2}$ the claim is weak but still true. The bound is not sharp for small distances: a function at distance $\eta$ from a parity is rejected with probability at least $3\eta - 6\eta^2$ (@exr:tlrn-pairwise). @fig:tlrn-cubes shows why the proof works for a function close to a parity. The squares sum to $1$, and the cubes are the squares times the coefficients. Only one coefficient is large, so only one cube is large.

::: figure fig:tlrn-cubes {fig=d9-tlrn-cubes width=0.8}
The coefficients of the function $f$ on $5$ bits that equals $\chi_{\{1, 2\}}$ except at four points. Each bar pair belongs to one set $S$, sorted by $\hat{f}(S)$: the light bar is $\hat{f}(S)^2$ and the dark bar is $\hat{f}(S)^3$. The set $\{1, 2\}$ has $\hat{f} = \frac{3}{4}$. The other coefficients are at most $\frac{1}{4}$ in absolute value, so their cubes are small.
:::

## The words of testing

A property is a set $\mathcal{P}$ of functions, here the parities. A tester for $\mathcal{P}$ with distance $\varepsilon$ reads a few values of $f$, chosen at random, and accepts every member of $\mathcal{P}$ with probability $1$. It rejects every function that is $\varepsilon$-far from $\mathcal{P}$ with probability at least $\frac{2}{3}$.

The BLR test, repeated $\lceil \ln 3 / \varepsilon \rceil$ times with fresh $x$ and $y$, is such a tester, and it reads $3 \lceil \ln 3 / \varepsilon \rceil$ values (@exr:tlrn-repeat). For $\varepsilon = 0.01$ this is $110$ rounds and $330$ values, for every $n$.

::: check chk:tlrn-blr

1. Compute the acceptance of $x_1 x_2$ and of $-x_1$ by @eq:tlrn-blr-acceptance.
2. A function passes the BLR test with probability $0.9$. What does @thm:tlrn-blr say about it?
3. Let $f = \chi_{\{1\}}$ on $2$ bits, with the value at one point changed. Find $\operatorname{dist}(f, \{\chi_S\})$ and the largest coefficient.
:::
