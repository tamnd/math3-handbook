---
title: Computing Δ-systems and lost cardinals
---

Two parts of this chapter can be given to a program. The proof of the Δ-system lemma is a method that also works on finite families. And @prop:pcar-collapse is a rule that says which cardinals of $M$ a collapse removes, and which new names the others get. The programs are in `examples/F9/chains`.

## The finder

The last steps of the proof of @thm:pcar-delta-system use three choices: a bound $\gamma$, a root $R$ below $\gamma$, and then sets whose parts from $\gamma$ on have no common points. In a finite family we do not have Fodor's lemma to give us $\gamma$. We try all of them.

::: algorithm alg:pcar-delta (Finding a Δ-system)
Input: a finite family $(A_i)_{i < n}$ of finite sets of natural numbers. Output: a set $J$ of indices and a set $R$ such that $(A_i)_{i \in J}$ is a Δ-system with the root $R$.

1. Sort the indices by the largest element of $A_i$.
2. For each $\gamma$ from $0$ to one more than the largest number in the family:
   1. put the sets $A_i$ into groups, such that $A_i \cap \gamma$ is the same set $R$ in a group;
   2. in each group go through the sets in their order, and take $A_i$ if $A_i \setminus \gamma$ has no common point with the sets $A_j \setminus \gamma$ that are taken already.
3. Give out the largest collection found, and its $R$.
:::

The output is a Δ-system. If $A_i$ and $A_j$ are both taken in one group, then $A_i \cap A_j \cap \gamma = R$, and $A_i$ and $A_j$ have no common point from $\gamma$ on. So $A_i \cap A_j = R$. In the program `lower` and `upper` are the two parts of a set.

```go file=examples/F9/chains/delta.go region=find
for gamma := 0; gamma <= top+1; gamma++ {
    groups := map[string]*System{} // one system for each root below gamma
    used := map[string]map[int]bool{}
    for _, i := range order { // by the largest element
        lower, upper := split(family[i], gamma)
        key := fmt.Sprint(lower)
        if groups[key] == nil {
            groups[key], used[key] = &System{Root: lower}, map[int]bool{}
        }
        if meets(upper, used[key]) {
            continue
        }
        for _, x := range upper {
            used[key][x] = true
        }
        groups[key].Members = append(groups[key].Members, i)
    }
    best = larger(best, groups)
}
```

::: example ex:pcar-finder (Eight sets)
Take the sets $\{0, 2, 5\}$, $\{1, 3, 5\}$, $\{0, 2, 6\}$, $\{0, 4, 7\}$, $\{0, 2, 8\}$, $\{1, 2, 9\}$, $\{0, 2, 6, 11\}$ and $\{0, 2, 10\}$. For $\gamma = 3$ the group of $R = \{0, 2\}$ has five sets with the upper parts $\{5\}$, $\{6\}$, $\{8\}$, $\{10\}$ and $\{6, 11\}$. The first four are taken, and $\{6, 11\}$ is not, since it contains $6$. No other $\gamma$ gives more. The result is $\{0, 2, 5\}$, $\{0, 2, 6\}$, $\{0, 2, 8\}$, $\{0, 2, 10\}$ with the root $\{0, 2\}$.
:::

The finder does not always give the largest Δ-system. It only finds roots that are the first elements of the sets. In the infinite proof the same restriction does no harm, since Fodor's lemma finds a large system of this kind. For small families a full search is possible. The next table compares the two for the first $n$ sets in a list of different 3-element subsets of $\{0, \dots, 19\}$ that a random number generator has made.

| $n$ | members found | members of a largest Δ-system |
| --- | --- | --- |
| 10 | 4 | 4 |
| 20 | 4 | 6 |
| 40 | 5 | 6 |
| 80 | 6 | 9 |

The numbers grow slowly. This is the finite side of the lemma: a family needs many members before a Δ-system of a given size must occur. For infinite $\theta$ the family and the Δ-system can have the same size.

## The table of the cardinals

Let GCH be true in $M$. The program stores the cardinal $\aleph_{\omega \cdot a + b}$ as the pair $(a, b)$ of natural numbers. For the collapse $\operatorname{Fn}(\aleph_k, \lambda, \aleph_k)$ it computes $\rho = \lambda^{<\aleph_k}$ by @eq:pcar-gch-collapse. In this range the singular cardinals are the $\aleph_{\omega \cdot a}$ with $a \ge 1$, and they have cofinality $\omega$.

```go file=examples/F9/chains/cardinals.go region=collapse
singular := lambda.Limit > 0 && lambda.Finite == 0
if singular && k > 0 { // cf(lambda) = omega < aleph_k
    return Gap{k, lambda.Next()}
}
return Gap{k, lambda}
```

The cardinals above $\aleph_k$ and up to $\rho$ are removed. The first cardinal after the gap becomes $\aleph_{k + 1}$, the next one $\aleph_{k + 2}$, and so on. If $\rho = \aleph_b$ with a finite $b$, then the names from $\aleph_\omega$ on do not change: the limit absorbs the shift, as in $1 + \omega = \omega$.

| cardinal of $M$ | $\aleph_0$ | $\aleph_1$ | $\aleph_2$ | $\aleph_3$ | $\aleph_4$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{Fn}(\omega, \omega_1)$ | $\aleph_0$ | lost | $\aleph_1$ | $\aleph_2$ | $\aleph_3$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\operatorname{Fn}(\omega_1, \omega_3, \omega_1)$ | $\aleph_0$ | $\aleph_1$ | lost | lost | $\aleph_2$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\operatorname{Fn}(\omega, \omega_\omega)$ | $\aleph_0$ | lost | lost | lost | lost | lost | $\aleph_1$ | $\aleph_2$ |
| $\operatorname{Fn}(\omega_1, \omega_\omega, \omega_1)$ | $\aleph_0$ | $\aleph_1$ | lost | lost | lost | lost | lost | $\aleph_2$ |

Each box has the name of the cardinal in $M[G]$, or says that it is lost. The first row is @ex:pcar-collapse-omega-one, and the other rows are @ex:pcar-collapse-table. For $\operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)$ over the model of @ex:pcar-lost the program gets the gap from $\aleph_1$ to $2^{\aleph_0} = \aleph_2$ as its input. It removes $\aleph_2$ and renames $\aleph_3$ to $\aleph_2$.

::: check chk:pcar-computing
1. Run @alg:pcar-delta by hand on $\{0, 1\}$, $\{0, 2\}$, $\{1, 2\}$, $\{0, 3\}$. Which $\gamma$ gives the largest system?
2. Give a Δ-system with three members that the finder misses in the family $\{0, 9\}$, $\{1, 9\}$, $\{2, 9\}$, or show that it finds one.
3. Add the row of $\operatorname{Fn}(\omega_2, \omega_{\omega + 1}, \omega_2)$ to the table.
:::
