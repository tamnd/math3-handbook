---
title: Greedy choices
---

A greedy construction makes the best choice at each step and never goes back. It is fast and easy to describe. The work is in the proof. We must show that the greedy rule never gets stuck and that its result is good enough. Sometimes the rule fails, and then a small example shows where.

## Egyptian fractions

The scribes of ancient Egypt wrote fractions as sums of unit fractions $1/n$ with distinct denominators, such as $3/4 = 1/2 + 1/4$. Can every fraction between 0 and 1 be written in this way? Among the rules in his Liber Abaci of 1202, Leonardo of Pisa gave a greedy one [@sigler2002]: take the largest unit fraction that is not more than what remains, and repeat.

::: proposition prop:cons-egyptian (The greedy method for Egyptian fractions)
Let $p$ and $q$ be positive integers with $p < q$. The greedy method writes $p/q$ as a sum of unit fractions with distinct denominators, and it uses at most $p$ of them.
:::

::: proof
Let $r = p/q$ be what remains, in lowest terms, with $0 < r < 1$. The largest unit fraction $1/n$ with $1/n \le r$ has $n = \lceil q/p \rceil$. So $n - 1 < q/p \le n$, which gives

$$
(n - 1) p < q \le np \qquad \text{and} \qquad \frac{1}{n} \le \frac{p}{q} < \frac{1}{n - 1}.
$$ {#eq:cons-ceiling}

Here $n \ge 2$, since $p < q$. What remains after the step is

$$
\frac{p}{q} - \frac{1}{n} = \frac{np - q}{qn}.
$$

Its numerator satisfies $0 \le np - q < p$ by @eq:cons-ceiling, and reducing the fraction can only lower the numerator. So the numerator of what remains goes down at each step. It cannot go down forever, so after at most $p$ steps what remains is 0 and the method stops.

The denominators are distinct. By @eq:cons-ceiling what remains is less than

$$
\frac{1}{n - 1} - \frac{1}{n} = \frac{1}{n(n - 1)} \le \frac{1}{n}.
$$

So the next unit fraction is less than $1/n$, and its denominator is larger than $n$. The denominators grow at each step.
:::

The numerator is a monovariant, as in Chapter 3: a natural number that goes down at each step. J. J. Sylvester gave this proof in 1880 [@sylvester1880]. The left side of @fig:cons-greedy shows the method on $7/15$. The first step takes $1/3$ and leaves $2/15$. The second takes $1/8$, since $\lceil 15/2 \rceil = 8$, and leaves $1/120$. So $7/15 = 1/3 + 1/8 + 1/120$.

::: figure fig:cons-greedy {fig=d11-cons-greedy}
Left: the greedy method writes $7/15$ as $1/3 + 1/8 + 1/120$. The top bar has length 1 with $7/15$ shaded, and below it the three unit fractions fill the same length; the last one is a sliver. Right: coins of values 1, 3 and 4 and the amount 6. Greedy takes the largest coin that fits and uses three coins, $4 + 1 + 1$, but two coins, $3 + 3$, are enough.
:::

The proof gives a bound of $p$ terms, and the method does not always use few terms or small denominators. For $5/121$ the greedy method gives

$$
\frac{5}{121} = \frac{1}{25} + \frac{1}{757} + \frac{1}{763309} + \frac{1}{873960180913} + \frac{1}{1527612795642093418846225},
$$

while $5/121 = 1/33 + 1/121 + 1/363$ uses three terms and small denominators. The greedy method proves that an expansion exists. It does not find the best one.

The program in examples/D11/debruijn runs the method with exact fractions of any size. The rest r is a fraction a/b in lowest terms, and $\lceil b/a \rceil$ is computed as $\lfloor (b + a - 1)/a \rfloor$.

```go file=examples/D11/debruijn/debruijn.go region=greedy
for r.Sign() > 0 {
    a, b := r.Num(), r.Denom()
    n := new(big.Int).Add(b, new(big.Int).Sub(a, big.NewInt(1)))
    n.Quo(n, a) // n = ceil(b/a)
    dens = append(dens, n)
    r.Sub(r, new(big.Rat).SetFrac(big.NewInt(1), n))
}
```

The tests run it on every fraction with a denominator up to 60. Each time the denominators increase, the sum is right, and there are at most $p$ terms.

## When greedy fails

Pay an amount with coins, using as few coins as possible. The greedy rule takes the largest coin that fits, again and again. With coins of 1, 3 and 4, the amount 6 shows the failure: greedy pays $4 + 1 + 1$ with three coins, but $3 + 3$ uses two. The right side of @fig:cons-greedy shows both. With the coins 1, 2, 5 and 10 greedy is always best, and @exr:cons-coins-best proves it by an exchange argument.

A greedy rule can fail to be best and still be good enough. The [[greedy-coloring|greedy colouring]] of D1 (@alg:greedy-coloring) colours the vertices one at a time, each with the smallest colour that no neighbour has yet. It may use more colours than needed, but it never uses more than $\Delta + 1$, where $\Delta$ is the largest degree. Here is a second example of this kind.

::: example ex:cons-independent (A large set with no edges)
A set of vertices of a graph is independent when no edge joins two of its vertices. Let a graph have $n$ vertices, and let each vertex have degree at most $\Delta$. Then the graph has an independent set with at least $n/(\Delta + 1)$ vertices.

The greedy rule: choose any vertex, put it in the set, and delete it together with its neighbours. Repeat while vertices remain. The chosen vertices are independent, since the neighbours of each chosen vertex were deleted before the next choice. Each step deletes at most $\Delta + 1$ vertices, so there are at least $n/(\Delta + 1)$ steps, and the set has at least $n/(\Delta + 1)$ vertices.
:::

The bound is sharp: a graph made of $n/(\Delta + 1)$ copies of the complete graph $K_{\Delta + 1}$ has no larger independent set, since each copy holds at most one of its vertices. @exr:cons-caro-wei makes the greedy rule choose more carefully and gets a better bound when the degrees differ.

::: check chk:cons-greedy
1. Run the greedy method on $3/7$.
2. Why does @eq:cons-ceiling give $n \ge 2$?
3. Find the smallest amount for which greedy fails with the coins 1, 3 and 4.
4. In @ex:cons-independent, apply the rule to the cycle $C_6$. Which sizes can the set have, depending on the choices, and what does the bound promise?
:::
