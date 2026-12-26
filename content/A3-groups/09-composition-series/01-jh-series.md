---
title: Breaking a group into pieces
---

A positive integer breaks into primes, and a prime does not break further. A finite group breaks into pieces in a similar way. Take $G = \mathbb{Z}/12$. The subgroup $\langle 2 \rangle = \{0, 2, 4, 6, 8, 10\}$ has index 2, and inside it $\langle 4 \rangle = \{0, 4, 8\}$ has index 2 again. This gives a chain
$$ \mathbb{Z}/12 \supseteq \langle 2 \rangle \supseteq \langle 4 \rangle \supseteq \{0\} $$
with the quotients $(\mathbb{Z}/12)/\langle 2 \rangle \cong \mathbb{Z}/2$, then $\langle 2 \rangle / \langle 4 \rangle \cong \mathbb{Z}/2$, then $\langle 4 \rangle / \{0\} \cong \mathbb{Z}/3$. Every subgroup of an abelian group is normal, so each quotient is a group. The chain $\mathbb{Z}/12 \supseteq \langle 2 \rangle \supseteq \langle 6 \rangle \supseteq \{0\}$ gives the quotients $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/2$, and the chain $\mathbb{Z}/12 \supseteq \langle 3 \rangle \supseteq \langle 6 \rangle \supseteq \{0\}$ gives $\mathbb{Z}/3$, $\mathbb{Z}/2$, $\mathbb{Z}/2$. The order of the pieces changes, and the pieces stay the same. This chapter proves that this always happens.

## Subnormal series

::: definition def:jh-subnormal-series (Subnormal series)
A **subnormal series** of a group $G$ is a chain of subgroups
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\} $$
in which each $G_{i+1}$ is a normal subgroup of $G_i$. The number $n$ is the length of the series.
:::

::: lean def:jh-subnormal-series
:::

::: definition def:jh-factors (Factors of a series)
The factors of the subnormal series of @def:jh-subnormal-series are the quotient groups $G_0/G_1, G_1/G_2, \dots, G_{n-1}/G_n$.
:::

::: lean def:jh-factors
:::

The last factor is $G_{n-1}/\{e\} \cong G_{n-1}$. The definition allows $G_i = G_{i+1}$, and then the factor $G_i/G_{i+1}$ is trivial. For a finite group, Lagrange's theorem (@thm:cos-lagrange) gives $|G_i| = |G_i/G_{i+1}| \cdot |G_{i+1}|$ for each $i$, and so
$$ |G| = |G_0/G_1| \cdot |G_1/G_2| \cdots |G_{n-1}/G_n| . $$
The order of the group is the product of the orders of the factors, as an integer is the product of its prime factors.

Each $G_{i+1}$ needs to be normal in the term before it, and not in all of $G$. In $D_4$ the chain
$$ D_4 \supseteq \{e, r^2, s, r^2 s\} \supseteq \{e, s\} \supseteq \{e\} $$
is a subnormal series: each step has index 2, and a subgroup of index 2 is normal (@prop:hom-index-two). But $\{e, s\}$ is not normal in $D_4$, since $r s r^{-1} = r^2 s$. This is the reason for the word subnormal.

## Composition series

Some series can be made longer. In $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$ the first factor is $\mathbb{Z}/4$, and the subgroup $\langle 2 \rangle$ fits between $\mathbb{Z}/12$ and $\langle 4 \rangle$. No subgroup fits into a step whose factor is a simple group (@def:alt-simple-group):

::: lemma lem:jh-maximal-simple (Simple factors)
Let $N$ be a normal subgroup of $G$ with $N \neq G$. The quotient $G/N$ is simple exactly when no normal subgroup $M$ of $G$ satisfies $N \subsetneq M \subsetneq G$.
:::

::: proof
By the correspondence theorem (@thm:hom-correspondence), $M \mapsto M/N$ is a bijection from the normal subgroups $M$ of $G$ that contain $N$ to the normal subgroups of $G/N$. The subgroups $N$ and $G$ go to $\{N\}$ and $G/N$, and $G/N \neq \{N\}$ since $N \neq G$. So $G/N$ has no normal subgroups except these two exactly when $G$ has no normal subgroup strictly between $N$ and $G$.
:::

::: lean lem:jh-maximal-simple
:::

A normal subgroup $N \neq G$ with this property is a maximal normal subgroup of $G$. In $\mathbb{Z}/12$ the maximal normal subgroups are $\langle 2 \rangle$ and $\langle 3 \rangle$, of prime index.

