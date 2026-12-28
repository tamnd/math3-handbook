---
title: Exercises
---

::: exercise exr:wcub-or-two {level=1}
Find the expansion of $\mathrm{OR}_2$, which is $1$ only at $(1, 1)$. Then use $\mathrm{OR}_n(x) = -\mathrm{AND}_n(-x)$ and @eq:wcub-and to find all coefficients of $\mathrm{OR}_n$.
:::

::: exercise exr:wcub-all-equal {level=1}
Let $E(x) = 1$ when $x_1 = x_2 = x_3$, and $E(x) = 0$ otherwise. Find the expansion of $E$. Then find the expansion of the Boolean function that is $-1$ exactly when the three bits are equal.
:::

::: exercise exr:wcub-reflection {level=1}
Let $g(x) = f(-x)$. Express the coefficients of $g$ by those of $f$.
:::

::: exercise exr:wcub-four-means {level=1}
Use @prop:wcub-mean-variance to find the mean and the variance of each function from its expansion.

1. $3 + 2 x_1 - x_1 x_2$.
2. $\mathrm{AND}_2$.
3. $\mathrm{Maj}_3$.
4. The indicator of the point $(1, 1)$ in $\{-1, 1\}^2$.
:::

::: exercise exr:wcub-odd {level=1}
A function is *odd* if $f(-x) = -f(x)$ for all $x$, and *even* if $f(-x) = f(x)$ for all $x$. Which coefficients of an odd function are $0$? Which coefficients of an even function are $0$? Show that a function with $\hat{f}(S) = 0$ for all sets $S$ of even size is odd.
:::

::: exercise exr:wcub-point-indicator {level=2}
Let $a$ be a point of $\{-1, 1\}^n$. Show that $\widehat{1_{\{a\}}}(S) = 2^{-n} \chi_S(a)$. Deduce that $\sum_S \chi_S(a) \chi_S(x)$ is $2^n$ for $x = a$ and $0$ for $x \ne a$.
:::

::: exercise exr:wcub-address {level=2}
The address function on $2 + 4$ bits reads two address bits $x_1, x_2$ and returns one of four data bits $y_{(1,1)}, y_{(1,-1)}, y_{(-1,1)}, y_{(-1,-1)}$, namely the one with the index $(x_1, x_2)$. Show that it has exactly 16 nonzero coefficients, each equal to $\frac{1}{4}$ or $-\frac{1}{4}$. Find its weights $W^k$.
:::

::: exercise exr:wcub-majority-nine {level=2 compute=true}
Use `Values`, `Majority`, `Coefficients` and `Weights` of examples/D9/walsh to compute the weights $W^1, \dots, W^9$ of $\mathrm{Maj}_9$ from its 512 values. Compare them with the coefficients in the table of @sec:wcub-catalogue and with $2/\pi$.
:::

::: exercise exr:wcub-one-coefficient {level=2}
Let $f$ be a Boolean function with $|\hat{f}(S)| = 1$ for some $S$. Show that $f = \chi_S$ or $f = -\chi_S$. Give a function with values in $\mathbb{R}$, not Boolean, that has a coefficient $1$ and is not $\pm \chi_S$.
:::

::: exercise exr:wcub-change-coordinates {level=2}
Write the functions on the cube as functions on $\mathbb{F}_2^n$, as in @sec:wcub-group. Let $A$ be an invertible $n \times n$ matrix over $\mathbb{F}_2$, and let $g(a) = f(A a)$. Show that $\hat{g}(s) = \hat{f}\big( (A^{-1})^{\mathsf{T}} s \big)$ for each word $s$. Do $f$ and $g$ have the same weights $W^k$? Look at $n = 2$ and $f = \chi_{\{1\}}$.
:::

::: exercise exr:wcub-large-coefficient {level=2}
Show that every Boolean function on $n$ bits has a coefficient with $|\hat{f}(S)| \ge 2^{-n/2}$. Show that equality, $\max_S |\hat{f}(S)| = 2^{-n/2}$, holds exactly for the bent functions.
:::

::: exercise exr:wcub-bent-count {level=2 compute=true}
Use `Transform` of examples/D9/walsh to count the bent functions on 4 bits. A Boolean $f$ is bent there when each entry of the transform of its values is $4$ or $-4$. Run the same count on 2 bits, and say which functions you find.
:::

