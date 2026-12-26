---
title: Vieta jumping
---

The opening of the chapter turned one solution of an equation into a smaller one by swapping a root of a quadratic for the other root. The two roots of $x^2 - sx + q = 0$ have sum $s$ and product $q$, so one root gives the other without solving the equation.

::: definition def:oly-vieta-jump (Vieta jump)
Let $F(x, y) = x^2 - B(y) x + C(y)$, where $B$ and $C$ are polynomials with integer coefficients. If $(x, y)$ is an integer solution of $F(x, y) = 0$, then
$$
x' = B(y) - x, \qquad \text{and} \qquad x' = C(y)/x \ \text{ if } x \neq 0 ,
$$
is the other root, and $(x', y)$ is again an integer solution. The step from $(x, y)$ to $(x', y)$, or the same step in $y$, is a Vieta jump. A descent (@prop:dio-descent) that uses such jumps is called **Vieta jumping**.
:::

::: lean def:oly-vieta-jump
:::

The first form of $x'$ shows that it is an integer. The second form bounds its size and sign. Here is the problem of the opening.

::: proposition prop:oly-imo1988 (IMO 1988, Problem 6)
If $a$ and $b$ are positive integers and $k = (a^2 + b^2)/(ab + 1)$ is an integer, then $k$ is a square.
:::

::: proof
Suppose that $k$ is not a square. Among the solutions of $x^2 + y^2 = k(xy + 1)$ in positive integers, which include $(a, b)$, choose one with $x + y$ least, and let $x \geq y$ by symmetry. The other root of $t^2 - ky \cdot t + (y^2 - k) = 0$ is
$$
x' = ky - x = \frac{y^2 - k}{x} .
$$
It is not 0, since $y^2 \neq k$. If $x' < 0$, then $x'^2 + y^2 = k(x'y + 1) \leq 0$, which is false. So $x' \geq 1$, and $x' < y^2/x \leq x$. Then $(x', y)$ is a solution in positive integers with $x' + y < x + y$, against the choice of $(x, y)$.
:::

Engel reports that none of the six members of the Australian problem committee could solve this problem, and that eleven students gave perfect solutions at the olympiad [@engel1998]. The same descent from a solution with quotient $k = m^2$ ends at $(m, 0)$ or $(0, m)$, as @fig:oly-vieta-descent shows. Read backwards, all solutions come from $x_0 = 0$, $x_1 = m$ and $x_{i+1} = m^2 x_i - x_{i-1}$.

::: figure fig:oly-vieta-descent {fig=t1-oly-vieta-descent width=0.55}
The descent for $x^2 - kxy + y^2 = k$ with $k = 4$ and $k = 9$, on logarithmic scales. Each jump replaces the larger entry by the other root, so the path crosses the diagonal $x = y$ at every step. For $k = 4$ it runs from $(21728, 5822)$ down to $(8, 2)$, and for $k = 9$ from $(18957, 2133)$ to $(3, 27)$. One more jump gives an entry 0.
:::

## Markov triples

In 1879 Markov studied the equation
$$
x^2 + y^2 + z^2 = 3xyz
$$
in his work on quadratic forms [@markov1879; @markov1880]. A solution in positive integers is a **Markov triple**, and its entries are Markov numbers. For fixed $x$ and $y$ the equation is a quadratic in $z$ with sum of roots $3xy$, so $z \mapsto 3xy - z$ is a Vieta jump, and likewise for $x$ and $y$. From $(1, 1, 1)$ the jumps give $(1, 1, 2)$, then $(1, 2, 5)$, then $(1, 5, 13)$ and $(2, 5, 29)$.

::: theorem thm:oly-markov-tree (The Markov tree)
Write a Markov triple as $x \leq y \leq z$. If it is not $(1, 1, 1)$ or $(1, 1, 2)$, then $x < y < z$, and the jump $z \mapsto 3xy - z$ gives a Markov triple whose largest entry is $y < z$. So every Markov triple comes from $(1, 1, 1)$ by a chain of Vieta jumps.
:::

::: proof
If $x = y$, then $z^2 = x^2(3z - 2)$, so $x \mid z$. With $z = xw$ this gives $w^2 = 3xw - 2$, so $w \mid 2$. Then $w = 1$ gives $(1, 1, 1)$ and $w = 2$ gives $(1, 1, 2)$. If $x < y = z$, then $x^2 = y^2(3x - 2) \geq y^2$, which is false. So $x < y < z$.

