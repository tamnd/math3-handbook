---
title: The greedy algorithm and its dual
---

The fire stations are one case of a general problem. The districts are the elements, and each site is a set of elements with a price.

::: definition def:lpro-set-cover (Set cover) {lean="none: Mathlib has no set cover problem"}
Given are a finite set $E$ with $n \ge 1$ elements, subsets $S_1, \dots, S_m$ of $E$ with the union $E$, and costs $c_1, \dots, c_m \ge 0$. The **set cover problem** asks for a set $I$ of indices such that the $S_i$ with $i \in I$ have the union $E$ and $c(I) = \sum_{i \in I} c_i$ is minimal.
:::

If the union of all sets is not $E$, no solution exists, and one pass through the sets shows this. The program and its dual are
$$ \min \sum_{i=1}^{m} c_i x_i \quad \text{subject to} \quad \sum_{i \, : \, e \in S_i} x_i \ge 1 \ \text{ for each } e \in E, \qquad x \ge 0 ; $$ {#eq:lpro-set-program}
$$ \max \sum_{e \in E} y_e \quad \text{subject to} \quad \sum_{e \in S_i} y_e \le c_i \ \text{ for } i = 1, \dots, m, \qquad y \ge 0 . $$ {#eq:lpro-set-dual}
In the dual program each element offers the amount $y_e$, and no set may get more than its cost. Let $L$ be the common value of the two programs.

Two numbers describe how hard an instance is. Let $f$ be the largest number of sets that contain the same element, and let $k$ be the largest number of elements in one set. For the town $f = 3$ and $k = 3$. For a vertex cover the elements are the edges, and the sets are the vertices, so $f = 2$ for a graph with an edge. The rounding of Section 10.1 works in general: take all sets with $x_i \ge \frac1f$. This is a cover with a cost of at most $f \cdot L$, by the same argument with the costs as factors. You write the proof in @exr:lpro-set-round.

If the elements are in many sets, then $f$ is a bad bound. There is a second bound, which depends on $k$.

## What the greedy algorithm pays

The greedy algorithm chooses again and again a set with the smallest cost for each *new* element, until all elements are covered. Section 7.6 of D12 has this rule for equal costs (@sec:grd-failures). It states that greedy uses at most $H_n$ times the smallest number of sets, where $H_n = 1 + \frac12 + \dots + \frac1n$, and gives no proof. Here is the proof, for all costs, with the size of the largest set in the place of $n$, and against $L$ in the place of the optimum.

Do an example first. There are five elements $1, \dots, 5$. The set $\{i\}$ costs $\frac{60}{i}$, so the five single sets cost 60, 30, 20, 15 and 12. The set $\{1, 2, 3, 4, 5\}$ costs 61. What does greedy choose? The large set costs $\frac{61}{5} = 12.2$ for each element, and the set $\{5\}$ costs 12. So it takes $\{5\}$. Now the large set has four new elements, and it costs $15.25$ for each. The set $\{4\}$ costs 15, and it wins again. This goes on, and @fig:lpro-greedy shows all steps. In the end greedy has bought the five single sets for $60 + 30 + 20 + 15 + 12 = 137$. The large set was enough, and it costs 61.

::: figure fig:lpro-greedy {fig=c7-lpro-greedy width=0.95}
Five elements, five single sets and one large set of the cost 61. In each step the greedy algorithm compares the cost of the large set for each new element with the cost of the best single set. The single set is always a little cheaper, and the large set is never bought.
:::

The quotient is $\frac{137}{61} \approx 2.246$. The same family with $k$ elements and the costs $\frac1i$ and $1 + \varepsilon$ gives $H_k / (1 + \varepsilon)$. So the result can be a logarithm worse than the optimum. It cannot be worse than that.

Here is the main part of the program. It also writes down a *price* for each element: the cost of the set that covered it first, divided by the number of new elements of this set.

```go file=examples/C7/approx/setcover.go region=greedy
for left := s.N; left > 0; {
    best, pay := -1, new(big.Rat)
    for i, S := range s.Sets {
        fresh := 0
        for _, e := range S {
            if price[e] == nil {
                fresh++
            }
        }
        if fresh == 0 {
            continue
        }
        if p := big.NewRat(int64(s.Cost[i]), int64(fresh)); best < 0 || p.Cmp(pay) < 0 {
            best, pay = i, p
        }
    }
    chosen = append(chosen, best)
    for _, e := range s.Sets[best] {
        if price[e] == nil {
            price[e] = pay
            left--
        }
    }
}
```

The sum of all prices is the cost of the greedy solution, because each set gives its cost to its new elements.

## The prices are almost a dual solution

Can we use the prices as offers? In the example the elements $1, \dots, 5$ pay 60, 30, 20, 15 and 12. The large set gets $137$ and costs only $61$, so the prices are too high for @eq:lpro-set-dual. But they are not much too high: all of them divided by $\frac{137}{61}$ are feasible. The next proof shows that $H_k$ is always enough.

::: theorem thm:lpro-greedy-set-cover (Greedy set cover) {lean="none: the statement is about an algorithm and a linear program; checked by the Go tests"}
Let the sets $S_1, \dots, S_m$ have the union $E$ and the costs $c_i \ge 0$. Let $k$ be the largest number of elements in a set, and $L$ the value of @eq:lpro-set-program. The greedy algorithm returns a cover $I$ with
$$ c(I) \le H_k \cdot L . $$
It makes at most $\min \{m, n\}$ rounds, and one round takes $O(m + \sum_i \lvert S_i \rvert)$ operations on numbers.
:::

::: proof
*The algorithm.* As long as an element is not covered, some set has a new element, because the union of all sets is $E$. So each round covers at least one new element and takes a new set. The algorithm stops with a cover after at most $\min\{m, n\}$ rounds. In one round it goes through all sets once and counts their new elements.

*The prices.* Let $p_e$ be the price of $e$. Then $\sum_e p_e = c(I)$. We claim that for each set $S$ of the family, with the cost $c_S$ and with $j$ elements,
$$ \sum_{e \in S} p_e \le H_j \, c_S . $$ {#eq:lpro-price-bound}
Let $e_1, \dots, e_j$ be the elements of $S$ in the order in which the algorithm covers them. For elements that are covered in the same round choose any order. Look at the round in which $e_i$ gets covered. At its start $e_i, \dots, e_j$ are all new. So $S$ has at least $j - i + 1$ new elements, and its cost for each new element is at most $c_S / (j - i + 1)$. The algorithm chooses a set with the smallest number, so $p_{e_i} \le c_S / (j - i + 1)$. This is also true if the algorithm chooses $S$ itself. The sum over $i$ is
$$ \sum_{i=1}^{j} \frac{c_S}{j - i + 1} = c_S \Bigl( \frac1j + \dots + \frac12 + 1 \Bigr) = H_j \, c_S . $$

*The dual solution.* Put $y_e = p_e / H_k$. Then $y \ge 0$, and by @eq:lpro-price-bound each set $S$ gets at most $H_j c_S / H_k \le c_S$. So $y$ is a feasible solution of @eq:lpro-set-dual, and its value is at most $L$ (@prop:pldy-duality). Hence $c(I) = \sum_e p_e = H_k \sum_e y_e \le H_k L$.
:::

This way of proof has a name. We run an algorithm that knows nothing of the dual program. Then we divide its prices by a number until they fit into the dual program. The number is the ratio. This is called **dual fitting**.

By @prop:harmonic-log we have $H_k \le 1 + \ln k$. A set with 1000 elements gives a ratio of at most $7.5$. For small sets the bound is good: sets with three elements give $\frac{11}{6}$. Equal quotients in the choice do no harm, since the proof does not say which set is taken. Sets with the cost 0 are taken first, and their elements pay 0.

::: example ex:lpro-town-greedy (The number for one run)
In the town of Section 10.1 greedy takes the site 1 with three new districts, then 5 with two, then 2 and 6 with one each. These are four stations, which is optimal. The prices are $\frac13$ for a, b, c, then $\frac12$ for e and f, and 1 for d and g. The theorem says $4 \le \frac{11}{6} L$. But we can do better for this run. The site 6 gets the largest sum, $\frac12 + 1 = \frac32$. So the prices divided by $\frac32$ are feasible, and their sum is $\frac83$. This proves that each plan needs at least three stations, and we did not solve any linear program.
:::

A run of the greedy algorithm always gives such a bound for its own instance. Compute the largest quotient $\frac{1}{c_S} \sum_{e \in S} p_e$ over the sets with a positive cost, and divide the greedy cost by it. (If a set has the cost 0, its elements have the price 0.) If you write a program for covering, let it print this number too.

::: check chk:lpro-set-cover
1. A graph with weights at the vertices is given. What are the elements, the sets, $f$ and $k$? Which of the two ratios is better for a graph in which each vertex has degree 3?
2. In the example with the five elements, let the large set cost 59 instead of 61. What does greedy do now?
3. Why is $\sum_e p_e = c(I)$? What would go wrong if an element paid each time a chosen set contains it?
4. All sets have at most two elements. Which ratio does the theorem give? Do you know an exact algorithm for the case that all costs are 1?
:::
