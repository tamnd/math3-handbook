---
title: Computing the best tests
---

For a law on whole numbers the cuts and the chances at the cuts come out of one search for one number.

## The cuts of an unbiased test

Cut the interval $(0, 1)$ into blocks with the lengths $P(U = 0), P(U = 1), \ldots$ in this order. The test accepts in a window of the width $1 - \alpha$, as in @lem:umpt-constants. The search moves the window until the second condition holds.

::: algorithm alg:umpt-cuts (The two-sided unbiased test)
Input: the chances $p_u = P_{\theta_0}(U = u)$ for $u = 0, \ldots, n$, and $\alpha$. Output: the chance $\phi(u)$ of a rejection for each $u$.

1. For $0 \le a \le \alpha$ let $\psi_a(u)$ be the share of block $u$ that lies in $(a, a + 1 - \alpha)$.
2. Let $G(a) = \sum_u u \, p_u \, (1 - \alpha - \psi_a(u))$. Start with $a_- = 0$ and $a_+ = \alpha$.
3. Repeat $60$ times: let $a = \frac12 (a_- + a_+)$. If $G(a) > 0$, let $a_- = a$, else let $a_+ = a$.
4. Return $\phi = 1 - \psi_a$.
:::

```go file=examples/P7/umptest/umptest.go region=cuts
// TwoSided returns the chance of a rejection at each u for the test with
// E phi = alpha and E U phi = alpha E U. It rejects at both ends of the law p.
func TwoSided(p []float64, alpha float64) []float64 {
    gap := func(a float64) float64 { // E U phi - alpha E U, for the lower part a
        sum := 0.0
        for u, keep := range Share(p, a, 1-alpha+a) {
            sum += float64(u) * p[u] * (1 - alpha - keep)
        }
        return sum
    }
    a := bisect(gap, 0, alpha)
    phi := Share(p, a, 1-alpha+a)
    for u := range phi {
        phi[u] = 1 - phi[u]
    }
    return phi
}
```

The search is correct. By @lem:umpt-constants $G$ is continuous and nonincreasing, with $G(0) \ge 0 \ge G(\alpha)$. So a root always lies between $a_-$ and $a_+$. The first condition holds for each $a$, and $G(a) = 0$ is the second one. For a test inside an interval, the same search uses a window of the width $\alpha$ and the condition $E_{\theta_2} \psi_a = \alpha$.

For two proportions the program adds over all tables with exact chances. The power of a conditional test is
$$ \sum_{t = 0}^{m + n} \sum_u P(X = u) \, P(Y = t - u) \, \phi(u, t) , $$
which gives the table of Section 4.6.

## Three p-values for one table

In a small group $3$ of $8$ patients recover, and in a larger one $15$ of $18$. Given $18$ recoveries in all, the number $X$ in the small group is hypergeometric with the mean $\frac{72}{13} = 5.54$. For $X = 3$ we get:

| Two-sided p-value | Value |
| --- | --- |
| twice the smaller tail | $0.0642$ |
| all values with a chance of at most $P(X = 3)$ | $0.0601$ |
| all values at least as far from the mean as $3$ | $0.0321$ |

The value $8$ has the chance $0.0280$ and the distance $2.46$ from the mean, and $3$ has the distance $2.54$. So the second p-value contains $8$ and the third one does not. At the level $0.05$ the third method rejects and the others do not. The UMPU test rejects for $X = 3$ with the chance $0.725$, so none of the three gives this test. For equal groups, as in @ex:umpt-table, the law is symmetric and the three p-values agree. Choose the definition before you see the data, and name it in the report.

::: check chk:umpt-computing
1. What does @alg:umpt-cuts return for $n = 1$, $p_0 = p_1 = \frac12$ and $\alpha = 0.05$?
2. The window can lie inside one block, that is, inside $u$ with $p_u > 1 - \alpha$. What is $\phi$ then?
3. In the table with $3$ of $8$ and $15$ of $18$, compute the first p-value from the one-sided tail. Which tail is it?
:::
