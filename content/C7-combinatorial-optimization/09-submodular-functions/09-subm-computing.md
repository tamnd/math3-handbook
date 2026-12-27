---
title: Computing
---

How do we give a function with $2^n$ values to a program? We give it a routine that answers one question. In the package `examples/C7/submodular` a function is the number $n$ and this routine, and all its values are integers.

```go file=examples/C7/submodular/function.go region=function
// Function gives an integer for each set of the elements 0, ..., N-1. The set has the elements e with in[e] = true.
type Function struct {
    N     int
    Value func(in []bool) int
}
```

The greedy vector of an order needs one question per element, besides the one for $\emptyset$.

```go file=examples/C7/submodular/base.go region=corner
// Corner gives each element of the order its extra value: the greedy vector of f.
func Corner(f Function, order []int) []int {
    in, x := make([]bool, f.N), make([]int, f.N)
    before := f.Value(in)
    for _, e := range order {
        in[e] = true
        after := f.Value(in)
        x[e], before = after-before, after
    }
    return x
}
```

## A smallest set with a certificate

The method of Section 9.6 needs a rule to stop. We have two numbers after each round: the smallest value seen so far, and the bound $x^-(E)$ of the present point $x$. If they differ by less than 1 and all values are integers, then the smallest value seen is the smallest value of $f$.

The points of the method have fractions. But they can be written with integers. With $\gamma_k = 2/(k + 2)$ the point $x_k$ is the mean of the first $k$ greedy vectors with the factors $1, 2, \dots, k$. For $k = 1$ this is true. And if $z_k$ is the sum of these multiples and $T_k = k (k + 1)/2$ is the sum of the factors, then
$$ \frac{z_k + (k + 1) s_k}{T_{k+1}} = \frac{k}{k + 2} \cdot \frac{z_k}{T_k} + \frac{2}{k + 2} \, s_k . $$
So we keep the integer vector $z$ and the integer $T$, and compute without errors.

::: algorithm alg:subm-minimum-norm (Smallest set with a certificate) {lean="none: checked by the Go tests"}
Input: a submodular $f$ with integer values on the subsets of $E$, with $f(\emptyset) = 0$ and $\lvert E \rvert = n \ge 1$, and a limit $N$.

Output: a set $S$ with the smallest value and a point $z/T$ of $B(f)$ that proves it, or "not finished".

1. set $z = 0$, $T = 0$ and $S = \emptyset$, and take any order of $E$
2. for $j = 1, \dots, N$:
3. | ask for $f(E_1), \dots, f(E_n)$, the values of the first sets of the order, and let $s$ be the greedy vector
4. | if some $f(E_i) < f(S)$, set $S$ to a set $E_i$ with the smallest value
5. | add $j \cdot s$ to $z$ and $j$ to $T$
6. | if $f(S) \cdot T - z^-(E) < T$, return $S$ and $z/T$
7. | sort $E$ such that the entries of $z$ rise
8. return "not finished"
:::

::: proposition prop:subm-rounds (The method is correct and stops) {lean="none: checked by the Go tests"}
Let $\lvert f(S) \rvert \le F$ for all $S$, with an integer $F \ge 1$.

1. If @alg:subm-minimum-norm returns $S$ and $x = z/T$, then $x \in B(f)$, and $f(S)$ is the smallest value of $f$.
2. It returns after at most $288 n F^2$ rounds, if the limit $N$ allows them. Each round asks $n$ questions and does $O(n \log n)$ other steps, if one operation with an integer is one step.
:::

::: proof
*Part 1.* The vector $x$ is a mean of points of $B(f)$, so it is in $B(f)$. The test says $f(S) - x^-(E) < 1$. By @eq:subm-easy-half the smallest value lies between $x^-(E)$ and $f(S)$. It is an integer, so it is $f(S)$.

*The size of the points.* For $x \in B(f)$ and each $S$ we have $x(S) \le F$ and $x(S) = f(E) - x(E \setminus S) \ge -2F$. So the positive entries have a sum of at most $F$ and the negative ones a sum of at least $-2F$. Hence $\lVert x \rVert \le 3F$, and two points of $B(f)$ have at most the distance $D = 6F$.

*A small gap.* The points $x_k = z_k/T_k$ follow the steps of Section 9.6, but $x_1$ is the greedy vector of an arbitrary order. Let $\varepsilon_k$ be the gap @eq:subm-gap at $x_k$, and let $h_k = \tfrac12 \lVert x_k \rVert^2 - \tfrac12 \lVert x^* \rVert^2$. Because $\lVert s_k - x_k \rVert \le D$, one step satisfies
$$ h_{k+1} \le h_k - \gamma_k \varepsilon_k + \tfrac12 \gamma_k^2 D^2 . $$
For $k = 1$ we have $h_1 \le \tfrac12 \lVert x_1 \rVert^2 \le \tfrac18 D^2$. So the induction in the proof of @prop:gdes-frank-wolfe gives $h_k \le \frac{2D^2}{k + 2}$ for all $k \ge 1$. Let $m \ge 1$, and add the inequality of one step for $k = m, \dots, 2m - 1$. The sum of the $\gamma_k$ is at least $\frac{2m}{2m + 1}$. The sum of the $\gamma_k^2$ is at most $\sum_k \frac{4}{(k+1)(k+2)} = \frac{4m}{(m+1)(2m+1)}$. And $h_m \le \frac{2D^2}{m + 1}$. So the smallest $\varepsilon_k$ of this range is at most
$$ \frac{2m + 1}{2m} \Bigl( \frac{2D^2}{m + 1} + \frac{2m D^2}{(m + 1)(2m + 1)} \Bigr) = \frac{(3m + 1) D^2}{m (m + 1)} \le \frac{4D^2}{m + 1} . $$

