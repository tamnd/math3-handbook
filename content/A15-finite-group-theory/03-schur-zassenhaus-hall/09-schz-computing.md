---
title: Computing complements and Hall subgroups
---

The proof of @thm:schz-abelian takes a sum over all cosets. For a quotient of order one million this is a long sum. The proof of @thm:schz-hall needs such a complement at many steps. A program can avoid the long sums. It turns the search for a complement into a small system of linear equations.

## Complements from linear equations

Let $N \trianglelefteq G$ be an elementary abelian $p$-group of order $p^d$, and let $Q = G/N$. We write $N$ as the vector space $\mathbb{F}_p^d$, with the addition in place of the product. The group $Q$ acts on it by conjugation, and we write $g \cdot v$ for the image $gvg^{-1}$ of $v \in N$. Suppose that $Q$ has a [[group-presentation|presentation]] $\langle x_1, \dots, x_r \mid w_1, \dots, w_s \rangle$. For each $i$ choose an element $g_i \in G$ in the coset $x_i$. A complement $H$ contains exactly one element of each coset of $N$. In the coset $x_i$ this is $v_ig_i$ with an unknown vector $v_i \in N$. Which vectors belong to a complement?

::: proposition prop:schz-linear (Equations for the complements) {lean="none: checked by the Go tests"}
In this situation:

1. For $v = (v_1, \dots, v_r) \in N^r$ the element $w_j(v_1g_1, \dots, v_rg_r)$ lies in $N$. It is the vector $L_j(v) + c_j$ with a linear map $L_j : N^r \to N$ and the constant $c_j = w_j(g_1, \dots, g_r)$.
2. The map $v \mapsto \langle v_1g_1, \dots, v_rg_r \rangle$ is a bijection from the solutions of the system $L_j(v) = -c_j$, $1 \le j \le s$, to the complements of $N$ in $G$.

So the number of complements is 0 or a power of $p$.
:::

