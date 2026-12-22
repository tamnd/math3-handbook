---
title: Computing return times and progressions
---

## The law of a return time

For the law of the return time to a word of coin tosses we follow the whole measure $\mu_A$ in place of single points. The state is the last $k$ tosses, a number $s$ with $k$ binary digits. One toss leads from $s$ to $2s$ or $2s + 1$ modulo $2^k$, each with the probability $\frac12$.

::: algorithm alg:prc-returns (Law of the return time to a word)
1. input: the word $w$, written as a number with $k$ binary digits, and a number $n$ of steps
2. let the mass $1$ be at the state $w$, and $0$ at the others
3. for $t = 1, \dots, n$: move half of the mass of each state $s$ to $2s$ and half to $2s + 1$, modulo $2^k$. The mass that is now at $w$ is $P(r = t)$; take it away
4. return the numbers $P(r = 1), \dots, P(r = n)$
:::

```go file=examples/N16/recurrence/recurrence.go region=returns
law := make([]float64, n+1)
mass := make([]float64, 1<<k)
mass[w] = 1
for t := 1; t <= n; t++ {
    next := make([]float64, 1<<k)
    for s, p := range mass {
        next[2*s%(1<<k)] += p / 2
        next[(2*s+1)%(1<<k)] += p / 2
    }
    law[t] = next[w]
    next[w] = 0
    mass = next
}
return law
```

For $w = 000$ the program gives the numbers in @eq:prc-law. They are fractions with powers of $2$ below, so floating point is exact here. For each of the eight words of three letters the sum of $t P(r = t)$ up to $t = 600$ is $8$ to $12$ digits, as Kac's theorem says.

For a rotation we replace $\alpha$ by a fraction $\frac pq$ and count points of $\mathbb{Z}/q$. With the Fibonacci numbers $\frac{514229}{832040}$ and $A = \{0, \dots, 83203\}$ the return times $5$, $8$ and $13$ occur $8179$, $36836$ and $38189$ times. The sum of all return times is $832040$, the number of all points, as in @eq:prc-kac.

## Van der Waerden numbers

To find $W(r, k)$ we extend a coloring by one number at a time, and go back when this is not possible.

::: algorithm alg:prc-vdw (Longest colorings by backtracking)
1. input: the number $r$ of colors and the length $k$
2. start with the empty coloring. A coloring of $1, \dots, m$ is good if no progression of $k$ terms has one color
3. for a good coloring of $1, \dots, m$ and each color $q$, give the color $q$ to $m + 1$. If no progression that ends at $m + 1$ has one color, go on with the new coloring by step 3
4. return the largest $m$ of all good colorings that were found. The number $W(r, k)$ is $m + 1$
:::

The search ends by @cor:prc-vdw-finite, and it sees each good coloring, because the first part of a good coloring is good. The program takes a new color only in the order $0, 1, 2, \dots$, which removes the colorings that differ only in the names of the colors.

```go file=examples/N16/recurrence/recurrence.go region=vdw
c := []int{}
var extend func(used int)
extend = func(used int) {
    if len(c) > best {
        best, found = len(c), nil
    }
    if len(c) == best {
        found = append(found, append([]int{}, c...))
    }
    for q := 0; q < r && q <= used; q++ {
        c = append(c, q)
        if !ends(c, k) {
            extend(max(used, q+1))
        }
        c = c[:len(c)-1]
    }
}
extend(0)
return best, found
```

The program finds $W(2, 3) = 9$, $W(3, 3) = 27$ and $W(2, 4) = 35$ in less than a second. There are $3$, $8$ and $14$ longest colorings up to the names of the colors.

::: check chk:prc-computing
1. Follow @alg:prc-returns by hand for the word $01$ and find $P(r = 2)$ and $P(r = 3)$.
2. Why is it enough to test the progressions that end at $m + 1$?
:::
