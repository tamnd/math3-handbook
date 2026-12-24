---
title: Markov's equation
---

The first three values of the spectrum have one form:
$$ \sqrt5 = \sqrt{9 - \tfrac{4}{1^2}}, \qquad \sqrt8 = \sqrt{9 - \tfrac{4}{2^2}}, \qquad \frac{\sqrt{221}}{5} = \sqrt{9 - \tfrac{4}{5^2}} . $$
Which numbers follow $1, 2, 5$? Markov found the answer in the equation
$$ x^2 + y^2 + z^2 = 3xyz . $$ {#eq:dcfr-markov}

::: definition def:dcfr-markov-number (Markov number)
A **Markov number** is an entry of a solution of @eq:dcfr-markov in positive integers.
:::

A solution in positive integers is a [[markov-triple|Markov triple]]. We write its entries in the order $x \leq y \leq z$. The equation is symmetric, so this is no loss.

## The tree of solutions

Fix two entries, for example $x$ and $y$. Then $z$ is a root of $X^2 - 3xyX + x^2 + y^2$, and the other root is $3xy - z$. So each triple $(x, y, z)$ has three neighbors: replace one entry by the other root of its quadratic equation. T1 used the smaller neighbor. We need all three.

::: theorem thm:dcfr-markov-tree (The tree of Markov triples) {lean="none: Mathlib has no Markov equation; an exercise proves the descent step"}
Let $x \leq y \leq z$ be a Markov triple that is neither $(1, 1, 1)$ nor $(1, 1, 2)$.

1. We have $x < y < z$. The neighbor with $3xy - z$ in place of $z$ has the largest entry $y$. The neighbors with $3xz - y$ in place of $y$ and with $3yz - x$ in place of $x$ have these numbers as their largest entries, and $z < 3xz - y < 3yz - x$.
2. Draw an edge between two triples that are neighbors. Then all Markov triples form a tree with the root $(1, 1, 1)$. Its first triples are $(1,1,1)$, $(1,1,2)$, $(1,2,5)$, and from $(1, 2, 5)$ on each triple has exactly two neighbors with a larger largest entry.
:::

The plan of the proof is a descent. Exactly one neighbor has a smaller largest entry, so there is one way down from each triple, and it must end at the root.

::: proof
By @thm:oly-markov-tree we have $x < y < z$, and $(x, y, 3xy - z)$ is a triple with the largest entry $y$. For the other two neighbors $3xz - y \geq 3z - y > 2z$ and $(3yz - x) - (3xz - y) = (y - x)(3z + 1) > 0$. This proves the first part.

For the second part call the largest entry of a triple its height. The triple $(1, 1, 1)$ has the three neighbors $(1, 1, 2)$, which are the same triple. The triple $(1, 1, 2)$ has the neighbors $(1, 1, 1)$, and $(1, 2, 5)$ twice, because $3\cdot1\cdot2 - 1 = 5$. By the first part every other triple has exactly one neighbor of smaller height and two of larger height.

Start at any triple and go to the lower neighbor again and again. The height is a positive integer and falls, so the path ends, and it can only end at $(1, 1, 1)$. So the graph is connected. Suppose that it had a cycle. Take a triple of the largest height on the cycle. Two different neighbors never have the same height, so both of its neighbors on the cycle are lower, and they are different. But no triple has two lower neighbors. So there is no cycle, and the graph is a tree.
:::

@fig:dcfr-markov-tree shows five levels of the tree.

::: figure fig:dcfr-markov-tree {fig=t8-dcfr-markov-tree width=1.0}
The tree of the Markov triples from $(1, 2, 5)$ on. One child replaces the smallest entry and the other child replaces the middle one. The new largest entry is written in bold. The two thicker paths carry the triples with the entry $1$ (above) and with the entry $2$ (below).
:::

The upper thick path carries the triples with the entry $1$: the Markov numbers $1, 2, 5, 13, 34, 89, \dots$ are every second Fibonacci number. The lower thick path carries the triples with the entry $2$, and $1, 5, 29, 169, 985, \dots$ are every second Pell number (@exr:dcfr-edges).

Since every triple occurs once, a program needs no list of triples that it has seen. The largest entry grows at each step, so we can stop a branch when it passes a bound.

```go file=examples/T8/spectrum/spectrum.go region=tree
// Triple is a solution x <= y <= z of x^2 + y^2 + z^2 = 3xyz.
type Triple struct{ X, Y, Z int64 }

// Children returns the two neighbors of t with a larger largest entry. The
// triple t must be (1, 2, 5) or a triple above it in the tree.
func (t Triple) Children() [2]Triple {
    return [2]Triple{
        {t.X, t.Z, 3*t.X*t.Z - t.Y},
        {t.Y, t.Z, 3*t.Y*t.Z - t.X},
    }
}

// Triples returns the triples with largest entry at most bound, each once.
func Triples(bound int64) []Triple {
    var out []Triple
    for _, t := range []Triple{{1, 1, 1}, {1, 1, 2}} {
        if t.Z <= bound {
            out = append(out, t)
        }
    }
    stack := []Triple{{1, 2, 5}}
    for len(stack) > 0 {
        t := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if t.Z > bound {
            continue
        }
        c := t.Children()
        out, stack = append(out, t), append(stack, c[0], c[1])
    }
    return out
}
```

::: example ex:dcfr-markov-numbers (The Markov numbers up to 1000)
The program finds $13$ triples with a largest entry of at most $1000$. The Markov numbers are
$$ 1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610, 985 . $$
The numbers $\sqrt{9 - 4/m^2}$ for $m = 1, 2, 5, 13, 29$ are $2.2361$, $2.8284$, $2.9732$, $2.9961$, $2.9992$. The next one, for $m = 34$, is $2.9994$.
:::

## Markov's theorem

::: theorem thm:dcfr-markov (Markov, stated) {lean="none: Mathlib has no Lagrange spectrum"}
The numbers less than $3$ in the Lagrange spectrum are exactly the numbers $\sqrt{9 - 4/m^2}$, where $m$ is a Markov number. The Markov spectrum has the same elements below $3$. Every $\xi$ with $1/k(\xi) < 3$ is a quadratic irrational.
:::

This is **Markov's theorem on the spectrum**. He proved it in two papers on indefinite quadratic forms [@markov1879; @markov1880]. A complete proof is in [@aigner2013, Chapter 9]. By @prop:dcfr-period the period $2, 2, 1, 1, 1, 1$ gives the value for $m = 13$, and $2, 2, 2, 2, 1, 1$ gives the value for $m = 29$. We use the theorem only to describe the picture.

There are infinitely many Markov numbers, so infinitely many values lie below $3$ and tend to it. At $3$ itself something new happens: uncountably many numbers have $1/k(\xi) = 3$ (@exr:dcfr-uncountable).

## An open question

Each Markov number $m > 2$ is the largest entry of some triple: if $m$ occurs in a triple with a larger entry, go down until it is the largest. Does it determine the triple? For $m \leq 1000$ the list shows $13$ numbers and $13$ triples, so it does. The conjecture that this holds for all $m$ is called the uniqueness conjecture, and Aigner dates it to a paper of Frobenius of 1913 [@aigner2013]. As of 2026-12-24 it is open. It is proved for a power of a prime [@langtan2007], and @exr:dcfr-prime-power gives a proof.

::: check chk:dcfr-markov
1. Find the three neighbors of $(2, 5, 29)$.
2. Go down from $(5, 29, 433)$ to $(1, 1, 1)$.
3. Compute $\sqrt{9 - 4/m^2}$ for $m = 5$ as a fraction with a square root, and compare with @ex:dcfr-constants.
4. Why does the proof that there is no cycle need that no two neighbors have the same height?
:::
