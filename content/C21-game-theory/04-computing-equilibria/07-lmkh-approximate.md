---
title: Approximate equilibria
---

If exact equilibria are hard to find, we can ask for less: a pair of strategies from which no player gains much by a change. In this section all payoffs lie in $[0, 1]$, so that "much" has a scale. Every game can be brought to this form: add a constant and divide by a positive constant. This changes neither best responses nor equilibria.

::: definition def:lmkh-epsilon-equilibrium (ε-Nash equilibrium) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be an $m \times n$ game with entries in $[0, 1]$, and let $\varepsilon \ge 0$. A pair $(x, y) \in \Delta_m \times \Delta_n$ is an **ε-Nash equilibrium** if
$$ x'^{\mathsf T} A y \le x^{\mathsf T} A y + \varepsilon \quad \text{and} \quad x^{\mathsf T} B y' \le x^{\mathsf T} B y + \varepsilon $$
for all $x' \in \Delta_m$ and $y' \in \Delta_n$.
:::

A $0$-Nash equilibrium is a Nash equilibrium. The left sides are linear in $x'$ and in $y'$, so it suffices to test the pure strategies: $(x, y)$ is an $\varepsilon$-equilibrium exactly when $\max_i (A y)_i \le x^{\mathsf T} A y + \varepsilon$ and $\max_j (x^{\mathsf T} B)_j \le x^{\mathsf T} B y + \varepsilon$. The two differences are the regrets of the players. We write [[epsilon-nash-equilibrium]] for the notion.

## A $\frac12$-equilibrium from three looks

::: proposition prop:lmkh-half (The method of one half) {lean="none: no Lean tie is planned"}
Let $(A, B)$ have entries in $[0, 1]$. Take any row $i$, a column $j$ with $B_{ij} = \max_l B_{il}$, and a row $k$ with $A_{kj} = \max_l A_{lj}$. Let $x = \frac12 (e_i + e_k)$ and $y = e_j$. Then $(x, y)$ is a $\frac12$-Nash equilibrium.
:::

::: proof
The row player gets $x^{\mathsf T} A y = \frac12 (A_{ij} + A_{kj})$, and his best payoff against $y$ is $\max_l A_{lj} = A_{kj}$. His regret is $\frac12 (A_{kj} - A_{ij}) \le \frac12$, since $A_{ij} \ge 0$ and $A_{kj} \le 1$.

The column player gets $x^{\mathsf T} B y = \frac12 (B_{ij} + B_{kj})$. Against $x$ a column $l$ gives
$$ \tfrac12 (B_{il} + B_{kl}) \le \tfrac12 (B_{ij} + 1) , $$
since $B_{il} \le B_{ij}$ by the choice of $j$, and $B_{kl} \le 1$. Her regret is at most $\frac12 (B_{ij} + 1) - \frac12 (B_{ij} + B_{kj}) = \frac12 (1 - B_{kj}) \le \frac12$.
:::

The method reads one row of $B$ and one column of $A$, so it takes $O(m + n)$ steps. Deligkas, Fasoulakis and Markakis credit the bound $\frac12$ to Daskalakis, Mehta and Papadimitriou [@daskalakismehtapapadimitriou2009; @deligkasfasoulakismarkakis2023, Section 1]. Divide the game @eq:lmkh-opening-game by $4$ and start at row $1$. The first row of $B$ is $(3, 4, 1)$, so $j = 2$; the second column of $A$ is $(2, 2, 4)$, so $k = 3$. With $x = (\frac12, 0, \frac12)$ and $y = e_2$ the row player gets $\frac34$ and could get $1$, so his regret is $\frac14$. The column player gets $\frac34$ from each of the columns $1$ and $2$ and $\frac58$ from column $3$, so her regret is $0$. The pair is a $\frac14$-equilibrium, better than the proposition promises. From row $2$ the method finds the pure equilibrium (row $2$, column $3$). @exr:lmkh-half-tight gives a game in which $\frac12$ is the best that the method can do.

```go file=examples/C21/lemke/lemke.go region=half
// Half is the 1/2 method: from the row i it takes a best response j of the column player and a best response
// k of the row player to j, and returns x = (e_i + e_k)/2 and y = e_j. With payoffs in [0, 1] this is a
// 1/2-equilibrium.
func Half(A, B [][]float64, i int) ([]float64, []float64) {
    m, n := len(A), len(A[0])
    j := 0
    for c := 1; c < n; c++ {
        if B[i][c] > B[i][j] {
            j = c
        }
    }
    k := 0
    for r := 1; r < m; r++ {
        if A[r][j] > A[k][j] {
            k = r
        }
    }
    x, y := make([]float64, m), make([]float64, n)
    x[i] += 0.5
    x[k] += 0.5
    y[j] = 1
    return x, y
}
```

## Small supports

The next theorem says that an $\varepsilon$-equilibrium always exists with supports of logarithmic size. A strategy is $k$-uniform if it is the uniform distribution on a multiset of $k$ pure strategies.

::: theorem thm:lmkh-lmm (Lipton, Markakis and Mehta) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be an $n \times n$ game with entries in $[0, 1]$ and $n \ge 2$, let $\varepsilon > 0$, and let $k \ge 12 \ln n / \varepsilon^2$ be an integer. Then the game has an $\varepsilon$-Nash equilibrium $(\hat x, \hat y)$ in which $\hat x$ and $\hat y$ are $k$-uniform.
:::

