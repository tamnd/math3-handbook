---
title: Family names
---

In 1931 Alfred Lotka computed how many sons the newborn boys of 1920 in the United States would have [@lotka1931]. He used the rates of survival and of births among white people in 1920. Out of 10 000 newborn boys, this many will have $k$ sons:

| sons $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| boys | 4981 | 2103 | 1270 | 730 | 418 | 241 | 132 | 69 | 35 | 15 | 5 |

The printed numbers add up to 9999. We divide by this sum and call the result Lotka's law. About half of the boys, a fraction $0.4981$, have no son. Some of them die young. The mean is $1.1451$ sons.

Now follow a family name that passes from fathers to sons, as Galton did in 1873. Suppose that the number of sons of each man has Lotka's law, independently of all other men. Then we have the [[branching-process|branching process]] of P1. On average each generation is larger than the last one by a factor of $1.1451$, so ten generations multiply the mean number of men by almost four.

This does not save the name. The program below follows the sizes $Z_0 = 1, Z_1, Z_2, \ldots$ of the generations. With seed 2 its first ten families have these sizes:

| family | sizes of the generations $0, 1, 2, \ldots, 15$ |
| --- | --- |
| 1 | 1, 1, 4, 8, 5, 1, 3, 4, 5, 6, 11, 24, 16, 7, 7, 2 |
| 2 | 1, 1, 7, 10, 10, 14, 10, 12, 18, 12, 16, 39, 43, 60, 69, 107 |
| 4 | 1, 1, 0 |
| 3 and 5 to 10 | 1, 0 |

Eight of the ten names are gone after two generations. One of the other two grows fast, and the first one looks weak after 15 generations. @fig:brp-opening shows three other families.

::: figure fig:brp-opening {fig=p4-brp-opening width=1.0 panels=2}
(a) Lotka's law. The bars are the fractions of boys with 0 to 10 sons. (b) Three simulated families with this law, up to generation 6. A dot is a man, and an edge joins a father to a son. Two families die out, and the third one is still alive. The three are selected: of all families, about half have only the founder.
:::

::: algorithm alg:brp-simulate (Sizes of the generations)
The function `draw` returns the number of children of one individual. The limit stops a family that grows without bound: a large family is unlikely to die out.

```go file=examples/P4/branching/branching.go region=simulate
// Generations simulates Z_0 = 1, Z_1, ..., Z_n. It stops early when the
// line dies out or when a generation has more than limit members.
func Generations(draw func() int, n, limit int) []int {
    z := []int{1}
    for len(z) <= n && z[len(z)-1] > 0 && z[len(z)-1] <= limit {
        next := 0
        for range z[len(z)-1] {
            next += draw()
        }
        z = append(z, next)
    }
    return z
}
```
:::

::: lean alg:brp-simulate
:::

The table and the picture raise the questions of this chapter. What is the probability that a line dies out, and how long does it take? How large is a line that survives, and is $1.1451^n$ the right measure for it? How many men does a line have in all if it dies out? At the end of the chapter the individuals are infected people, their children are the people that they infect, and extinction is good news.

::: check chk:brp-opening
1. A line survives if at least one son of the founder has a line that survives. Suppose that a line survives with probability $s$. For a founder with exactly 3 sons, what is the probability that his line survives?
2. Lotka's law has the mean $1.1451$. What is the mean number of sons of a man who has at least one son?
3. The limit in @alg:brp-simulate is 1000. A line with Lotka's law from one man dies out with probability about $0.88$. How likely is it that a line with more than 1000 men still dies out?
:::
