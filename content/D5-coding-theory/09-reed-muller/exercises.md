---
title: Exercises
---

::: exercise exr:rmc-dim-24 {level=1}
Find the parameters of $\operatorname{RM}(2, 4)$ and of its dual code. How many errors does each of them correct?
:::

::: exercise exr:rmc-extended-743 {level=1}
Write a generator matrix of $\operatorname{RM}(1, 3)$. Show that this $[8, 4, 4]$ code is equivalent to the extended code of @ex:lcod-extended.
:::

::: exercise exr:rmc-transform-and {level=1}
Compute the transform of $F(x) = (-1)^{x_1 x_2}$ on $\mathbb{F}_2^2$ with @alg:rmc-fht. Find all nearest words of $\operatorname{RM}(1, 2)$ to the word of $x_1 x_2$.
:::

::: exercise exr:rmc-hadamard-12 {level=1}
Take a Hadamard matrix of order 12 whose first column is all 1. Its rows and their negatives give 24 binary words of length 12. Which distances occur? Use the 12 rows of the matrix and delete the first letter. Show that both codes have the largest possible number of words for their length and distance.
:::

::: exercise exr:rmc-dim-q {level=2}
Prove that two different polynomials over $\mathbb{F}_q$ in $m$ variables, with degree at most $q - 1$ in each variable, are different functions on $\mathbb{F}_q^m$. Deduce the dimension of the generalized Reed-Muller code of order $r$, and compute it for $q = 3$, $m = 2$ and $r = 2, 3$.
:::

::: exercise exr:rmc-uuv-dual {level=2}
Let $C_1$ and $C_2$ be linear codes of length $n$ over $\mathbb{F}_q$. Prove that the dual of the code @eq:rmc-uuv is $\{(a - b, b) : a \in C_1^{\perp}, \ b \in C_2^{\perp}\}$. Use this and @prop:rmc-recursion for a second proof of @thm:rmc-dual by induction on $m$.
:::

::: exercise exr:rmc-flats {level=2}
Let $V$ be a subspace of $\mathbb{F}_2^m$ of dimension $m - r$, and let $b \in \mathbb{F}_2^m$. Prove that the word with letter 1 exactly on $b + V$ is a word of least weight in $\operatorname{RM}(r, m)$. Count these words for $\operatorname{RM}(2, 4)$ and $\operatorname{RM}(2, 5)$. Show that there are no other words of least weight for $r = 1$ and for $r = m - 1$, with $m \ge 2$.
:::

::: exercise exr:rmc-grid {level=2}
Let $A_1, \dots, A_m$ be finite nonempty subsets of a field, and let $f \ne 0$ be a polynomial of degree at most $d_i < |A_i|$ in $x_i$ for each $i$. Prove that $f$ is nonzero at $\prod_i (|A_i| - d_i)$ or more points of $A_1 \times \dots \times A_m$. Compare it with @prop:rmc-zeros-q for $x_1^2 x_2^2$ over $\mathbb{F}_5$.
:::

::: exercise exr:rmc-bent {level=2}
Prove that every binary word of length $2^m$ has distance at most $2^{m-1} - 2^{m/2 - 1}$ from $\operatorname{RM}(1, m)$. Show that $x_1 x_2 + x_3 x_4$ has equality for $m = 4$.
:::

::: exercise exr:rmc-lean {level=2 lean=true}
In Lean 4 with Mathlib, let $F$ be a finite field, and let $f \ne 0$ be a polynomial in the variables `Fin m`. Prove that the number of zeros of $f$ times $|F|$ is at most `f.totalDegree` times $|F|^m$. Use `MvPolynomial.schwartz_zippel_totalDegree`. Why is this form good for $m = 0$ too?
:::

::: exercise exr:rmc-cyclic {level=3}
1. Let $M$ be an invertible $m \times m$ matrix over $\mathbb{F}_2$, and let $b \in \mathbb{F}_2^m$. Prove that $c \in \operatorname{RM}(r, m)$ implies that the word $x \mapsto c(Mx + b)$ lies in $\operatorname{RM}(r, m)$.
2. Let $m \ge 2$, and let $\alpha$ generate $\mathbb{F}_{2^m}^\times$. Identify $\mathbb{F}_{2^m}$ with $\mathbb{F}_2^m$ by a basis. Prove that the words $(c(1), c(\alpha), \dots, c(\alpha^{2^m - 2}))$ with $c \in \operatorname{RM}(r, m)$ form a cyclic code.
3. Find the zeros of this code for $r = m - 2$.
:::

::: exercise exr:rmc-vote-erasures {level=3}
Let $0 \le r < m$. A word of $\operatorname{RM}(r, m)$ arrives with $e$ wrong letters and $s$ erased letters, where $2e + s < 2^{m-r}$. A vote that needs an erased letter is not cast. Prove that the majority of the votes that are cast gives all coefficients.
:::

::: exercise exr:rmc-beyond {level=3}
Let $0 \le r < m$. Prove that no decoder corrects all patterns of $2^{m-r-1}$ errors in $\operatorname{RM}(r, m)$. Then find a word $y$ and two codewords at distance $2^{m-r-1}$ from it, and say what @alg:rmc-majority returns for it when $r = 0$.
:::

::: exercise exr:rmc-local-r {level=3}
Let $c \in \operatorname{RM}(r, m)$ with $r \ge 1$, and let $y$ differ from $c$ in at most $\delta 2^m$ positions. Give a random procedure that reads $2^r$ letters of $y$ and returns the coefficient $a_S$ for a given $S$ with $|S| = r$, with probability at least $1 - 2^r \delta$. For which $\delta$ is this better than a coin toss? Compare with the number of errors in @thm:rmc-majority.
:::

::: exercise exr:rmc-compute {level=2 compute=true}
Write a decoder for $\operatorname{RM}(1, 5)$ with @alg:rmc-fht. Take 10,000 random codewords with seed 1, and change 7 random positions in each. Check that the decoder returns every codeword. Why is this a test of the program and not of the theorem? Then change 8, 9 and 10 positions, and count the wrong results and the ties.
:::

::: exercise exr:rmc-paper {level=4 source=reed1954}
Reed gave his decoder in 1954 for the class of codes that Muller had found.

1. Let $r < m$, let $y$ be any word, and let $g$ be the word that @alg:rmc-majority returns. Prove: if $d(y, g) \le 2^{m-r-1} - 1$, then $g$ is the only nearest codeword. If not, then more than $2^{m-r-1} - 1$ errors happened.
2. Count the additions for all votes on the coefficients of degree 2 and 1 in $\operatorname{RM}(2, 5)$.
3. In the paper, find how the positions are described, which sums are used for a coefficient, and what the decoder does with a tie.
:::
