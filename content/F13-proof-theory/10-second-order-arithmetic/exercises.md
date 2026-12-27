---
title: Exercises
---

::: exercise exr:soar-five-sums {level=1}
On their own numbers, program 0 halts after 4 steps, program 1 after 1 step, program 2 never, and the programs 3 and 4 after 2 steps. Compute the sums $c_0, \dots, c_4$ of @eq:soar-specker. At which stage does program 3 enter the sum, and why not earlier?
:::

::: exercise exr:soar-primes {level=1}
Show that $\mathsf{RCA}_0$ proves that the set of the prime numbers exists. Then let a set $Y$ be given. Which of the sets "all primes in $Y$" and "all $n$ such that some prime in $Y$ is larger than $n$" do you get in the same way?
:::

::: exercise exr:soar-four-families {level=1}
Which of these families are Turing ideals?

1. The finite sets and the sets with a finite complement.
2. All $Y$ such that $Y$ or its complement is computably enumerable.
3. All $Y$ with $Y \le_T \emptyset'$.
4. All $Y$ with $Y \le_T A$ or $Y \le_T B$, for the sets $A$ and $B$ of @thm:tdeg-kleene-post.
:::

::: exercise exr:soar-total {level=1}
Show that each ω-model of $\mathsf{ACA}_0$ contains the set of all $e$ such that $P_e$ halts on *every* input. Then show that some ω-model of $\mathsf{WKL}_0$ does not contain it.
:::

::: exercise exr:soar-chain {level=2}
Let $\mathcal{S}_0 \subseteq \mathcal{S}_1 \subseteq \mathcal{S}_2 \subseteq \dots$ be Turing ideals. Show that their union is a Turing ideal. If each $\mathcal{S}_i$ is a model of $\mathsf{WKL}_0$, is the union one too?
:::

::: exercise exr:soar-composition {level=2}
Prove in $\mathsf{RCA}_0$: if $f$ and $g$ are functions, then there is a function $h$ with $h(n) = g(f(n))$ for all $n$. Write down the two formulas for the comprehension axiom.
:::

::: exercise exr:soar-intermediate-value {level=2}
In this exercise and in @exr:soar-maximum a *continuous function* $F$ on $[0, 1]$ is given by two things. The first is a real number $F(a)$ for each rational $a$ in $[0, 1]$, all together as one function of two arguments. The second is a function $\mu$ with

