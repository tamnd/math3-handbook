---
title: Exercises
---

::: exercise exr:prim-cyclic-twelve {level=1}
The cyclic group $\mathbb{Z}/12$ acts on itself by addition. Find all its block systems. How many of them are nontrivial? What is the smallest block that contains $0$, $3$ and $9$, and what is the smallest one with $0$, $4$ and $6$?
:::

::: exercise exr:prim-abelian-regular {level=1}
Let $G \le \operatorname{Sym}(X)$ be transitive and abelian. Show that $G$ is regular. Find an abelian subgroup of $S_4$ of order 4 that is not regular, and say which condition fails.
:::

::: exercise exr:prim-rank-pairs {level=1}
Let $S_n$ with $n \ge 4$ act on the $\binom n2$ sets of two points. Find the suborbits, their sizes and the rank. For which $n$ is the action primitive?
:::

::: exercise exr:prim-pairings {level=1}
There are three ways to divide $\{1, 2, 3, 4\}$ into two pairs. Describe the action of $S_4$ on these three pairings: its kernel, its image and the stabilizer of a point. Is the action primitive? Which maximal subgroup of $S_4$ do you get?
:::

::: exercise exr:prim-regular-centralizer {level=2}
Let $R$ be a regular subgroup of $\operatorname{Sym}(X)$, and let $C$ be its centralizer in $\operatorname{Sym}(X)$. Show that $C$ is regular, that $R$ is the centralizer of $C$, and that $C = R$ if and only if $R$ is abelian.
:::

::: exercise exr:prim-two-cosets {level=2}
Let $G$ act transitively on $X$ with $|X| \ge 2$, let $x \in X$, and let $g \in G$ be any element that does not fix $x$. Show that the action is 2-transitive if and only if $G = G_x \cup G_x g G_x$.
:::

::: exercise exr:prim-derived {level=2}
Let $G$ be a primitive permutation group that is not abelian. Show that its commutator subgroup $G'$ is transitive. Show that the condition "not abelian" is necessary. Conclude that a solvable primitive group that is not abelian has a normal subgroup $N \ne 1$ with $N \le G'$ whose order is the degree.
:::

::: exercise exr:prim-wreath-maximal {level=2}
Let $m, k \ge 2$, and divide a set $X$ of $mk$ points into $k$ parts with $m$ points each. Let $W$ be the group of all permutations of $X$ that permute the parts. Up to the names of the points it is $S_m \wr S_k$. Show that the parts are the only nontrivial blocks of $W$, and that $W$ is a maximal subgroup of $S_{mk}$.
:::

::: exercise exr:prim-agl-two {level=2}
Let $V = \mathbb{F}_2^n$ with $n \ge 2$. Show that $\mathrm{AGL}(V)$ is 3-transitive on the $2^n$ vectors. For which $n$ is it 4-transitive?
:::

::: exercise exr:prim-s5-in-s6 {level=2}
The group $S_5$ acts by conjugation on its Sylow 5-subgroups.

1. Show that there are six of them and that the action is faithful and transitive. So $S_6$ has a transitive subgroup that is isomorphic to $S_5$.
2. What is the cycle type of a transposition of $S_5$ on the six subgroups?
3. Let $M$ be any subgroup of $S_6$ of order 120, for example $\mathrm{PGL}_2(5)$. Let $S_6$ act on the six cosets of $M$ and conclude that $M \cong S_5$.
:::

::: exercise exr:prim-suborbit-two {level=2}
Let $G$ be a primitive permutation group of degree $n$ with a suborbit of size 2. Show that $n$ is an odd prime and that $G$ is dihedral of order $2n$. Choose $y$ in the suborbit of $G_x$, and show first that $G_x \cap G_y$ is normal in $G_x$ and in $G_y$.
:::

::: exercise exr:prim-rank-bound {level=2}
Let $G$ be a primitive permutation group of degree $n$ and rank $r$, with a suborbit of size $d > 1$. Show that
$$
n \le 1 + d + d^2 + \dots + d^{r - 1} .
$$
Compare the two sides for $S_5$ on ten pairs and for $D_7$ on seven points.
:::

::: exercise exr:prim-cycle-n-1 {level=2}
A primitive group of degree $n \ge 3$ contains a cycle of length $n - 1$. Show that it is 2-transitive. Show that a 7-cycle in a primitive group of degree 8 does not force the group to contain $A_8$, and say why this does not contradict @thm:prim-jordan-prime.
:::

::: exercise exr:prim-bochert {level=3}
Let $G \le \operatorname{Sym}(X)$ be primitive of degree $n$, and suppose that $G$ does not contain $\operatorname{Alt}(X)$, the group of the even permutations. Let $Y$ be a set with as few points as possible such that $G_{(Y)} = 1$.

1. Let $s$ and $t$ be permutations such that exactly one point is moved by both. Show that $sts^{-1}t^{-1}$ is a 3-cycle.
2. Show that $|Y| \le n/2$. If this is false, find an element $s \ne 1$ of $G$ that moves only points of $Y$, and an element $t$ that moves only one of them.
3. Conclude that $|\operatorname{Sym}(X) : G| \ge \lfloor (n + 1)/2 \rfloor!$.
:::

::: exercise exr:prim-sharply-four {level=3}
Let $G$ be a sharply 4-transitive permutation group of degree $n$. Show that $G = S_5$ for $n = 5$ and $G = A_6$ for $n = 6$. Show that there is no such group for $n = 7$. What does the same argument say about a 4-transitive group of degree 7 in general?
:::

::: exercise exr:prim-two-transitive-normal {level=3}
Let $G$ be a 2-transitive permutation group of degree $n \ge 2$. Show that $G$ has only one minimal normal subgroup $N$. Show that either $N$ is elementary abelian and regular, or $C_G(N) = 1$. Conclude: if $n$ is not a power of a prime, then $G$ is isomorphic to a subgroup of $\operatorname{Aut}(N)$ that contains all inner automorphisms of $N$. Find $N$ for the two groups $S_6$ and $\mathrm{PGL}_2(5)$ of degree 6.
:::

::: exercise exr:prim-random-pairs {level=4 source=dixon1969 compute=true}
Choose two permutations of 12 points at random, uniformly and independently. Write a program that decides if they generate $S_{12}$, $A_{12}$, an intransitive group, an imprimitive group or another primitive group. Run it for many pairs and estimate the five probabilities. Which orders do the transitive groups have that are not giants? Compute the probability of a transitive group exactly, by a recursion over the orbit of one point.
:::

::: exercise exr:prim-lean-two-transitive {level=2 lean=true}
Let $G$ act on a set $X$ with at least two points, such that some element of $G$ sends any given pair of different points to any other one. Prove in Lean that the action is primitive. Mathlib calls a primitive action `MulAction.IsPreprimitive`. Use the definition of a block, `MulAction.isBlock_iff_smul_eq_of_mem`.
:::

## Talk about it

- *Teach it.* Take twelve playing cards and do the shuffles $r$ and $s$. Let somebody name two cards and two places. Bring the cards there with the method of @sec:prim-opening, and explain why it always works.
- Color the corners, edges or faces of a cube in such a way that each rotation of the cube permutes the colors. Which of the three actions are primitive?
- The test of @sec:prim-computing gives a proof when it says "yes" and a probability when it says "no". Where else do you accept such an answer, and how small must the probability be?
- Project: Write a program that finds all block systems of a transitive group. Test it on the groups of the perfect shuffles for decks of $4, 6, 8, \dots, 24$ cards, and describe what you see.