::: exercise exr:wcub-affine-equality {level=3}
Let $H$ be a subspace of $\mathbb{F}_2^n$, let $a$ be a word, and let $a + H = \{a + h : h \in H\}$. Find the coefficients of $1_{a + H}$. Show that $1_{a + H}$ and $\chi_T 1_{a + H}$, for each set $T$, reach equality in @thm:wcub-uncertainty.
:::

::: exercise exr:wcub-symmetric {level=3}
A function $f$ is *symmetric* if $f(x) = F(|x|)$, where $|x|$ is the number of coordinates $-1$ of $x$ and $F \colon \{0, \dots, n\} \to \mathbb{R}$.

1. Show that $\hat{f}(S)$ depends only on $|S|$.
2. Let $c_k$ be the coefficient at the sets of size $k$. Show that $c_k = 2^{-n} \sum_{j=0}^{n} F(j) \sum_{i} (-1)^i \binom{k}{i} \binom{n-k}{j-i}$.
3. Apply part 2 to $\mathrm{AND}_n$, and compare with @eq:wcub-and.
:::

::: exercise exr:wcub-bent-even {level=3}
Show that a bent function on $n$ bits exists only for $n$ even. Then show with @lem:wcub-product that the product of a bent function on $n$ bits and a bent function on $m$ other bits is bent on $n + m$ bits.
:::

::: exercise exr:wcub-uncertainty-equality {level=4 source=odonnell2014}
You find all cases of equality in @thm:wcub-uncertainty. This answers [@odonnell2014], Exercise 3.15(d). Let $f \ne 0$ satisfy $|\operatorname{supp} f| \cdot |\operatorname{supp} \hat{f}| = 2^n$, and write $B = \operatorname{supp} f$ and $A = \operatorname{supp} \hat{f}$.

1. Go through the proof of @thm:wcub-uncertainty. Show that equality forces three facts. First, $|f(x)| = M$ for each $x \in B$. Second, $|\hat{f}(S)|$ is the same for all $S \in A$. Third, for each $x \in B$ all the numbers $\hat{f}(S) \chi_S(x)$, $S \in A$, have the sign of $f(x)$.
2. Fix $x_0 \in B$, and let $g(x) = f(x_0 x) / f(x_0)$. Show that $g$ satisfies the same equality, with $g(\boldsymbol{1}) = 1$. Show that $\hat{g}(S) = 1 / |\operatorname{supp} \hat{g}|$ for each $S \in \operatorname{supp} \hat{g}$.
3. Fix $S_0 \in \operatorname{supp} \hat{g}$, and let $h = \chi_{S_0} g$. Show that $h = 1_{B'}$, where $B'$ is the support of $g$. Show that $B'$ is the set of the points $x$ with $\chi_U(x) = 1$ for all $U \in \operatorname{supp} \hat{h}$, so that $B'$ is a subspace.
4. Conclude that $f = c \, \chi_T \, 1_{a + H}$ for a number $c \ne 0$, a set $T$, a word $a$ and a subspace $H$. With @exr:wcub-affine-equality, these are all the cases of equality.
:::

::: exercise exr:wcub-lean-majority {level=2 lean=true}
In Lean, write a sign as an integer $a$ with $a = 1$ or $a = -1$. Write the majority of three signs as `if a + b + c > 0 then 1 else -1`. Prove the expansion @eq:wcub-maj3, multiplied by $2$, for all eight inputs.

```lean
example (a b c : ℤ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) :
    2 * (if a + b + c > 0 then (1 : ℤ) else -1) = a + b + c - a * b * c := by
  sorry
```
:::

## Talk about it

- Tell a friend why the expansion of a function on bits is unique. Use the count of the characters and the dimension of the space, and give the example of $\mathrm{Maj}_3$.
- A dictator, a parity, $\mathrm{AND}_5$ and $\mathrm{Maj}_5$ have different bars in @fig:wcub-weights. What does each picture say about the way the function uses its bits?
- The two codes of @sec:wcub-cube give two different polynomials for the same function. Which code would you choose for a computation, and which for a proof?
- *Teach it.* Explain the fast transform at a blackboard with the eight values of $\mathrm{Maj}_3$. Draw the three rounds of @fig:wcub-butterfly, and show why each round needs the results of the round before. Then count the operations for $n = 20$.
- Project: For $n = 3$, find by a full search the smallest value of $\max_S |\hat{f}(S)|$ over all Boolean functions. For $n = 5$, search by random changes of one value at a time. Compare with the bound of @exr:wcub-large-coefficient, and explain why odd $n$ cannot reach it.
