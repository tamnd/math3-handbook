---
title: How fast is the convergence
---

The central limit theorem is a limit statement: it does not say how large $n$ must be. For a statement about a fixed $n$, we need a bound on the error
$$ D_n = \sup_{x \in \mathbb{R}} \big| \mathbb{P}(Z_n \le x) - \Phi(x) \big| . $$
The examples of this chapter suggest that $D_n$ decreases like $\frac{1}{\sqrt n}$ and that the constant depends on the skew of the law. In 1941 and 1942, Andrew Berry and Carl-Gustav Esseen proved this, independently of each other [@berry1941] [@esseen1942].

## The Berry-Esseen bound

::: proposition prop:berry-esseen (Berry-Esseen bound) {lean="none: this library has only the uniform convergence to the normal law, not the bound on its rate"}
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $\mu$, the variance $\sigma^2 > 0$ and the finite third absolute central moment $\rho = \mathbb{E}\big[|X_1 - \mu|^3\big]$. Let $Z_n = \frac{S_n - n\mu}{\sigma\sqrt n}$. Then for each $n \ge 1$,
$$ \sup_{x \in \mathbb{R}} \big| \mathbb{P}(Z_n \le x) - \Phi(x) \big| \le \frac{C \rho}{\sigma^3 \sqrt n} \qquad \text{with } C = 0.4748 . $$ {#eq:clt-berry-esseen}
:::

The proof compares the characteristic functions of $Z_n$ and $Z$, and an inequality of Esseen turns their distance into a bound on the distribution functions. It is in Volume P3. The value of the constant has a long history. Esseen proved the bound with $C = 7.59$, and many authors made the constant smaller. The value $0.4748$ is due to Irina Shevtsova in 2011 [@shevtsova2011]. Esseen also proved that no constant below $0.4097$ works for all laws. The ratio $\frac{\rho}{\sigma^3}$ does not depend on the units, and it is at least 1, by Jensen's inequality (@thm:jensen) applied to $|X_1 - \mu|^2$ and the convex function $y \mapsto y^{3/2}$.

The bound holds for every $n$, with no further conditions. Some values of $\frac{\rho}{\sigma^3}$:

| law | $\frac{\rho}{\sigma^3}$ | bound $\frac{0.4748 \rho}{\sigma^3 \sqrt n}$ at $n = 100$ |
|:---|---:|---:|
| fair coin, Bernoulli $\frac12$ | 1 | 0.047 |
| fair die | 1.280 | 0.061 |
| exponential | 2.415 | 0.115 |
| Bernoulli $0.1$ | 2.733 | 0.130 |

For a Bernoulli law with the parameter $p$, $\frac{\rho}{\sigma^3} = \frac{p^2 + q^2}{\sqrt{pq}}$, which grows without bound as $p \to 0$. This agrees with @pit:clt-small-p: a small $p$ needs a large $n$.

## Is the bound sharp

@fig:clt-berry-esseen compares the true distance $D_n$ with the bound for three laws. All three distances decrease like $\frac{1}{\sqrt n}$, so the power $\frac12$ in @eq:clt-berry-esseen is correct.

::: figure fig:clt-berry-esseen {fig=p1-berry-esseen width=1}
The distance $D_n = \sup_x |\mathbb{P}(Z_n \le x) - \Phi(x)|$ against $n$, on logarithmic scales, for the Bernoulli law with $p = 0.1$, the fair coin and the exponential law. The dashed lines are the Berry-Esseen bounds $\frac{0.4748 \rho}{\sigma^3\sqrt n}$. All the lines have the slope $-\frac12$. At $n = 1000$, $\sqrt n \, D_n$ is $0.841$, $0.399$ and $0.133$; the bounds give $1.298$, $0.475$ and $1.146$.
:::

For the fair coin, the bound is nearly attained. The largest error is at the jump at the mean: for an even $n$, $D_n$ is about half of $\mathbb{P}(S_n = \frac n2)$, which is $\frac12\sqrt{\frac{2}{\pi n}} = \frac{0.399}{\sqrt n}$ by the local form of @thm:de-moivre-laplace. The bound is $\frac{0.4748}{\sqrt n}$. So for laws on a lattice, the jumps by themselves force an error of the order $\frac{1}{\sqrt n}$, and no better bound is possible.

For the exponential law, the true error is much smaller than the bound. This law has a density, so there are no jumps, and the error comes from the skew. A finer analysis, the Edgeworth expansion, gives
$$ \mathbb{P}(Z_n \le x) = \Phi(x) - \frac{\gamma}{6\sqrt n}(x^2 - 1)\varphi(x) + o\Big(\frac{1}{\sqrt n}\Big) $$
for a law with a density and $\gamma = \mathbb{E}[Y^3]$, the skew of @sec:clt-statement. The largest value of $|x^2 - 1|\varphi(x)$ is $\varphi(0) = 0.399$, at $x = 0$. For the exponential law $\gamma = 2$, so $\sqrt n \, D_n \to \frac{2 \cdot 0.399}{6} = 0.133$, the value in the figure.

## Measuring the distance by simulation

When the law of $S_n$ has no formula, we can estimate $D_n$ by simulation. Draw $m$ independent copies of $Z_n$, and compare their empirical distribution function with $\Phi$. The Go function `StandardizedSums` of `examples/P1/galton` draws the copies:

```go file=examples/P1/galton/galton.go region=standardize
z := make([]float64, reps)
scale := sigma * math.Sqrt(float64(n))
for j := range z {
    s := 0.0
    for i := 0; i < n; i++ {
        s += draw(rng)
    }
    z[j] = (s - float64(n)*mu) / scale
}
return z
```

The function `SupDistance` computes the largest distance between the empirical distribution function of a sample and a given $F$. The empirical function jumps at each sorted value $x_{(i)}$ from $\frac{i - 1}{m}$ to $\frac im$, and $F$ is continuous and increasing. So the largest distance is at one of these jumps, on one side or the other:

```go file=examples/P1/galton/galton.go region=sup
xs := slices.Clone(samples)
slices.Sort(xs)
m := float64(len(xs))
d := 0.0
for i, x := range xs {
    // The empirical function jumps at x from i/m (or less, at ties) to (i+1)/m.
    d = max(d, float64(i+1)/m-F(x), F(x)-float64(i)/m)
}
return d
```

With $m = 100000$ copies, the test of the package found the following distances. The simulation adds a noise of the order $\frac{1}{\sqrt m} \approx 0.003$, so only the first two digits are meaningful for the smaller values.

| $n$ | dice: distance | dice: bound | exponential: distance | exponential: bound |
|---:|---:|---:|---:|---:|
| 1 | 0.1450 | 0.6077 | 0.1587 | 1.1464 |
| 5 | 0.0526 | 0.2718 | 0.0586 | 0.5127 |
| 20 | 0.0277 | 0.1359 | 0.0307 | 0.2563 |
| 100 | 0.0129 | 0.0608 | 0.0144 | 0.1146 |

Each distance is below its bound, by a factor between 4 and 9. From $n = 5$ to $n = 100$, $n$ grows by the factor 20, and the distances decrease by the factor $4.1$, close to $\sqrt{20} = 4.5$.

::: pitfall pit:clt-rule-of-thirty (The rule of thirty)
A common rule says that the normal approximation is good for $n \ge 30$. For the centre of the law this is often true. In the tails it is false for skewed laws. For the mean of 30 exponential variables, the normal approximation gives $\mathbb{P}(Z_{30} > 2.326) \approx 0.0100$. The true value is $0.0170$, and the lower tail $\mathbb{P}(Z_{30} < -2.326)$ is $0.0034$. Errors of this size matter in a test at the level of 1 percent. The Berry-Esseen bound at $n = 30$ is $0.21$, which says nothing about probabilities of the size $0.01$. The bound controls the absolute error, and a small probability can have a large relative error.
:::

::: check chk:clt-berry-esseen
1. Compute $\frac{\rho}{\sigma^3}$ for the uniform law on $[0, 1]$.
2. How large must $n$ be for the Berry-Esseen bound of the fair coin to be below $0.01$?
3. Why can the distance $D_n$ for a law on the integers not be smaller than about half of the largest jump of the distribution function of $Z_n$?
:::