::: proof
*Part 1.* The rules for a product and for an inverse are
$$
(vg)(v'g') = (v + g \cdot v')\,gg', \qquad (vg)^{-1} = (-g^{-1} \cdot v)\,g^{-1} .
$$ {#eq:schz-linear-rules}
In both rules the vector on the right depends linearly on $v$ and $v'$. By induction on the length of a word $w$ we get $w(v_1g_1, \dots, v_rg_r) = L(v)\,w(g_1, \dots, g_r)$ with a linear map $L$. For a relator $w_j$ the element $w_j(g_1, \dots, g_r)$ has the image 1 in $Q$, so it is a vector $c_j$ in $N$.

*Part 2.* Let $v$ be a solution. Then the elements $v_ig_i$ satisfy the relators of $Q$. By von Dyck's theorem, @thm:pres-dyck, there is a homomorphism $\sigma : Q \to G$ with $\sigma(x_i) = v_ig_i$. The projection of $\sigma(x_i)$ to $Q$ is $x_i$, so the projection of $\sigma(q)$ is $q$ for each $q \in Q$. Hence $\sigma(Q)$ meets each coset of $N$ in one element, and it is a complement. It meets the coset $x_i$ in $v_ig_i$, so we can read $v$ from it. Conversely let $H$ be a complement, and let $v_ig_i$ be its element in the coset $x_i$. The projection $H \to Q$ is an isomorphism, so the elements $v_ig_i$ generate $H$ and satisfy the relators. Hence $v$ is a solution, and $H$ is its image.
:::

The system has $rd$ unknowns and $sd$ equations over $\mathbb{F}_p$. The order of $Q$ does not occur in these numbers. With more generators and relators than necessary the statement stays true.

::: example ex:schz-linear (Two small systems)
Let $N = V_4$ in $A_4$. The quotient is $\langle x \mid x^3 \rangle$, and we take $g = (1\ 2\ 3)$ for $x$. By @eq:schz-linear-rules
$$
(vg)^3 = v + g \cdot v + g^2 \cdot v .
$$
The element $g$ permutes the three vectors other than 0 in a cycle, and the sum of these vectors is 0. So the equation holds for each $v$. There are four solutions, and these are the four complements of @fig:schz-complements.

Let $N$ be the center of $\mathrm{SL}_2(3)$, which has order 2. The quotient is isomorphic to $A_4 = \langle a, b \mid a^2, b^3, (ab)^3 \rangle$. An element $g_1$ in the coset $a$ has order 4, so $c_1 = g_1^2$ is the vector $1 \in \mathbb{F}_2$. The group $N$ is central, so the first relator gives the equation $2v_1 = -1$, that is, $0 = 1$ in $\mathbb{F}_2$. There is no solution and no complement. We need no Sylow subgroup to see it.
:::

If $p$ does not divide $|Q|$, then the system always has a solution, and any two solutions differ by a conjugation with an element of $N$. That is @thm:schz-abelian. If $p$ divides $|Q|$, both parts can fail, as the examples show.

## Down a chief series

::: algorithm alg:schz-hall (A Hall subgroup of a solvable group) {lean="none: checked by the Go tests"}
Input: a finite solvable group $G$ and a set $\pi$ of primes. Output: a Hall $\pi$-subgroup of $G$.

1. Compute a chief series $1 = G_0 < G_1 < \dots < G_n = G$. Put $K = G$ and $i = n$.
2. If $i = 0$, stop with the answer $K$.
3. Let $p$ be the prime such that $G_i/G_{i-1}$ is a $p$-group. If $p \in \pi$, keep $K$. Otherwise solve the linear system for a complement $H/G_{i-1}$ of $G_i/G_{i-1}$ in $K/G_{i-1}$, and replace $K$ by $H$.
4. Decrease $i$ by 1 and go to step 2.
:::

Why does it work? We claim that before each step $G_i \le K$, and that $K/G_i$ is a Hall $\pi$-subgroup of $G/G_i$. At the start both groups are trivial. Let the claim hold for $i$. If $p \in \pi$, then $|K/G_{i-1}| = |K/G_i|\,|G_i/G_{i-1}|$ is a $\pi$-number, and the index $|G : K|$ has not changed. If $p \notin \pi$, then $p$ does not divide $|K/G_i|$. So @thm:schz-abelian gives the complement $H/G_{i-1}$, and its order $|K/G_i|$ is a $\pi$-number. Its index in $G/G_{i-1}$ is $|G : K|\,|G_i/G_{i-1}|$, a $\pi'$-number. In both cases the claim holds for $i - 1$. For $i = 0$ it says that $K$ is a Hall $\pi$-subgroup of $G$. This is also a second proof that Hall subgroups exist.

Here is the loop in Go. The function `Complement` returns the complement that belongs to one solution of the linear system, and the number of all solutions. The list `pi` holds the primes in $\pi$.

```go file=examples/A15/hall/hall.go region=hall
k := series[len(series)-1] // the whole group
for i := len(series) - 1; i > 0; i-- {
    p := Primes(len(series[i]) / len(series[i-1]))[0]
    if !slices.Contains(pi, p) {
        k, _ = Complement(t, k, series[i], series[i-1], p)
    }
}
return k
```

::: example ex:schz-algorithm (Two runs in $S_4$)
Take the chief series $1 < V_4 < A_4 < S_4$. The table shows the order of $K$ after each step.

| step | factor | $\pi = \{2\}$ | order of $K$ | $\pi = \{3\}$ | order of $K$ |
| --- | --- | --- | --- | --- | --- |
| start | | | 24 | | 24 |
| $i = 3$ | $S_4/A_4$, order 2 | keep | 24 | complement | 12 |
| $i = 2$ | $A_4/V_4$, order 3 | complement | 8 | keep | 12 |
| $i = 1$ | $V_4$, order 4 | keep | 8 | complement | 3 |

For $\pi = \{2\}$ the second step finds a subgroup of order 2 in $S_4/V_4 \cong S_3$. There are three choices, and they give the three Sylow 2-subgroups. For $\pi = \{3\}$ the last step solves the first system of @ex:schz-linear.
:::

The program of this section works with a full multiplication table, so it is only for small groups. It takes the walk through all elements of $Q$ as its presentation. The tests compare it with a list of all subgroups, for fourteen groups of this chapter. The largest one has order 168. A computer algebra system stores a solvable group by a series with cyclic factors and the rules for its generators, as in @alg:pgrp-collection. Then every quotient $K/G_i$ has a short presentation at hand. In this way one finds Hall subgroups, Sylow systems and Carter subgroups of groups that are too large for a table [@holt2005, Chapters 7 and 8].

A program can say "yes" with a list of elements. For a group that is not solvable a "no" costs more. We know that $A_5$ has no subgroup of order 15 from an argument and not from a search. For solvable groups the question of the opening has a full answer: every set of primes has its Hall subgroup, and up to conjugation there is one.

::: check chk:schz-computing
1. Write the equation for a complement of the subgroup of order 2 in $\mathbb{Z}/4$, and for a subgroup of order 2 in $\mathbb{Z}/2 \times \mathbb{Z}/2$. How many solutions are there?
2. Let $N = V_4$ in $S_4$, with $S_4/V_4 \cong \langle a, b \mid a^2, b^3, (ab)^2 \rangle$. Take $g_1 = (1\ 2)$ and $g_2 = (1\ 2\ 3)$. Find the condition that the first relator puts on $v_1$.
3. In which steps of @alg:schz-hall for $\pi = \{2, 5\}$ and $S_3 \times D_5$ does the subgroup $K$ change?
:::