::: proof
Let $(x^*, y^*)$ be a Nash equilibrium, which exists by @thm:nfix-nash. Let $v_1 = x^{*\mathsf T} A y^*$ and $v_2 = x^{*\mathsf T} B y^*$. By @prop:sgam-support, $(A y^*)_r = v_1$ for each $r \in \operatorname{supp} x^*$, $(A y^*)_i \le v_1$ for all $i$, and in the same way $(x^{*\mathsf T} B)_c = v_2$ for $c \in \operatorname{supp} y^*$ and $(x^{*\mathsf T} B)_j \le v_2$ for all $j$.

Draw rows $r_1, \dots, r_k$ independently with the law $x^*$, and columns $c_1, \dots, c_k$ independently with the law $y^*$. Let $\hat x = \frac1k \sum_t e_{r_t}$ and $\hat y = \frac1k \sum_t e_{c_t}$. For a fixed row $i$, $(A \hat y)_i = \frac1k \sum_t A_{i c_t}$ is a mean of $k$ independent variables in $[0, 1]$ with the mean $(A y^*)_i$. By @thm:hoeffding with $\varepsilon / 2$,
$$ \mathbb{P}\big( |(A \hat y)_i - (A y^*)_i| \ge \tfrac{\varepsilon}{2} \big) \le 2 e^{-k \varepsilon^2 / 2} \le 2 n^{-6} , $$
since $k \varepsilon^2 / 2 \ge 6 \ln n$. The same bound holds for $(\hat x^{\mathsf T} B)_j$ and each column $j$. There are $2n$ such events, and the sum of their probabilities is at most $4 n^{-5} < 1$. So with positive probability none of them occurs, and we fix such a draw.

Then for each row $i$, $(A \hat y)_i < (A y^*)_i + \frac{\varepsilon}{2} \le v_1 + \frac{\varepsilon}{2}$. Each $r_t$ lies in $\operatorname{supp} x^*$, so $(A \hat y)_{r_t} > v_1 - \frac{\varepsilon}{2}$, and the mean over $t$ gives $\hat x^{\mathsf T} A \hat y > v_1 - \frac{\varepsilon}{2}$. So the regret of the row player is less than $\varepsilon$. The column player is the same.
:::

The theorem is Theorem 1 of [@liptonmarkakismehta2003], with the same constant. It gives an algorithm: try all pairs of $k$-uniform strategies, and test each one in time polynomial in $n$. There are at most $n^k$ multisets on each side, so the time is $n^{O(\log n / \varepsilon^2)}$. This is more than polynomial but much less than exponential in $n$, and it is called quasi-polynomial.

For small games the bound is useless. For $n = 100$ and $\varepsilon = 0.1$ we get $k = \lceil 12 \ln 100 / 0.01 \rceil = 5527$, and a multiset of $5527$ rows is no simpler than a mixed strategy on $100$ rows. The game has only $10^4$ cells. The constant $12$ is generous, and @exr:lmkh-lmm-constant lowers it, but no constant makes $k$ small for $n = 100$. The theorem is still the right one, for two reasons. First, $k$ grows like $\ln n$ for a fixed $\varepsilon$, so for large $n$ the supports are a vanishing part of the strategies. Second, the next result says that the time $n^{O(\log n)}$ cannot be much improved.

```go file=examples/C21/lemke/lemke.go region=lmm
// SampleSize is the k = ⌈12 ln n / ε²⌉ of the theorem of Lipton, Markakis and Mehta.
func SampleSize(n int, eps float64) int {
    return int(math.Ceil(12 * math.Log(float64(n)) / (eps * eps)))
}

// Sample draws k pure strategies from the mixed strategy p and returns the uniform strategy on this multiset.
func Sample(rng *rand.Rand, p []float64, k int) []float64 {
    out := make([]float64, len(p))
    for t := 0; t < k; t++ {
        u, i := rng.Float64(), 0
        for i < len(p)-1 && u >= p[i] {
            u -= p[i]
            i++
        }
        out[i] += 1 / float64(k)
    }
    return out
}
```

::: proposition prop:lmkh-eth-lower (Rubinstein, stated) {lean="none: stated only"}
Assume the exponential time hypothesis for PPAD, in the form of [@rubinstein2016]. Then there is a constant $\varepsilon > 0$ such that finding an $\varepsilon$-Nash equilibrium of an $n \times n$ bimatrix game needs time $n^{\log^{1 - o(1)} n}$ [@rubinstein2016].
:::

So for small constants $\varepsilon$ the search of @thm:lmkh-lmm is close to the best, if the hypothesis holds. For larger constants there are polynomial methods. The bound $\frac12$ of @prop:lmkh-half was improved to $0.382$ and $0.364$, then to $0.3393 + \delta$ for each constant $\delta > 0$ [@tsaknakisspirakis2008], and in 2022 to $\frac13 + \delta$ [@deligkasfasoulakismarkakis2023]; Section 1 of the last paper gives the history. These are the published bounds as of 31 December 2026. A preprint of October 2026 claims $0.30954 + \delta$ [@lili2026]; it was not refereed when we read it, and we did not check its proof.

::: check chk:lmkh-approximate
1. Is a $\frac12$-equilibrium also a $\frac34$-equilibrium?
2. In @prop:lmkh-half, why does the method not take $x = e_k$?
3. For $n = 10^6$ and $\varepsilon = 0.1$, compute $k$ of @thm:lmkh-lmm.
:::
