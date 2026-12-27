---
title: Processes that must stop
---

Most processes in olympiad problems have infinitely many states. The pentagon of @fig:mono-opening can hold any five integers with a positive sum. Then a strict monovariant is not enough by itself, since a quantity can fall for ever: the numbers $1, \frac12, \frac14, \frac18, \dots$ fall at every step and never stop. What we need is a monovariant whose values cannot fall for ever.

## Natural numbers cannot fall for ever

::: theorem thm:mono-stops (A natural monovariant stops the process)
Let $f$ be a function from the states of a process to the natural numbers $\{0, 1, 2, \dots\}$, and let every move lower $f$: $f(t) < f(s)$ for every move from $s$ to $t$. Then every sequence of moves from a state $s$ is finite, and it has at most $f(s)$ moves.
:::

::: proof
Suppose that some sequence of moves $s = s_0, s_1, s_2, \dots$ never stops. The set $\{f(s_0), f(s_1), f(s_2), \dots\}$ is a nonempty set of natural numbers, so by the [[well-ordering-principle|well-ordering principle]] it has a [[least-element|least element]], say $f(s_m)$. But a move takes $s_m$ to $s_{m+1}$, so $f(s_{m+1}) < f(s_m)$, and $f(s_m)$ is not the least. This contradiction shows that every sequence of moves stops.

For the bound, a natural number that falls drops by at least 1. After $m$ moves, $f(s_m) \le f(s) - m$, and $f(s_m) \ge 0$, so $m \le f(s)$.
:::

::: lean thm:mono-stops
:::

The theorem is the reason why a loop in a program ends, as in D1 Chapter 16. Some natural number, such as the length of the part of a list that is left to read, falls at each pass of the loop. @fig:mono-stop draws a monovariant as a staircase. It must go down at each step, and the floor 0 stops it.

::: figure fig:mono-stop {fig=d11-mono-stop}
The values of $f$ along a run of the pentagon process from $3, 1, -5, 2, 0$. Each step lowers $f$ by at least 2, from 92 at the start to 2 after 21 steps, and $f$ can never go below the floor 0.
:::

The proof of @thm:mono-stops used two facts only: the moves lower $f$, and the values of $f$ have no infinite falling sequence. So the theorem holds in more cases.

- If $f$ takes integer values and $f \ge c$ for a fixed integer $c$, apply the theorem to $f - c$.
- If $f$ takes real values, $f \ge c$, and every move lowers $f$ by at least a fixed $\delta > 0$, then $(f - c)/\delta$ falls by at least 1 at each move. At most $(f(s) - c)/\delta$ moves are possible.
- If $f$ takes values in a set with a total order in which there is no infinite falling sequence, the first half of the proof works with no change. Section 4 uses this with lists of numbers.

The second case asks for a fixed step $\delta$. A real monovariant that falls by smaller and smaller amounts, like $1, \frac12, \frac14, \dots$, proves nothing.

## The pentagon of IMO 1986

::: example ex:mono-pentagon (IMO 1986, Problem 3)
To each vertex of a regular pentagon an integer is assigned, and the sum of the five integers is positive. If three neighbouring vertices carry the numbers $x$, $y$, $z$ in this order and $y < 0$, a step replaces them by $x + y$, $-y$ and $z + y$. Steps are made as long as at least one of the five numbers is negative. Must the process stop after finitely many steps?
:::

The problem is from the olympiad held in Warsaw [@imo1986]. The answer is yes. Number the vertices $0, 1, 2, 3, 4$ round the pentagon and read the numbers modulo 5, so that vertex 4 is next to vertex 0. Write $x_i$ for the number at vertex $i$ and $S$ for the sum of all five.

A first remark: a step adds $y$ twice and changes $y$ into $-y$, so the sum changes by $2y - 2y = 0$. The sum $S$ is an invariant, and it stays positive. The sum of the negative numbers is not a monovariant, nor is the sum of the absolute values. From $-1, 0, 0, 2, 0$ a step at vertex 0 gives $1, -1, 0, 2, -1$, and the sum of absolute values rises from 3 to 5.

The monovariant that works compares the two neighbours of each vertex. Let
$$ f = \sum_{i=0}^{4} (x_{i+1} - x_{i-1})^2 . $$
It is a sum of squares of integers, so it is a natural number.