The roots of $f(t) = t^2 - 3xy \cdot t + x^2 + y^2$ are $z$ and $z' = 3xy - z = (x^2 + y^2)/z > 0$. Now $f(y) = x^2 - y^2(3x - 2) \leq x^2 - y^2 < 0$, so $y$ lies strictly between the roots: $z' < y < z$. The new triple $x, z', y$ has largest entry $y$. Repeating, the largest entry decreases until we reach $(1, 1, 2)$ or $(1, 1, 1)$, and $(1, 1, 2)$ jumps to $(1, 1, 1)$. Reversing the chain proves the last claim.
:::

From $x < y < z$ the jumps of $x$ and of $y$ give $3yz - x > z$ and $3xz - y > z$. So each triple other than the first three has one smaller neighbour and two larger ones, and the triples form the tree of @fig:oly-markov-tree. The Markov numbers below 1000 are 1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610 and 985. The branch $(1, 5, 13), (1, 13, 34), \dots$ consists of Fibonacci numbers, and the branch $(2, 5, 29), (2, 29, 169), \dots$ of Pell numbers.

::: figure fig:oly-markov-tree {fig=t1-oly-markov-tree width=1.0}
The Markov tree to depth 5. After $(1, 1, 1)$, $(1, 1, 2)$ and $(1, 2, 5)$, each triple $(x, y, z)$ has the two children $(x, z, 3xz - y)$ and $(y, z, 3yz - x)$. The lowest branch keeps $x = 1$ and holds the Fibonacci numbers of odd index.
:::

Frobenius conjectured in 1913 that each Markov number is the largest entry of only one triple. This uniqueness conjecture is still open [@aigner2013]. @alg:oly-markov lists the tree by jumps, and the test checks it against a search of all triples up to 200.

::: algorithm alg:oly-markov (The Markov triples up to a bound)
1. given a bound $L$; start a queue with $(1, 1, 1)$
2. while the queue is not empty, take a triple $(x, y, z)$ from it
3. | for each of the jumps to $(3yz - x, y, z)$, $(x, 3xz - y, z)$, $(x, y, 3xy - z)$
4. | | sort the new triple; if its largest entry is at most $L$ and it is new, add it to the queue
5. return the triples seen
:::

```go file=examples/T1/olympiad/olympiad.go region=markov
// Triple is a solution x <= y <= z of x^2 + y^2 + z^2 = 3xyz.
type Triple [3]int64

// Markov returns the Markov triples with largest entry at most limit. It
// starts at (1, 1, 1) and jumps each entry to its other root:
// z -> 3xy - z, and likewise for x and y. A jump that makes the largest
// entry larger leads to a child in the tree.
func Markov(limit int64) []Triple {
    sorted := func(x, y, z int64) Triple {
        t := Triple{x, y, z}
        slices.Sort(t[:])
        return t
    }
    seen := map[Triple]bool{{1, 1, 1}: true}
    queue := []Triple{{1, 1, 1}}
    for len(queue) > 0 {
        t := queue[0]
        queue = queue[1:]
        x, y, z := t[0], t[1], t[2]
        for _, u := range []Triple{
            sorted(3*y*z-x, y, z), sorted(x, 3*x*z-y, z), sorted(x, y, 3*x*y-z),
        } {
            if u[2] <= limit && !seen[u] {
                seen[u] = true
                queue = append(queue, u)
            }
        }
    }
    out := make([]Triple, 0, len(seen))
    for t := range seen {
        out = append(out, t)
    }
    slices.SortFunc(out, func(s, t Triple) int {
        return cmp.Or(cmp.Compare(s[2], t[2]), cmp.Compare(s[1], t[1]), cmp.Compare(s[0], t[0]))
    })
    return out
}
```

::: check chk:oly-vieta
1. Check that $(27, 240)$ satisfies $x^2 + y^2 = k(xy + 1)$ for an integer $k$, and jump down to an entry 0.
2. Find the children of $(5, 29, 433)$ in the Markov tree.
3. Show that a Markov triple $(x, y, z)$ with $x \leq y \leq z$ has $\gcd(x, y) = 1$.
:::
