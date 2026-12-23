---
title: Exercises
---

::: exercise exr:wmx-doubling {level=1}
Compute $m(A \cap T^{-n}A)$ for the doubling map $T$, $A = [0, \frac12)$ and each $n \ge 0$.
:::

::: exercise exr:wmx-rotation-sets {level=1}
Let $\alpha$ be irrational. Name two sets $A, B$ that show directly that $R_\alpha$ is not mixing.
:::

::: exercise exr:wmx-order-four {level=1}
Is the toral map of the matrix with the rows $(0, -1)$ and $(1, 0)$ ergodic? If not, find an invariant function.
:::

::: exercise exr:wmx-three-states {level=1}
Find a Markov shift with three states that is ergodic and not mixing.
:::

::: exercise exr:wmx-factor {level=2}
Prove that a factor of a mixing system is mixing.
:::

::: exercise exr:wmx-power-mixing {level=2}
Let $T$ be mixing. Prove that $T^k$ is mixing for each $k \ge 1$.
:::

::: exercise exr:wmx-power-weak {level=2}
Let $k \ge 1$. Prove that $T$ is weakly mixing exactly if $T^k$ is weakly mixing. Is the same true for "ergodic"?
:::

::: exercise exr:wmx-dense-family {level=2}
Prove @prop:wmx-dense-family.
:::

::: exercise exr:wmx-simple {level=2}
Let $T$ be ergodic. Prove parts 1 and 2 of @prop:wmx-eigenvalue-group.
:::

::: exercise exr:wmx-rotation-test {level=3}
Let $T$ be ergodic. Prove that $T$ is weakly mixing exactly if $T \times S$ is ergodic for each ergodic rotation $S$ of the circle and for each cyclic system $S : y \mapsto y + 1$ on $\{0, \dots, q - 1\}$, with $q \ge 1$.
:::

::: exercise exr:wmx-doubling-orders {level=3}
Prove that the doubling map and each Bernoulli shift are mixing of order $k$ for each $k \ge 2$.
:::

::: exercise exr:wmx-blum-hanson {level=3 source=blumhanson1960}
Let $T$ be mixing, let $n_1 < n_2 < \cdots$ be nonnegative integers and $f \in L^2$. Prove that $\frac1N \sum_{i=1}^{N} f \circ T^{n_i} \to \int f \, d\mu$ in $L^2$.
:::

::: exercise exr:wmx-isometry {level=3}
Let $T$ be an isometry of a compact metric space $X$. Let the Borel probability $\mu$ be ergodic for $T$ and positive on each nonempty open set. Prove that $T$ is not weakly mixing, unless $X$ is one point.
:::

::: exercise exr:wmx-chacon-measure {level=3}
1. Prove the formula for $h_n$ in @eq:wmx-heights, and prove that all spacers of Chacon's map together have half the measure of the first tower.
2. Start with an interval of length $1$, cut into three columns in each step, and put $s_n \ge 0$ spacers on the middle column in step $n = 0, 1, 2, \dots$. For which sequences does the whole space have finite measure? What happens if the number of the spacers is the height of the tower?
:::

::: exercise exr:wmx-halmos {level=4 source=halmos1944}
Let $G$ be the space of the invertible maps of $[0, 1)$ that keep $m$, with the weak topology of @sec:wmx-generic.

1. Prove that the weakly mixing maps are a countable intersection of open sets.
2. Prove that they are dense. Hint: approximate a map by a permutation of dyadic intervals, make the permutation one cycle, and then use a Rokhlin tower of Chacon's map.
:::

::: exercise exr:wmx-chacon-centralizer {level=4 source=deljunco1978}
Let $T$ be Chacon's map, and let $S$ be a map of $[0, 1)$ that keeps $m$, with $ST = TS$ almost everywhere. Prove that $S = T^k$ almost everywhere for some $k \in \mathbb{Z}$. Hint: let $x$ go through tower $n$ three times, and compare the three words of $0$ and $1$ that $Sx$ reads at these times.
:::

::: exercise exr:wmx-chacon-compute {level=2 compute=true}
Compute $m(B \cap T^{-n}B)$ for Chacon's map and $B = [0, \frac23)$ with exact integers for all $n \le 2000$. Compare the values at the heights with @eq:wmx-peaks. For how many $n$ is the distance to $\frac49$ larger than $\frac{1}{20}$, and where are these $n$?
:::

::: exercise exr:wmx-lean {level=2 lean=true}
Prove in Lean with Mathlib: if $T$ keeps the probability $\mu$ and $T \times T$ is ergodic for $\mu \times \mu$, then $T$ is ergodic.
:::

## Talk about it

A film shows milk in a cup that is stirred by a machine. After an hour there are thin white threads everywhere, and under a microscope the milk is still separate from the coffee. Is this mixing in the sense of this chapter? What does the size of the spoon have to do with it?