::: proposition prop:mono-pentagon (The pentagon must stop)
A step at a vertex with the number $y < 0$ changes $f$ by exactly $2yS$. Since $S \ge 1$ and $y \le -1$, every step lowers $f$ by at least 2, and the process stops after at most $f/2$ steps, where $f$ is its value at the start.
:::

::: proof
Call the numbers round the pentagon $v, x, y, z, w$, so that the step acts at $y$, and $w$ is next to $v$. The vertices and the pairs of neighbours are

| vertex | its two neighbours | term of $f$ before | term of $f$ after |
| --- | --- | --- | --- |
| $v$ | $w$, $x$ | $(x - w)^2$ | $(x + y - w)^2$ |
| $x$ | $v$, $y$ | $(y - v)^2$ | $(-y - v)^2$ |
| $y$ | $x$, $z$ | $(z - x)^2$ | $(z + y - x - y)^2$ |
| $z$ | $y$, $w$ | $(w - y)^2$ | $(w + y)^2$ |
| $w$ | $z$, $v$ | $(v - z)^2$ | $(v - z - y)^2$ |

The term at $y$ does not change. The other four change by
$$ 2y(x - w) + y^2 , \quad 4yv , \quad 4yw , \quad -2y(v - z) + y^2 , $$
and these add up to $2y^2 + 2y(x + v + w + z) = 2y(v + x + y + z + w) = 2yS$. Since $y \le -1$ and $S \ge 1$, the change $2yS$ is at most $-2$. By @thm:mono-stops applied to $f/2$, the process stops after at most $f/2$ steps.
:::

::: lean prop:mono-pentagon
:::

The proof does not care which negative number we pick at each step. Every choice lowers $f$, so every run stops. The bound is in fact $f/(2S)$, since each step lowers $f$ by $2 \lvert y \rvert S \ge 2S$. In @fig:mono-opening, $S = 3$ and $f$ falls from 42 by $2 \cdot 3 \cdot 3 = 18$ at the first step and by 6 at each of the three others.

How would anyone find $f$? Here is one path. A step changes three numbers, and $y$ only changes sign, so $y^2$ is the same before and after. Squares of single numbers do not work, so we try squares of differences. The difference $z - x$ of the two neighbours of $y$ keeps its value, and the other differences move by $\pm y$. A sum of their squares then changes by terms of the form $2y(\dots) + y^2$, and with luck the terms in brackets add up to the sum $S$, which we know to be positive. Here they do. Finding a monovariant is often this kind of search: write the change of a natural guess, and adjust the guess until the sign of the change is plain.

## The process as a program

::: algorithm alg:mono-pentagon (The pentagon process)
1. if no number is negative, stop
2. otherwise let $i$ be the first vertex with $x_i < 0$, and let $y = x_i$
3. add $y$ to $x_{i-1}$ and to $x_{i+1}$, and replace $x_i$ by $-y$
4. go to step 1
:::

The program examples/D11/process runs this process. A limit on the number of steps keeps a wrong program from running for ever; by @prop:mono-pentagon the limit $f/2$ is always enough.

```go file=examples/D11/process/process.go region=pentagon
states := [][5]int{x}
for step := 0; step < limit; step++ {
    i := 0
    for i < 5 && x[i] >= 0 {
        i++
    }
    if i == 5 {
        return states, true // no negative number: the process stops
    }
    y := x[i]
    x[(i+4)%5] += y
    x[i] = -y
    x[(i+1)%5] += y
    states = append(states, x)
}
return states, false
```

The tests run every start whose entries lie between $-4$ and $4$ and whose sum is positive. For each of them they check that the process stops, that $f$ falls by at least $2S$ at every step, and that the number of steps is at most $f/(2S)$. The run of @fig:mono-stop from $3, 1, -5, 2, 0$ has $S = 1$, and it takes 21 steps while $f$ falls from 92 to 2.

::: check chk:mono-must-stop
1. Run the pentagon process from $1, 1, 1, 1, -3$, always at the first negative number. How many steps does it take? Compute $f$ at the start and at the end.
2. Find a process whose states are real numbers, with a strict monovariant, that never stops.
3. A pile of $n$ stones is split into piles. A move takes a pile of at least 2 stones and splits it into two smaller piles. Show that the process stops, and find the number of moves.
:::
