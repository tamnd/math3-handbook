---
title: Exercises
---

::: exercise exr:freu-base-loop {level=1}
Let $(X, x_0)$ be a pointed type. Prove $\sigma(x_0) = \mathrm{refl}$ without the name $\iota$: generalize $m_{x_0}$ to a path $r : \mathrm{N} = y$ with $y$ free and use based path induction. Then prove that for $X := \mathbf{1}$ the map $\sigma$ is homotopic to the constant map with value $\mathrm{refl}$.
:::

::: exercise exr:freu-s5 {level=1}
Show that $\pi_k(S^5) \to \pi_{k+1}(S^6)$ is an isomorphism for $1 \le k \le 8$ and surjective for $k = 9$. Which results do you use?
:::

::: exercise exr:freu-below {level=1}
Let $n \ge 2$ and $1 \le k < n$. Prove that $\pi_k(S^n)$ is trivial.
:::

::: exercise exr:freu-not-truncated {level=2}
Prove that $S^n$ is not an $(n - 1)$-type, for each $n \ge 0$. Treat $n = 0$ and $n = 1$ apart from $n \ge 2$.
:::

::: exercise exr:freu-pi4-cyclic {level=2}
Prove that $\pi_4(S^3)$ is a cyclic group, and that the image of a generator of $\pi_3(S^2)$ generates it.
:::

::: exercise exr:freu-stem-one {level=2}
Prove $\pi_{n+1}(S^n) \cong \pi_4(S^3)$ for all $n \ge 3$. With the result of Brunerie in @sec:freu-known, what is the group?
:::

::: exercise exr:freu-degree {level=2}
Let $n \ge 1$. Prove that the set $\lVert S^n \to_\bullet S^n \rVert_0$ of classes of pointed maps is in bijection with $\mathbb{Z}$.
:::

::: exercise exr:freu-truncations {level=2}
Let $(X, x_0)$ be pointed and $n$-connected, with $n \ge 0$. Prove $\lVert X \rVert_{2n} \simeq \lVert \Omega \Sigma X \rVert_{2n}$.
:::

::: exercise exr:freu-suspension-connected {level=2}
Let $(X, x_0)$ be pointed and $n$-connected, with $n \ge 0$. Prove from @thm:freu-freudenthal that $\Sigma X$ is $(n + 1)$-connected, without @cor:trnc-spheres. Show first that $\Sigma X$ is $0$-connected and that $\Omega \Sigma X$ is $n$-connected.
:::

::: exercise exr:freu-false-bound {level=2}
Let $h : A \to B \to Y$ be a map of two variables, $\gamma : a = a'$ and $\delta : b = b'$. Prove the square law
$$ \mathrm{ap}_{h(-, b)}(\gamma) \bullet \mathrm{ap}_{h(a', -)}(\delta) = \mathrm{ap}_{h(a, -)}(\delta) \bullet \mathrm{ap}_{h(-, b')}(\gamma) . $$
Then let $Y := W_{\mathbf{2}}$ be the figure eight with the loops $\ell_0$ and $\ell_1$ of @thm:scir-bouquet, and let $f := \mathrm{rec}_{S^1}(\mathrm{pt}, \ell_0)$ and $g := \mathrm{rec}_{S^1}(\mathrm{pt}, \ell_1)$, as in @ex:freu-commuting-square. Take $\mathrm{refl}$ as the path $p : f(\mathrm{base}) = g(\mathrm{base})$ of the theorem. Prove that there are no $h$, $H_1$, $H_2$ with a path $H_1(\mathrm{base})^{-1} \bullet H_2(\mathrm{base}) = \mathrm{refl}$. Conclude that @thm:freu-wedge-connectivity is false with $n + m + 1$ in place of $n + m$.
:::

::: exercise exr:freu-not-injective {level=2}
Take $\pi_4(S^3) \cong \mathbb{Z}/2$ as a given fact. Prove that $\pi_3(S^2) \to \pi_4(S^3)$ is not injective. Explain why this shows that the range $k \le 2n - 2$ of @thm:freu-spheres cannot be longer for $n = 2$.
:::

::: exercise exr:freu-unit-type {level=2}
Prove that $\Sigma \mathbf{1}$ is contractible, and that for $X := \mathbf{1}$ the map $\sigma$ is an equivalence. What does @thm:freu-freudenthal say for this $X$?
:::

::: exercise exr:freu-zero-sphere {level=2}
Let $X := S^0 \equiv \mathbf{2}$, pointed at $0_{\mathbf{2}}$. With @thm:hits-circle-suspension and @thm:scir-loops, find the integers that correspond to $\sigma(0_{\mathbf{2}})$ and $\sigma(1_{\mathbf{2}})$, and show that $\sigma$ is not surjective. Which hypothesis of @thm:freu-freudenthal fails, and which connectivity of $X$ would it need?
:::

::: exercise exr:freu-extension-level {level=3}
Let $A$, $B$, $f$, $g$ and $p$ be as in @thm:freu-wedge-connectivity, but let $P$ be a family of $(n + m + r)$-types with $r \ge 0$. Let $Q$ be as in its proof. Prove that the type $\sum_{\ell : \prod_{a} Q(a)} \big(\ell(a_0) = (g, p^{-1})\big)$ of extensions is an $(r - 2)$-type. So it is contractible for $r = 0$, and a proposition for $r = 1$. Give a case with $r = 1$ where it is empty.
:::

::: exercise exr:freu-stable-table {level=2 compute=true}
The program in `examples/F11/stable` holds the groups of @fig:freu-table. Print the ends $2n - 2$ of the ranges for $1 \le n \le 7$. Then compare $\pi_k(S^n)$ with $\pi_{k+1}(S^{n+1})$ at each place of the range where both groups are in the table, so for $k \le 7$ and $n \le 5$. Check by hand that there are $2 + 4 + 6 + 7 = 19$ such places with $k \ge 1$, and run the tests.
:::

::: exercise exr:freu-lean-ranges {level=2 lean=true}
Prove the arithmetic of the ranges in Lean: $n \le 2n - 2$ for $n \ge 2$, and the stem $s$ is in the stable range from $n = s + 2$ on. Subtraction on $\mathbb{N}$ in Lean is truncated at $0$.

```lean
import Mathlib.Data.Nat.Notation

theorem range_diag (n : ℕ) (h : 2 ≤ n) : n ≤ 2 * n - 2 := by
  sorry

theorem range_stem (s n : ℕ) (h : s + 2 ≤ n) : n + s ≤ 2 * n - 2 := by
  sorry
```
:::

## Talk about it

- Explain to a friend why the loop $\sigma(x)$ in @fig:freu-sigma needs the meridian of the base point, and what goes wrong with the meridian $\mathrm{merid}(x)$ by itself.
- The proof builds a family of codes, as Chapter 8 did for the circle. Compare the two families: their fibers, their transports and the role of univalence.
- *Teach it.* Show @fig:freu-table, let the listener find the stable range, and then say which entries this book proves for types.
- Project: add the stems $s = 4$ to $s = 7$ from [@toda1962] to the program in `examples/F11/stable`, and list where each stem enters the stable range.