For $m = 72 n F^2$ the smallest gap of the range is at most $144 F^2/(m + 1) < 2/n$.

*Part 2.* By @prop:subm-rounding some set of the rising order of this $x_k$ has the smallest value. The round $k + 1 \le 2m$ asks for it. Now take the range from $2m$ to $4m - 1$. It contains an $x_k$ with a gap below $2/n$ as well. By the same proposition $\min f - x_k^-(E) < 1$. In the round $k$ the set $S$ is already a smallest one, so the test in line 6 succeeds. This is at most the round $4m - 1 < 288 n F^2$.
:::

The bound grows with $F^2$ and not with the number of digits of $F$. So the method is not a polynomial algorithm, unlike the one of @prop:subm-polynomial. If $F$ is at most a power of $n$, the bound is polynomial in $n$. In many cases far fewer rounds are enough. For the workshop the bound is $288 \cdot 3 \cdot 36 = 31104$ rounds, and the method needs 4. Here is the routine.

```go file=examples/C7/submodular/minimize.go region=minimize
// Minimize finds a set with the smallest value of a submodular f with f(empty) = 0. It stops when the certificate is
// complete, or after the given number of rounds.
func Minimize(f Function, limit int) (a Answer, proved bool) {
    order := Falling(make([]int, f.N))
    a = Answer{Set: make([]bool, f.N), Sum: make([]int, f.N)}
    for a.Rounds < limit {
        a.Rounds++
        a.Weight += a.Rounds
        in, before := make([]bool, f.N), 0
        for _, e := range order {
            in[e] = true
            after := f.Value(in)
            if after < a.Value {
                a.Value, a.Set = after, slices.Clone(in)
            }
            a.Sum[e] += a.Rounds * (after - before)
            before = after
        }
        if a.Value*a.Weight-Negative(a.Sum) < a.Weight {
            return a, true
        }
        slices.SortStableFunc(order, func(d, e int) int { return a.Sum[d] - a.Sum[e] })
    }
    return a, false
}
```

The tests compare it with a complete search for up to twelve elements, and with flows for larger cuts (@exr:subm-random-cuts).

## Places for shops

A town has ten by ten blocks. We number the rows and the columns from 0 to 9. A shop serves the square of five by five blocks around it, as far as it lies in the town. There are ten free places:

| Place | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Column | 0 | 1 | 4 | 4 | 4 | 5 | 6 | 7 | 8 | 9 |
| Row | 4 | 4 | 0 | 4 | 7 | 0 | 2 | 9 | 5 | 3 |

Which places serve the most blocks? The greedy choice is short.

```go file=examples/C7/submodular/maximize.go region=choose
// Choose takes k times an element with the largest extra value. It returns the elements and the value after each step.
func Choose(f Function, k int) (chosen, values []int) {
    in, value := make([]bool, f.N), 0
    for range min(k, f.N) {
        best, top := -1, 0
        for e := range f.N {
            if in[e] {
                continue
            }
            in[e] = true
            if v := f.Value(in); best < 0 || v > top {
                best, top = e, v
            }
            in[e] = false
        }
        in[best], value = true, top
        chosen, values = append(chosen, best), append(values, value)
    }
    return chosen, values
}
```

It takes the places 3, 6, 4, 8, 0, 7 one after the other. A complete search gives the best values for comparison:

| Number of shops | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Greedy choice | 25 | 41 | 56 | 67 | 77 | 83 |
| Best choice | 25 | 50 | 66 | 77 | 83 | 87 |

For two shops the places 4 and 6 serve 50 blocks without an overlap. The greedy choice takes the place 3 in the middle first, and then it can never get this pair. For six shops it has $83/87$ of the optimum, which is more than 95 percent. It asks $10 + 9 + 8 + 7 + 6 + 5 = 45$ questions, and there are 210 sets of six places.

::: check chk:subm-computing
1. Why does the test in line 6 use $z$ and $T$ and not the quotient?
2. A function has the values $0, \tfrac12, \tfrac13, \dots$ with fractions. How can you use @alg:subm-minimum-norm?
3. Compute the rounds 1 and 2 of the algorithm for the function with the values $0, 1, -1, -1$ on $\emptyset$, 1, 2, 12 and the first order 1, 2. When does it stop?
4. Compare the greedy choice for $k = 2$ in the town with the bound of @thm:subm-greedy-max.
:::
