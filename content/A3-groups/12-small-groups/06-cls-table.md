---
title: The table
---

The sections so far found every group of order at most 15. This section collects them in one table and turns the table into a method: given a group of order at most 15, you compute its profile and read off its name. For example, $U(20)$ has the eight elements $1, 3, 7, 9, 11, 13, 17, 19$. Squaring modulo 20 gives $9^2 = 11^2 = 19^2 = 1$, while $3^2 = 7^2 = 13^2 = 17^2 = 9$. So the profile is $1{:}1 \ 2{:}3 \ 4{:}4$, and $U(20) \cong \mathbb{Z}/4 \times \mathbb{Z}/2$.

## The 28 groups

::: theorem thm:cls-table (The groups of order at most 15)
Up to isomorphism there are exactly 28 groups of order at most 15, listed in the table below. Every group of order $n \leq 15$ is isomorphic to exactly one group of order $n$ in the table.
:::

::: proof
For $n = 1$ there is one group. For $n = 2, 3, 5, 7, 11, 13$ use @prop:cls-prime, for $n = 4, 9$ use @prop:cls-p-squared, for $n = 6, 10, 14$ use @prop:cls-2p, and for $n = 15$ use @thm:cls-pq. For $n = 8$ use @thm:cls-order-eight, and for $n = 12$ use @thm:cls-order-twelve. These give $1 + 6 + 2 \cdot 2 + 3 \cdot 2 + 1 + 5 + 5 = 28$ groups.
:::

| $n$ | group | order profile | center | subgroups | also known as |
| --- | --- | --- | --- | --- | --- |
| 1 | $\mathbb{Z}/1$ | $1{:}1$ | 1 | 1 | the trivial group |
| 2 | $\mathbb{Z}/2$ | $1{:}1 \ 2{:}1$ | 2 | 2 | $S_2$, $\{\pm 1\}$ |
| 3 | $\mathbb{Z}/3$ | $1{:}1 \ 3{:}2$ | 3 | 2 | the rotations of a triangle |
| 4 | $\mathbb{Z}/4$ | $1{:}1 \ 2{:}1 \ 4{:}2$ | 4 | 3 | the rotations of a square, $U(5)$ |
| 4 | $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3$ | 4 | 5 | the symmetries of a rectangle, $U(8)$ |
| 5 | $\mathbb{Z}/5$ | $1{:}1 \ 5{:}4$ | 5 | 2 | the rotations of a pentagon |
| 6 | $\mathbb{Z}/6$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$ | 6 | 4 | $U(7)$, $U(9)$ |
| 6 | $D_3$ | $1{:}1 \ 2{:}3 \ 3{:}2$ | 1 | 6 | $S_3$, the symmetries of a triangle |
| 7 | $\mathbb{Z}/7$ | $1{:}1 \ 7{:}6$ | 7 | 2 | the rotations of a heptagon |
| 8 | $\mathbb{Z}/8$ | $1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4$ | 8 | 4 | the rotations of an octagon |
| 8 | $\mathbb{Z}/4 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3 \ 4{:}4$ | 8 | 8 | $U(20)$ |
| 8 | $(\mathbb{Z}/2)^3$ | $1{:}1 \ 2{:}7$ | 8 | 16 | $U(24)$, the vector space $\mathbb{F}_2^3$ |
| 8 | $D_4$ | $1{:}1 \ 2{:}5 \ 4{:}2$ | 2 | 10 | the symmetries of a square |
| 8 | $Q_8$ | $1{:}1 \ 2{:}1 \ 4{:}6$ | 2 | 6 | the quaternion units |
| 9 | $\mathbb{Z}/9$ | $1{:}1 \ 3{:}2 \ 9{:}6$ | 9 | 3 | the rotations of a 9-gon |
| 9 | $\mathbb{Z}/3 \times \mathbb{Z}/3$ | $1{:}1 \ 3{:}8$ | 9 | 6 | the vector space $\mathbb{F}_3^2$ |
| 10 | $\mathbb{Z}/10$ | $1{:}1 \ 2{:}1 \ 5{:}4 \ 10{:}4$ | 10 | 4 | $U(11)$ |
| 10 | $D_5$ | $1{:}1 \ 2{:}5 \ 5{:}4$ | 1 | 8 | the symmetries of a pentagon |
| 11 | $\mathbb{Z}/11$ | $1{:}1 \ 11{:}10$ | 11 | 2 | the rotations of an 11-gon |
| 12 | $\mathbb{Z}/12$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 4{:}2 \ 6{:}2 \ 12{:}4$ | 12 | 6 | $U(13)$ |
| 12 | $\mathbb{Z}/2 \times \mathbb{Z}/6$ | $1{:}1 \ 2{:}3 \ 3{:}2 \ 6{:}6$ | 12 | 10 | $U(21)$ |
| 12 | $A_4$ | $1{:}1 \ 2{:}3 \ 3{:}8$ | 1 | 10 | the rotations of a tetrahedron |
| 12 | $D_6$ | $1{:}1 \ 2{:}7 \ 3{:}2 \ 6{:}2$ | 2 | 16 | the symmetries of a hexagon, $S_3 \times \mathbb{Z}/2$ |
| 12 | $\mathrm{Dic}_3$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 4{:}6 \ 6{:}2$ | 2 | 8 | $\mathbb{Z}/3 \rtimes \mathbb{Z}/4$ |
| 13 | $\mathbb{Z}/13$ | $1{:}1 \ 13{:}12$ | 13 | 2 | the rotations of a 13-gon |
| 14 | $\mathbb{Z}/14$ | $1{:}1 \ 2{:}1 \ 7{:}6 \ 14{:}6$ | 14 | 4 | the rotations of a 14-gon |
| 14 | $D_7$ | $1{:}1 \ 2{:}7 \ 7{:}6$ | 1 | 10 | the symmetries of a heptagon |
| 15 | $\mathbb{Z}/15$ | $1{:}1 \ 3{:}2 \ 5{:}4 \ 15{:}8$ | 15 | 4 | the rotations of a 15-gon |

