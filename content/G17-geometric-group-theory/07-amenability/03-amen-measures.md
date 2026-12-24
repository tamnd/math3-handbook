---
title: Measures that the group keeps
---

Can we choose an element of $\mathbb{Z}$ at random, so that no element is preferred? A probability measure in the usual sense cannot do this, since each single number would have the same chance and the sum over all numbers is $1$. We give up countable sums and keep finite sums.

::: definition def:amen-measure (Invariant finitely additive measure)
A *finitely additive measure* on a set $X$ is here a function $\mu$ from the set of all subsets of $X$ to $[0, 1]$ with $\mu(X) = 1$ and $\mu(A \cup B) = \mu(A) + \mu(B)$ for disjoint $A$ and $B$. An **invariant finitely additive measure** on a group $G$ is one on the set $X = G$ with $\mu(gA) = \mu(A)$ for all $g \in G$ and $A \subseteq G$.
:::

The group acts from the left. If $\mu$ is invariant, then $A \mapsto \mu(A^{-1})$ is invariant under multiplication from the right, so the side is a convention.

::: example ex:amen-integers (The integers)
Let $\mu$ be an invariant measure on $\mathbb{Z}$. We show in @thm:amen-measure that there is one. The even and the odd numbers are translates of each other, so both have the measure $\frac12$. All sets with one element have the same measure $c$, and $nc \leq 1$ for each $n$, so $c = 0$. Hence each finite set has the measure $0$.

The measure is not unique. Let $A$ be the union of the intervals $I_k = [4^k, 2 \cdot 4^k)$, and let $J_k = [2 \cdot 4^k, 4^{k+1})$. The proof below finds an invariant measure in the intersection of closed sets $M_n$, which contain averages over long intervals. Add the condition $\mu(A) = 1$ to each $M_n$. The averages over the sets $I_k$ satisfy it, so the intersection is still not empty, and there is an invariant measure with $\mu(A) = 1$. With the sets $J_k$ we get one with $\mu(A) = 0$.
:::

## The integral

We can integrate each bounded function with a finitely additive measure. Let $\ell^\infty(X)$ be the space of the bounded functions $f \colon X \to \mathbb{R}$ with the norm $\|f\|_\infty = \sup |f|$.

::: lemma lem:amen-integral (Integral of bounded functions)
Let $\mu$ be a finitely additive measure on $X$. There is exactly one linear map $f \mapsto \int f \, d\mu$ from $\ell^\infty(X)$ to $\mathbb{R}$ with $\int 1_A \, d\mu = \mu(A)$ for all $A \subseteq X$ and $\int f \, d\mu \leq \sup f$ for all $f$. If $\mu$ is an invariant measure on a group, then $\int f(gx) \, d\mu(x) = \int f \, d\mu$ for all $g$.
:::

::: proof
A function with finitely many values is $f = \sum c_i 1_{A_i}$ for a partition of $X$ into sets $A_i$. Put $\int f \, d\mu = \sum c_i \mu(A_i)$. If we cut the $A_i$ into smaller parts, the sum does not change, since $\mu$ is additive. For two functions we use a common partition, so the integral is linear. It is at most $\sup f$, since $\sum \mu(A_i) = 1$. With $-f$ we get $|\int f \, d\mu| \leq \|f\|_\infty$.

Each bounded $f$ is a uniform limit of functions with finitely many values: round $f$ down to multiples of $\frac1n$. So the integral has exactly one continuous extension to $\ell^\infty(X)$, and the bound by $\sup f$ stays true. Each linear map with this bound is continuous, which gives the uniqueness.

For $f = 1_A$ the function $x \mapsto f(gx)$ is $1_{g^{-1}A}$, and it has the same integral as $f$ if $\mu$ is invariant. By linearity and limits this holds for all $f$.
:::

## The two notions agree

::: theorem thm:amen-measure (Amenable groups and invariant measures)
Let $G$ be a finitely generated group. Then $G$ is amenable exactly if there is an invariant finitely additive measure on $G$.
:::

The first half takes a limit of finite sets. For the second half we have to find finite sets from a measure that we cannot write down.

::: proof
*From sets to a measure.* Let $h(G, S) = 0$. For each $n \geq 1$ choose a finite nonempty $F$ with $|\partial F| \leq \frac1n |F|$ and put $\mu_n(A) = |A \cap F^{-1}| / |F|$. This is a finitely additive measure. For $s \in S$ the number of elements in $sA \cap F^{-1}$ is $|A \cap s^{-1}F^{-1}|$, and
$$ |A \cap s^{-1}F^{-1}| - |A \cap F^{-1}| \leq |s^{-1}F^{-1} \setminus F^{-1}| = |Fs \setminus F| \leq |\partial F| . $$
So $\mu_n(sA) - \mu_n(A) \leq \frac1n$ for all $s \in S$ and $A \subseteq G$. With $s^{-1}$ and $sA$ in place of $s$ and $A$ we get $|\mu_n(sA) - \mu_n(A)| \leq \frac1n$.

