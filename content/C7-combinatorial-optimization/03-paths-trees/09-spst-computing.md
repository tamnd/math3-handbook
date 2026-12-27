---
title: Computing
---

A program that prints "15" can be wrong, and a program that prints a path and a potential can be checked. The checker for the route is short enough to read in one minute. It does not know how the path was found.

```go file=examples/C7/paths/check.go region=check-path
for _, a := range d.Arcs {
    if pi[a.To]-pi[a.From] > a.Cost {
        return fmt.Errorf("the arc %v is shorter than the difference of the potential", a)
    }
}
at, cost := s, 0
for _, i := range p {
    if d.Arcs[i].From != at {
        return fmt.Errorf("the arc %v does not start at %d", d.Arcs[i], at)
    }
    at, cost = d.Arcs[i].To, cost+d.Arcs[i].Cost
}
if at != t || cost != pi[t]-pi[s] {
    return fmt.Errorf("the path ends at %d with the cost %d, the bound is %d", at, cost, pi[t]-pi[s])
}
return nil
```

By @eq:spst-telescope a pair that passes this test is optimal. The package `examples/C7/paths` works in this way for the whole chapter. Except for the last row of the table, each algorithm returns a solution together with a dual solution, and a separate function checks both.

| problem | solution | certificate | time |
| --- | --- | --- | --- |
| shortest path | path | potential, or layers of cuts | $O(n^2 + m)$ |
| smallest mean | cycle | potential for $c - \mu^*$ | $O(nm)$ |
| cheapest spanning tree | tree | numbers $z_U$ | $O(m \log m)$ |
| cheapest arborescence | arborescence | numbers $y_U$ | $O(nm)$ |
| $k$ arborescences | arc sets | a set with fewer than $k + 1$ entering arcs | $km$ flows |

The time $O(n^2 + m)$ is for costs that are nonnegative, or for a guess that makes them so. The time for the tree does not include the writing of all the sets, which can take $O(n^2)$ steps.

## No rounding

All programs use integers. In the formula of Karp two quotients $p/q$ and $p'/q'$ with positive denominators are compared by $p q' < p' q$. The potential for the costs $c - \mu^*$ has fractions, but $\mu^* = c(C) / \lvert C \rvert$. So the checker multiplies by the length of the cycle, and it tests the integer costs $\lvert C \rvert \, c(a) - c(C)$. If a certificate is tested with rounded numbers, a wrong solution can pass, and then the test is worth little.

## Tests against complete search

The tests of the package compare the algorithms on small random inputs with a complete search or with the bound of the dual solution. Many of the costs are negative where the theorem allows it, as in @thm:spst-karp and @thm:spst-arborescence.

| algorithm | random inputs | vertices | compared with |
| --- | --- | --- | --- |
| guided search | 2000 | 2 to 6 | all paths |
| layers of cuts | 1000 | 2 to 6 | the distance |
| formula of Karp | 2000 | 1 to 6 | all cycles |
| Kruskal with $z$ | 1000 | 2 to 7 | the bound of the dual solution |
| arborescence with $y$ | 3000 | 1 to 6 | all arborescences |
| disjoint arborescences | 300 | 2 to 5 | the weakest set |

A test of the checkers belongs to this as well. The package gives each kind of checker a wrong certificate, such as a potential with one number changed or a tree with a cycle, and the checker must refuse it. A checker that accepts everything would also pass all other tests.

::: example ex:spst-random-guess (How much a guess saves)
On the map, with G as the goal, we made 1000 random guesses that satisfy @eq:spst-guess. The search then finished 4 towns for 24 of them, 5 towns for 33, 6 towns for 135, 7 towns for 364, and all 8 towns for 444. So a random guess does not help much, though each of them is allowed. The guess with the two axes knows something about the map, and it finishes only the four towns of the shortest way. All 1001 searches return 15.
:::

::: check chk:spst-computing
1. The checker for paths gets the path A, C, D, G and the potential $0, 4, 6, 11, 8, 10, 15, 4$. Does it accept?
2. The checker does not test if $\pi$ came from a search. Why is that not a gap?
3. Two cycles have the costs 7 and 12 and the lengths 5 and 9. Which mean is smaller? Compare without a division.
:::