The columns give the order profile, the number of elements of the center, and the number of subgroups. The program of @exr:cls-compute builds all 28 groups and checks every entry. Each column is an invariant of isomorphism, and the profile column separates the groups of each order without help from the others.

::: proposition prop:cls-profiles-differ (The profile decides)
Two groups of the same order $n \leq 15$ are isomorphic exactly when they have the same order profile.
:::

::: proof
Isomorphic groups have the same profile (@prop:grp-isomorphism-invariants). Conversely, let $G$ and $H$ have order $n \leq 15$ and the same profile. By @thm:cls-table, $G$ is isomorphic to a group $G'$ of order $n$ in the table, and $H$ to a group $H'$. Then $G'$ and $H'$ have the same profile. In the table the groups of the same order have different profiles, so $G' = H'$, and $G \cong H$.
:::

## Naming a group

The proposition turns the table into a method. For the orders with one group there is nothing to do. For the orders 4 and 9, look for an element of order $n$. For the orders 6, 10 and 14, count the elements of order 2: there is 1 in $\mathbb{Z}/2p$ and there are $p$ in $D_p$. For the orders 8 and 12, @fig:cls-decision asks at most two questions.

::: figure fig:cls-decision {fig=a3-cls-decision width=0.95}
Naming a group of order 8 or 12 from its profile. Start with the number $n_2$ of elements of order 2. (a) For order 8, $n_2 = 3, 5, 7$ name the group at once, and $n_2 = 1$ needs one more question. (b) For order 12, $n_2 = 7$ names $D_6$; $n_2 = 1$ and $n_2 = 3$ need one more question, about an element of order 12 or about the number $n_3$ of elements of order 3.
:::

For example, the rotations of a regular hexagonal prism form a group of order 12: six turns about the axis, and six half turns about axes in the middle plane. The half turns and the turn by $180^\circ$ about the axis have order 2, so $n_2 = 7$, and the group is $D_6$.

## Testing isomorphism by program

The profile settles every question up to order 15, but a program that tests isomorphism directly works for any two small groups. An isomorphism $f$ from $S$ to $T$ is fixed by the images of generators $g_1, \dots, g_k$ of $S$, and each $f(g_i)$ must have the same order as $g_i$. So a program can try all choices of images with the right orders. For each choice it builds the only possible map, and checks it.

::: algorithm alg:cls-isomorphic (Isomorphism of small groups)
Input: the tables of two finite groups $S$ and $T$. Output: an isomorphism $S \to T$, or the answer that there is none.

1. If $|S| \neq |T|$, there is none. Otherwise choose generators $g_1, \dots, g_k$ of $S$.
2. For each list $h_1, \dots, h_k$ of elements of $T$ such that $h_i$ has the order of $g_i$, do step 3. If no list succeeds, there is no isomorphism.
3. Set $f(e) = e$. Walk through $S$ from $e$: when $f(x)$ is known, set $f(x g_i) = f(x) h_i$ for each $i$. If an element gets two different images, or two elements get the same image, the list fails. Otherwise $f$ is an isomorphism.
:::

The walk of step 3 is the heart of the program. It visits each element once and checks each arrow of the Cayley graph once.

```go file=examples/A3/smallgroups/smallgroups.go region=extend
for len(queue) > 0 {
    x := queue[0]
    queue = queue[1:]
    for i, g := range gens {
        y, fy := s[x][g], t[f[x]][img[i]]
        switch {
        case f[y] == fy:
        case f[y] >= 0 || used[fy]:
            return nil
        default:
            f[y], used[fy] = fy, true
            queue = append(queue, y)
        }
    }
}
```

If the walk ends without a failure, then $f(x g_i) = f(x) f(g_i)$ for every $x$ and every $i$. Writing $y$ as a product of generators gives $f(x y) = f(x) f(y)$, so $f$ is a homomorphism, and it is one-to-one between sets of the same size. The search over the lists is a backtracking loop.

```go file=examples/A3/smallgroups/smallgroups.go region=search
var try func(i int) []int
try = func(i int) []int {
    if i == len(gens) {
        return extend(s, t, gens, img)
    }
    for b := range t {
        if ElementOrder(t, b) == ElementOrder(s, gens[i]) {
            img[i] = b
            if f := try(i + 1); f != nil {
                return f
            }
        }
    }
    return nil
}
```

Every group in the table has at most three generators in the list that the program chooses, so there are at most $15^3$ lists, and the test is fast. The tests of the package build the 28 groups, check the table, and check that no two of the groups are isomorphic.

::: check chk:cls-table
1. Name the group of order 10 with five elements of order 2.
2. A group of order 12 has exactly one element of order 2 and no element of order 12. Name it.
3. Which groups in the table of @sec:cls-table of order more than 1 have a center with one element?
:::
