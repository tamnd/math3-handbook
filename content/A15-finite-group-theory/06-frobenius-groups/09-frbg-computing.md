---
title: Computing kernels and complements
---

A permutation group is given by a few generators. Is it a Frobenius group, and what is its kernel? The definition asks for all elements without a fixed point. For a group of order $n(n - 1)$ these are few among many. We can find them much faster.

## The algorithm

The complement is the stabilizer of a point. By @prop:frbg-descriptions we must verify that only the identity fixes two points. This can be read off from the orbits of the stabilizer. For the kernel we use its size: each coset $uH$ contains exactly one element of $N$, because $G = NH$ and $N \cap H = 1$.

::: algorithm alg:frbg-kernel (Kernel and complement)
**Input.** Permutations of a set $X$ with $n \ge 2$ points that generate a transitive group $G$.

**Output.** The kernel $N$ and the complement $H$, or the answer that only one element fixes a point, or that some element other than 1 fixes two points.

1. Choose a point $x_0$. Compute its stabilizer $H$ with the algorithm of Schreier and Sims (@alg:alt-schreier-sims).
2. If $H = 1$, stop. If some orbit of $H$ on $X \setminus \{x_0\}$ does not have $|H|$ points, then an element other than 1 fixes two points. Stop.
3. For each $y \in X$ find a product $u_y$ of generators with $u_yx_0 = y$.
4. Start with $K = 1$. While the orbit $Kx_0$ is not $X$, choose a point $y$ outside this orbit. Find the element $m$ without a fixed point in the coset $u_yH$, and add it to the generators of $K$.
5. Return $N = K$ and $H$.
:::

::: proposition prop:frbg-kernel-correct (The algorithm is correct) {lean="none: a statement about an algorithm"}
@alg:frbg-kernel returns the right answer. Step 4 adds at most $\log_2 n$ generators.
:::

::: proof
An orbit of $H$ on $X \setminus \{x_0\}$ has $|H|$ points if and only if the elements of $H$ other than 1 fix none of its points. The group is transitive, so an element that fixes two points is conjugate to one that fixes $x_0$ and another point. Hence after Step 2 the second description in @prop:frbg-descriptions holds, and $G$ is a Frobenius group.

Let $N$ be its kernel. The coset $u_yH$ has exactly one element in $N$, and this element is not 1 because $y \ne x_0$. All other elements of $u_yH$ lie outside $N$, so they have a fixed point. So Step 4 finds the element of $N$, and $K \le N$ at each time. The new element sends $x_0$ to $y$. So it is not in the old group $K$, and the order of $K$ at least doubles. At the end $K$ is transitive, and $|K| \ge n = |N|$. Hence $K = N$.
:::

The two loops of Step 4 are short in Go. Here `h` is the list of all elements of $H$, and `u[y]` is $u_y$.

```go file=examples/A15/frobenius/frobenius.go region=kernel
var kernel []perm.Perm
for y := 1; y < n; y++ {
    if in(permgroup.Orbit(kernel, 0), y) {
        continue // the subgroup found so far moves 0 to y
    }
    for _, x := range h {
        if m := perm.Mul(u[y], x); FixedPoints(m) == 0 { // u[y] moves 0 to y
            kernel = append(kernel, m)
            break
        }
    }
}
```

After Step 2 we have $|H| \le n - 1$. So the search in one coset multiplies at most $n - 1$ permutations.

::: example ex:frbg-computing-121 (The group on 121 points)
Let $G = \mathbb{F}_{11}^2 \rtimes K$ with $K \cong \mathrm{SL}_2(5)$, as in @ex:frbg-sl25. The generators are the two unit translations and the matrices $S$ and $T$. The program finds a stabilizer with 120 elements and one orbit of 120 points. So $G$ is a Frobenius group, and it is sharply 2-transitive. The kernel needs only two generators. By comparison, the group has 14520 elements, and only 120 of them have no fixed point.
:::

The tests of the program build many more groups. For these the program also lists all elements. It verifies that the elements without a fixed point, together with 1, are the subgroup that the algorithm finds. The tests contain all Frobenius groups $\mathbb{Z}/m \rtimes \langle a \rangle$ of order at most 500, where $a$ is a unit modulo $m$. They also contain 89 groups whose kernel is a product of additive groups of fields.

## Frobenius groups of small order

How many Frobenius groups of order at most 60 are there, up to isomorphism? With the theorems of this chapter we can find them by hand.

Let $|N| = n$ and $|H| = d$. Then $d$ divides $n - 1$ and $nd \le 60$, so $d \le 7$. A complement has only cyclic subgroups of order $pq$. For $d \le 7$ this means that $H$ is cyclic: the other groups of these orders are $V_4$ and $S_3$. By @cor:frbg-kernel $N$ is nilpotent, and $d$ divides $|P| - 1$ for each Sylow subgroup $P \ne 1$ of $N$.