$$ |a - b| \le 2^{-\mu(k)} \; \rightarrow \; |F(a) - F(b)| \le 2^{-k} . $$ {#eq:soar-modulus}

(Simpson's codes of continuous functions are more general.) For a real number $x$ in $[0, 1]$, $F(x)$ is the real number $y$ with $|y - F(a)| \le 2^{-k}$ for all $k$ and all rational $a$ with $|x - a| \le 2^{-\mu(k)}$. $\mathsf{RCA}_0$ proves that it exists.

Let $F(0) < 0 < F(1)$. Prove in $\mathsf{RCA}_0$ that $F(x) = 0$ for some $x$. *Hint.* First suppose that $F(a) = 0$ for some rational $a$. If not, a program can find the sign of each $F(a)$. No program tells you which case you are in, and the proof does not need one.
:::

::: exercise exr:soar-pigeonhole {level=2}
Prove in $\mathsf{RCA}_0$: if $f$ is a function with values 0 and 1, then there is a set $H$ without a largest member on which $f$ is constant. Your proof should work for 3 colours too. What goes wrong if the number $k$ of colours is a variable (see @ex:frag-pigeonhole)?
:::

::: exercise exr:soar-arithmetical-sets {level=2}
Show that the arithmetical sets, that is, the sets that a formula of $\mathcal{L}_A$ defines in $\mathbb{N}$, are an ω-model of $\mathsf{ACA}_0$, and that each ω-model of $\mathsf{ACA}_0$ contains them all.
:::

::: exercise exr:soar-separation {level=2}
Let $f$ and $g$ be functions with $f(i) \ne g(j)$ for all $i$ and $j$. Prove in $\mathsf{WKL}_0$ that there is a set $X$ that contains all values of $f$ and no value of $g$. Does $\mathsf{RCA}_0$ prove it?
:::

::: exercise exr:soar-one-path {level=2}
Let $T$ be a computable infinite 0-1 tree with exactly one path. Show that this path is computable. Where does your program fail for the tree of @thm:soar-kleene-tree?
:::

::: exercise exr:soar-least-upper-bound {level=2}
Show that over $\mathsf{RCA}_0$ the theory $\mathsf{ACA}_0$ is equivalent to: each sequence of real numbers with an upper bound has a least upper bound.
:::

::: exercise exr:soar-low-sets {level=3}
Let $X$ be low.

1. Show that each set that is computably enumerable in $X$ is computable from $\emptyset'$.
2. Find a set that is computably enumerable in $\emptyset'$ and not computable from $\emptyset'$. Conclude again that $X$ is not above the halting problem.
3. Suppose that $\emptyset' \le_T X \oplus Y$. Show that $Y$ is not computable from $X$.
:::

::: exercise exr:soar-avoid {level=3}
Let $C$ be a set that is not computable, and let $T$ be a computable infinite 0-1 tree. Show that $T$ has a path $P$ with $C \not\le_T P$. *Hint.* Make the tree thinner as in @thm:soar-low-basis. For program $e$ ask if for some $n$ infinitely many nodes $\sigma$ are left on which $e$ does not give the right answer $C(n)$ within $|\sigma|$ steps. If there is no such $n$, compute $C$.
:::

::: exercise exr:soar-quarters {level=3}
Prove weak König's lemma from the theorem of Heine and Borel by another cover. Cut each interval into four quarters. The digit 0 takes the second quarter, and 1 takes the third. The cover has the first and the last quarter of each node's interval, and the intervals of the sequences just outside the tree. Each of them gets a quarter of its length more on both sides. Which point stays uncovered if $T$ has a node on level $m$? The second and the third quarter have a common point. So how do you follow a real number $x$ in $\mathsf{RCA}_0$?
:::

::: exercise exr:soar-maximum {level=4 source=simpson2009}
Let $F$ be a continuous function on $[0, 1]$, given as in @exr:soar-intermediate-value. We show in $\mathsf{WKL}_0$ that there is an $x$ with $F(y) \le F(x)$ for all $y$.

1. In $\mathsf{RCA}_0$, let $m_k$ be the largest $F(a)$ with $a = i \cdot 2^{-\mu(k)}$. Show that the $m_k$ have a limit $M$ with $|M - m_k| \le 2^{-k}$, and that $F(y) \le M$ for all $y$.
2. For a real number $z$ let $z_j$ be its fraction number $j$. Let $a_j$ be the left end of $I_\rho$, where $\rho$ consists of the first $\mu(j)$ digits of $\sigma$. Let $T$ be the set of all $\sigma$ with $F(a_j)_j \ge M_j - 4 \cdot 2^{-j}$ for all $j \le |\sigma|$ with $\mu(j) \le |\sigma|$. Show that $T$ is an infinite tree.
3. Take a path, and show that its real number $x$ has $F(x) = M$.
4. Now show, over $\mathsf{RCA}_0$, that the theorem on the maximum implies weak König's lemma. *Hint.* Let $T$ have no path, and let $(a_i, b_i)$ be the cover from the proof of @thm:soar-heine-borel. The function $\sum_i 2^{-i} \max(0, \min(x - a_i, b_i - x))$ is positive everywhere. If $T$ is infinite, it has no smallest value.
:::

::: exercise exr:soar-register-tree {level=2 compute=true}
With the package of @sec:soar-computing, list the levels 0 to 12 of Kleene's tree for the register programs. Which digit is free on level 12, and why? How many nodes does level 23 have? (`Level` stops at level 16, so you have to think.)
:::

::: exercise exr:soar-lean-konig {level=3 lean=true}
Let `T : Set (List Bool)`. Suppose that `l.take n ∈ T` for all `l ∈ T` and all `n`, and that `T` has a list of each length. Prove in Lean that there is a function `P : ℕ → Bool` such that `List.ofFn (fun i : Fin n => P i) ∈ T` for all `n`. *Hint.* The lemma of König is in Mathlib as `exists_seq_covby_of_forall_covby_finite`, for orders. The version `exists_seq_forall_proj_of_forall_finite` for a sequence of finite types is easier to use here.
:::