A function from the set of all subsets of $G$ to $[0, 1]$ is a point of a product of intervals. This product is compact by @thm:tych-tychonoff. Let $M_n$ be the set of the finitely additive measures $\mu$ with $|\mu(sA) - \mu(A)| \leq \frac1n$ for all $s$ and $A$. It is closed, since each of its conditions involves only finitely many coordinates. The sets $M_n$ decrease, and $\mu_n \in M_n$. So their intersection is not empty. Each $\mu$ in it satisfies $\mu(sA) = \mu(A)$ for $s \in S$, and then for all elements of $G$.

*From a measure to functions.* Let $\mu$ be an invariant measure. Let $P$ be the set of the functions $p \geq 0$ on $G$ with finite support and $\sum p(x) = 1$. For $p \in P$ and $s \in S$ let $(s \cdot p)(x) = p(s^{-1}x)$. We claim: for each $\epsilon > 0$ there is $p \in P$ with
$$ \sum_{s \in S} \| s \cdot p - p \|_1 < \epsilon . $$ {#eq:amen-reiter}
If $G$ is finite, take a constant function. Let $G$ be infinite, so $G$ is countable, and let $E$ be the space of the families $(u_s)_{s \in S}$ in $\ell^1(G)$ with the norm $\sum_s \|u_s\|_1$. The points $(s \cdot p - p)_{s \in S}$ with $p \in P$ form a convex set $D$ in $E$. Its closure is convex too. Suppose that $0$ is not in the closure of $D$. By @cor:hahn-closed-convex there are a continuous linear functional $\varphi$ on $E$ and $c > 0$ with $\varphi(d) \geq c$ for all $d \in D$. By @thm:bop-dual-ell1 it has the form $\varphi(u) = \sum_s \sum_x f_s(x) u_s(x)$ with bounded functions $f_s$. Now take for $p$ the function that is $1$ at $y$ and $0$ elsewhere. Then $s \cdot p$ is $1$ at $sy$, so
$$ \sum_{s \in S} \big( f_s(sy) - f_s(y) \big) \geq c \qquad \text{for all } y \in G . $$
Integrate over $y$ with $\mu$. By @lem:amen-integral the left side becomes $0$, and the right side stays $c$. This is a contradiction, so $0$ is in the closure of $D$, which is the claim.

*From functions to sets.* Let $p$ be as in @eq:amen-reiter. For $t > 0$ let $F_t = \{ x : p(x) > t \}$. For numbers $u, v \geq 0$ the length of the set of the $t > 0$ that lie below exactly one of them is $|u - v|$. Hence
$$ \sum_{x} p(x) = \int_0^\infty |F_t| \, dt = 1 , \qquad \| s \cdot p - p \|_1 = \int_0^\infty |sF_t \mathbin{\triangle} F_t| \, dt . $$
By @eq:amen-reiter the integral of $\epsilon |F_t| - \sum_s |sF_t \mathbin{\triangle} F_t|$ is positive. So there is $t$ with $\sum_s |sF_t \mathbin{\triangle} F_t| < \epsilon |F_t|$, and this $F_t$ is finite and nonempty. Put $F = F_t^{-1}$. Then $|Fs \setminus F| = |s^{-1}F_t \setminus F_t|$. The sum over $s \in S$ is $|\partial F|$ by @eq:amen-count, and $s^{-1}$ runs through $S$. So $|\partial F| < \epsilon |F|$, and $h(G, S) = 0$.
:::

We used invariance only for one integral, and the theorem of Hahn and Banach did the rest. Neither half is constructive: nobody can write down an invariant measure on $\mathbb{Z}$, but we can compute its value on each periodic set.

*All groups.* The definition with a measure needs no generators. From here on we call each group *amenable* if it has an invariant finitely additive measure, also if it is not finitely generated. For finitely generated groups this is the old meaning.

::: proposition prop:amen-local (Finitely generated subgroups suffice)
If each finitely generated subgroup of a group $G$ is amenable, then $G$ is amenable.
:::

::: proof
For a finite set $K \subseteq G$ let $M_K$ be the set of the finitely additive measures $\mu$ on $G$ with $\mu(gA) = \mu(A)$ for all $g \in K$ and $A \subseteq G$. It is closed in the compact product of the last proof. It is not empty: let $\nu$ be an invariant measure on the subgroup $H$ that $K$ generates, and put $\mu(A) = \nu(A \cap H)$. For $g \in H$ we have $gA \cap H = g(A \cap H)$, so $\mu \in M_K$. Finitely many sets $M_{K_1}, \dots, M_{K_r}$ have a common point, since $M_K$ for $K = K_1 \cup \dots \cup K_r$ lies in all of them. By compactness all $M_K$ have a common point, and this is an invariant measure on $G$.
:::

::: check chk:amen-measures
1. Which measure has the set of the multiples of $3$ in $\mathbb{Z}$? Which measure has the set of the positive numbers together with the set of the negative numbers?
2. How many invariant finitely additive measures has a finite group?
3. Where does the proof of @thm:amen-measure fail for $F_2$, if we start with the balls $B(n)$?
:::