Is $N$ abelian? For even $d$ it is, by @prop:frbg-even. For odd $d \ge 3$ we have $n \le 20$, and a nonabelian Sylow subgroup $P$ has order 8 or 16.

1. If $|P| = 8$, then $d = 7$. So all seven elements of $P \setminus \{1\}$ are conjugate under $H$ and have the same order 2. Then $P$ is abelian.
2. If $|P| = 16$, then $d = 3$ or $d = 5$, and $nd \le 60$ leaves only $d = 3$. The group $H$ acts without fixed points on $Z(P)$ and on $P/Z(P)$ (@prop:frbg-automorphism). So their orders are 1 modulo 3, and both are 4 if $P$ is not abelian. Then $P$ is generated by $Z(P)$ and two elements $x, y$, and $P'$ is generated by $[x, y]$. We have $[x, y]^2 = [x^2, y] = 1$, because $x^2 \in Z(P)$. So $|P'| = 2$. But then $H$ fixes the element of $P'$ other than 1, a contradiction.

So $N$ is abelian. The group $H$ acts without fixed points on each characteristic subgroup of $N$. So the order of each characteristic subgroup is 1 modulo $d$. This excludes $\mathbb{Z}/4$ and $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$, for example, where the elements $2x$ form a group of order 2. The table contains all abelian groups that satisfy the condition.

| $d$ | bound for $n$ | kernels $N$ | number of groups |
| --- | --- | --- | --- |
| 2 | 30 | all abelian groups of odd order from 3 to 30 | 18 |
| 3 | 20 | $(\mathbb{Z}/2)^2$, $\mathbb{Z}/7$, $\mathbb{Z}/13$, $(\mathbb{Z}/2)^4$, $(\mathbb{Z}/4)^2$, $\mathbb{Z}/19$ | 6 |
| 4 | 15 | $\mathbb{Z}/5$, $(\mathbb{Z}/3)^2$, $\mathbb{Z}/13$ | 3 |
| 5 | 12 | $\mathbb{Z}/11$ | 1 |
| 6 | 10 | $\mathbb{Z}/7$ | 1 |
| 7 | 8 | $(\mathbb{Z}/2)^3$ | 1 |

In each row the action exists, and it is unique up to the choice of a generator $h$ of $H$ and of generators of $N$. We write $N$ additively.

1. If $|N|$ is a prime, $\operatorname{Aut}(N)$ is cyclic, so it has one subgroup of order $d$. For $d = 2$ we have $h(x) = -x$.
2. For $d = 3$ we have $x + hx + h^2x = 0$ by part 4 of @prop:frbg-automorphism. In $(\mathbb{Z}/2)^2$ and $(\mathbb{Z}/4)^2$ take an element $x$ that is not of the form $2z$. Then $x$ and $hx$ generate $N$, and $h(hx) = -x - hx$. In $(\mathbb{Z}/2)^4$ take two such pairs.
3. For $(\mathbb{Z}/3)^2$ and $d = 4$ the element $h^2$ is an automorphism of order 2, so $h(hx) = -x$.
4. For $(\mathbb{Z}/2)^3$ and $d = 7$ the minimal polynomial of $h$ is $x^3 + x + 1$ or $x^3 + x^2 + 1$. If $h$ has the second one, then $h^{-1}$ has the first one.

So there are 30 Frobenius groups of order at most 60. The tests of the program build one group for each entry of the table and confirm the orders.

All these groups have a cyclic complement and an abelian kernel. The smallest order with a complement that is not cyclic is 72, with $H = Q_8$. It is the second group of Section 6.1. The smallest order with a kernel that is not abelian is 192. Replace $\mathbb{F}_7$ in @ex:frbg-heisenberg by $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ and take $\alpha(a, b, c) = (\omega a, \omega b, \omega^2c)$. This gives a kernel of order 64 and a complement of order 3. No smaller order is possible. For a group of order below 192 with a kernel that is not abelian, $d \ge 3$ is odd and $n < 64$. A nonabelian Sylow subgroup $P$ of $N$ would have the order 8, 16, 27 or 32. Now $|Z(P)|$ and $|P/Z(P)|$ are both 1 modulo $d$, and this leaves only the case $|P| = 16$, $d = 3$ from above.

::: check chk:frbg-computing
1. Run @alg:frbg-kernel by hand for $D_5$ on the corners of a pentagon.
2. Why does each coset $u_yH$ with $y \ne x_0$ contain exactly one element without a fixed point?
3. Use the table to list the Frobenius groups of order 42 and of order 54.
:::