::: definition def:jh-composition-series (Composition series)
A **composition series** of a group $G$ is a subnormal series whose factors are all simple groups. Its factors are the **composition factors** of the series.
:::

::: lean def:jh-composition-series
:::

A simple group is not trivial, so the terms of a composition series decrease strictly. By @lem:jh-maximal-simple each $G_{i+1}$ is a maximal normal subgroup of $G_i$, and no subgroup can be put between two terms. The three chains of $\mathbb{Z}/12$ at the start of this section are composition series, with factors of prime order. The chain $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$ is not. A simple group $G$ has the composition series $G \supseteq \{e\}$ of length 1, and the trivial group has the composition series $\{e\}$ of length 0.

In a cyclic group the subgroups are the $\langle g^{n/d} \rangle$, one for each divisor $d$ of the order $n$ (@thm:cos-cyclic-subgroups), and they are all normal. So a composition series of $\mathbb{Z}/n$ is a path down its lattice of subgroups that falls by a prime index at each step, as in @fig:jh-z12-paths.

::: figure fig:jh-z12-paths {fig=a3-jh-z12-paths width=0.95}
The lattice of subgroups of $\mathbb{Z}/12$, drawn as in @fig:cos-lattice-z12, three times. Each panel colours one path from $\mathbb{Z}/12$ down to $\{0\}$ that falls by a prime index at each step, with its factors. These three paths are the three composition series of $\mathbb{Z}/12$.
:::

::: proposition prop:jh-existence (Composition series exist)
Every finite group has a composition series.
:::

::: proof
We use induction on $|G|$. If $|G| = 1$, then $G = \{e\}$ is a composition series of length 0. Let $|G| > 1$. The normal subgroups $N$ of $G$ with $N \neq G$ form a finite set, and the set is not empty, since it contains $\{e\}$. Choose such an $N$ of the largest order. A normal subgroup $M$ with $N \subsetneq M \subsetneq G$ would have a larger order than $N$, so there is none, and $G/N$ is simple by @lem:jh-maximal-simple. Since $|N| < |G|$, the induction hypothesis gives a composition series $N = N_0 \supseteq \dots \supseteq N_k = \{e\}$. Then $G \supseteq N_0 \supseteq \dots \supseteq N_k$ is a composition series of $G$.
:::

The group $\mathbb{Z}$ is infinite, and it has no composition series (@prop:jh-z-no-series).

## Finding a composition series by computer

The proof of @prop:jh-existence is an algorithm. For a group given by its table, the program finds the subgroups with @alg:cos-all-subgroups, keeps the normal ones, and goes down one step at a time.

::: algorithm alg:jh-maximal-normal (Maximal normal subgroups)
Input: the table of a finite group $G$, the list of its subgroups, and a subgroup $K$. Output: the maximal normal subgroups of $K$.

1. Keep the subgroups $N$ of $G$ with $N \subseteq K$, $N \neq K$, and $x y x^{-1} \in N$ for all $x \in K$ and $y \in N$.
2. Return those kept $N$ that lie in no larger kept subgroup.
:::

For a composition series of $G$, put $K = G$, and replace $K$ by one of its maximal normal subgroups until $K = \{e\}$. In the package `series`, a subgroup is a sorted list of elements, and the helper `contains` tests inclusion.

```go file=examples/A3/series/series.go region=maximal
var normal [][]int
for _, n := range subs {
    if len(n) < len(k) && NormalIn(t, k, n) {
        normal = append(normal, n)
    }
}
var maximal [][]int
for _, n := range normal {
    top := true
    for _, m := range normal {
        if len(m) > len(n) && contains(m, n) {
            top = false
            break
        }
    }
    if top {
        maximal = append(maximal, n)
    }
}
```

The tests in `examples/A3/series/` run the program on $\mathbb{Z}/12$, $\mathbb{Z}/60$, $\mathbb{Z}/24$, $S_4$, $D_6$, $Q_8$ and $A_5$. They also list all composition series: 3 for $\mathbb{Z}/12$, 12 for $\mathbb{Z}/60$, 3 for $S_4$, 4 for $D_6$ and 1 for $A_5$. In each group all the series have the same factor orders. The next section proves that this holds in every finite group.

::: check chk:jh-series
1. Write down a composition series of $\mathbb{Z}/30$ and its factors.
2. Is $D_4 \supseteq \langle r \rangle \supseteq \{e\}$ a composition series? If not, put one more subgroup into it.
3. Find all composition series of $S_3$.
:::
