---
title: The converse, and three regions
---

Can a clever pair of codes leave the set $\mathcal{R}$? For one sender Fano's inequality closed this question. Here it gives three bounds, one for each side of a pentagon. The new point is what to do with $n$ pentagons, one for each place.

::: theorem thm:mbch-mac-converse (Converse for two senders) {lean="none: not in Mathlib"}
Let an $(n, M_1, M_2)$ code for a discrete memoryless channel with two senders have the average error $e$, and let $R_j = \frac1n \log M_j$. Then the point with the coordinates
$$ r_j = \max\Big( (1 - e) R_j - \frac1n , \; 0 \Big) , \qquad j = 1, 2 , $$ {#eq:mbch-converse-point}
lies in $\mathcal{R}$. So the capacity region is $\mathcal{R}$.
:::

::: proof
Let $X_{1i}$ and $X_{2i}$ be the letters of the two words at the place $i$. They are functions of $m_1$ and of $m_2$. The messages are independent, so $X_{1i}$ and $X_{2i}$ are independent. Let $a_i$, $b_i$, $c_i$ be the three numbers of @eq:mbch-three-bounds for these two inputs.

*The bound for $m_1$.* The messages are independent and uniform, so $\log M_1 = H(m_1) = H(m_1 \mid m_2)$. If the pair is decoded correctly, so is $m_1$. Fano's inequality (@thm:cnvs-fano) and @thm:entr-conditioning give $H(m_1 \mid Y^n, m_2) \le H(m_1 \mid Y^n) \le 1 + e \log M_1$. For $M_1 = 1$ this holds too, because the left side is 0. Hence
$$ (1 - e) \log M_1 - 1 \le I(m_1; Y^n \mid m_2) = H(Y^n \mid m_2) - H(Y^n \mid m_1, m_2) . $$ {#eq:mbch-fano-one}
Use the chain rule (@thm:entr-chain-rule) on both entropies. In the first one the term of the place $i$ is $H(Y_i \mid Y^{i-1}, m_2)$. The letter $X_{2i}$ is a function of $m_2$, so this term is at most $H(Y_i \mid X_{2i})$. In the second one the term is $H(Y_i \mid Y^{i-1}, m_1, m_2) = H(Y_i \mid X_{1i}, X_{2i})$, because the channel has no memory. So
$$ (1 - e) \log M_1 - 1 \le \sum_{i=1}^n I(X_{1i}; Y_i \mid X_{2i}) = \sum_{i=1}^n a_i . $$ {#eq:mbch-converse-one}

*The other two bounds.* With exchanged roles we get $(1 - e) \log M_2 - 1 \le \sum_i b_i$. Fano's inequality for the pair $(m_1, m_2)$ and the same steps without a condition give
$$ (1 - e) \log (M_1 M_2) - 1 \le I(m_1, m_2; Y^n) \le \sum_{i=1}^n I(X_{1i}, X_{2i}; Y_i) = \sum_{i=1}^n c_i . $$ {#eq:mbch-converse-sum}

*From $n$ pentagons to one point.* Let $a$, $b$ and $c$ be the means of the $a_i$, $b_i$ and $c_i$. They satisfy $\max(a, b) \le c \le a + b$, because each triple does. We show that $(r_1, r_2)$ lies in $\mathcal{P}(a, b, c)$. By @eq:mbch-converse-one $r_1 \le a$, and $r_2 \le b$ in the same way. If $r_1$ and $r_2$ are positive, then $r_1 + r_2 \le \frac1n (1 - e) \log(M_1 M_2) - \frac2n < c$. If one of them is 0, then $r_1 + r_2 \le \max(a, b) \le c$. By part 3 of @lem:mbch-pentagon the point is a mean of $n$ points of $n$ pentagons, all with the weight $\frac1n$. So it lies in the convex hull $\mathcal{R}$.

*The region.* Let $(R_1, R_2)$ be achievable, with errors $e_n \to 0$. We may lower the rates of the codes to $R_1$ and $R_2$ in @eq:mbch-converse-point, since $\mathcal{R}$ contains with each point the rectangle between this point and the axes. Each pentagon does so, and for a mean of points of pentagons one scales the coordinates of all these points by the same factors. The points tend to $(R_1, R_2)$, and $\mathcal{R}$ is closed by @prop:mbch-region-compact. So $(R_1, R_2) \in \mathcal{R}$. Together with @thm:mbch-mac-coding this proves that the region is $\mathcal{R}$.
:::

The proof never asks which input laws are best. Each place has its own pentagon, and the hull collects them. Compare this with one sender: there the concave function $I(p, W)$ let us replace $n$ laws by one mean law. A mean of product laws is in general not a product law, so for two senders this road is closed. Time sharing has to stay in the answer.

## Three regions

::: example ex:mbch-adder-region (The adder)
We claim that for $Y = X_1 + X_2$ the pentagon of @fig:mbch-pentagon is the whole region. Always $a \le H(X_1) \le 1$ and $b \le 1$. It remains to show that $H(Y) \le 1.5$ for independent bits.

Let $\alpha$ and $\beta$ be the chances of the letter 1, let $r = \frac12 (\alpha + \beta)$, and let $s = \alpha + \beta - 2 \alpha \beta$ be the chance of the sum 1. For $0 < r < 1$ compare the law of $Y$ with the law $\big( (1 - r)^2, \, 2 r (1 - r), \, r^2 \big)$ in Gibbs' inequality (@lem:entr-gibbs). The mean of $Y$ is $2r$, and the terms add up to
$$ H(Y) \le 2 h(r) - s . $$
And $\alpha \beta \le r^2$, so $s \ge 2r - 2r^2$. Hence $H(Y) \le f(r) = 2 h(r) - 2 r (1 - r)$. The second derivative $4 - \frac{2}{r (1 - r) \ln 2}$ is at most $4 - \frac8{\ln 2} < 0$, and $f(r) = f(1 - r)$. So $f$ is largest at $r = \frac12$, with the value $2 - \frac12 = 1.5$. For $r = 0$ and $r = 1$ we have $H(Y) = 0$.
:::

::: example ex:mbch-product (The product of two bits)
Let $Y = X_1 X_2$. The output is a bit, so $c \le 1$, and each pentagon lies in the triangle $r_1 + r_2 \le 1$. If one sender always sends 1, the other one can send one bit in each step. So $(1, 0)$ and $(0, 1)$ lie in $\mathcal{R}$, and $\mathcal{R}$ is the triangle. Turns are as good as any other plan here.

This does not mean that nothing else works. For $\alpha = \beta = \sqrt{1/2} = 0.707$ the output is a fair bit. The bounds are $a = b = 0.617$ and $c = 1$. So with random codes both rates can come as close to $\frac12$ as we like, while both senders talk all the time.
:::

::: example ex:mbch-erasure-region (Two senders that do not meet)
In @ex:mbch-two-erasures the bounds are $a = 0.7 \, H(X_1)$ and $b = 0.5 \, H(X_2)$. So the region is the rectangle with the sides 0.7 and 0.5, the two capacities. No sender disturbs the other.
:::

A computer can draw such regions. For each pair of laws on a grid it finds the five corners, and then it takes the convex hull of all corners. The function below computes the three bounds of one pair of laws. The rest is in `examples/P5/networks/`.

```go file=examples/P5/networks/networks.go region=bounds
// Bounds returns the numbers a, b and c of the channel w for independent
// inputs with the laws p1 and p2. Here w[x1][x2][y] is the chance of y.
func Bounds(w [][][]float64, p1, p2 []float64) (a, b, c float64) {
    size := len(w[0][0])
    out := make([]float64, size) // the law of Y
    given2 := make([][]float64, len(p2))
    for x2 := range p2 {
        given2[x2] = make([]float64, size)
    }
    var h1, h2, h12 float64 // H(Y|X1), H(Y|X2), H(Y|X1,X2)
    for x1, q1 := range p1 {
        given1 := make([]float64, size)
        for x2, q2 := range p2 {
            for y, v := range w[x1][x2] {
                given1[y] += q2 * v
                given2[x2][y] += q1 * v
                out[y] += q1 * q2 * v
            }
            h12 += q1 * q2 * Entropy(w[x1][x2])
        }
        h1 += q1 * Entropy(given1)
    }
    for x2, q2 := range p2 {
        h2 += q2 * Entropy(given2[x2])
    }
    return h2 - h12, h1 - h12, Entropy(out) - h12
}
```

On a grid with steps of 0.01 the hulls for the adder and for the channel of @ex:mbch-clash agree with the results above. For another channel such a hull only shows a part of the region, since all its points are achievable.

::: check chk:mbch-mac-converse
1. At which place does the proof of @eq:mbch-converse-one use that the channel has no memory?
2. A code for the product of two bits has $n = 100$, $e = 0.01$ and $M_1 = M_2$. What does @eq:mbch-converse-sum say about $R_1$, if all $c_i \le 1$?
3. In a two-way radio both senders hear the output $Y^{i-1}$ before they choose the letter $i$. Which sentence of the proof fails?
4. For the adder let $\alpha = \beta = 0.1$. Compare $H(Y)$ with the bound $2 h(r) - s$.
:::
