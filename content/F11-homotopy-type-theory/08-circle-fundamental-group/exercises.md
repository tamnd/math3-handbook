---
title: Exercises
---

::: exercise exr:scir-wind-example {level=1 compute=true}
Write $3 := \mathrm{pos}(2)$ and $-5 := \mathrm{neg}(4)$. Compute $\mathrm{wind}(\mathrm{loop}^{3} \bullet \mathrm{loop}^{-5} \bullet \mathrm{loop})$ with part 3 of @prop:scir-winding and @eq:scir-add. Then check your answer with the walk of part 4 of @prop:scir-winding, and with the program in `examples/F11/winding`.
:::

::: exercise exr:scir-product-groups {level=2}
Let $(A, a)$ and $(B, b)$ be pointed types and $k \ge 1$.

1. Prove $\lVert X \times Y \rVert_0 \simeq \lVert X \rVert_0 \times \lVert Y \rVert_0$ for all types $X$ and $Y$.
2. Prove $\pi_k(A \times B, (a, b)) \cong \pi_k(A, a) \times \pi_k(B, b)$ as groups. Use the two projections, part 5 of @prop:scir-groups and @exr:pths-loop-product.
3. Compute the homotopy groups of $S^1 \times S^1$ at $(\mathrm{base}, \mathrm{base})$, and compare with @cor:fgrp-torus of Volume G5.
:::

::: exercise exr:scir-set-groups {level=1}
Let $A$ be a set and $a : A$. Prove from @def:scir-homotopy-group that $\pi_k(A, a)$ is trivial for each $k \ge 1$. Then prove that $\pi_1(\mathcal{U}_0, \mathbf{2})$ has two different elements. Which hypothesis of the first part fails for $\mathcal{U}_0$?
:::

::: exercise exr:scir-degree-product {level=2}
Define the negative of an integer by $-\mathrm{zero} := \mathrm{zero}$, $-\mathrm{pos}(n) := \mathrm{neg}(n)$ and $-\mathrm{neg}(n) := \mathrm{pos}(n)$. Define the product by recursion on the second argument:
$$ \begin{aligned} z \cdot \mathrm{zero} &:= \mathrm{zero}, & z \cdot \mathrm{pos}(0) &:= z, & z \cdot \mathrm{pos}(n+1) &:= z \cdot \mathrm{pos}(n) + z, \\ & & z \cdot \mathrm{neg}(0) &:= -z, & z \cdot \mathrm{neg}(n+1) &:= z \cdot \mathrm{neg}(n) + (-z) . \end{aligned} $$

1. For a loop $p$ prove $p^{-z} = (p^z)^{-1}$ and $(p^z)^w = p^{z \cdot w}$.
2. Let $f, g : S^1 \to S^1$ with $f(\mathrm{base}) \equiv \mathrm{base}$ and $g(\mathrm{base}) \equiv \mathrm{base}$. Prove $\deg(g \circ f) = \deg(g) \cdot \deg(f)$.
3. Compute $\deg(m_3 \circ m_2)$ for the maps of @ex:scir-degrees.
:::

::: exercise exr:scir-double-circle {level=2}
Let $\mathrm{exch} : \mathbf{2} \to \mathbf{2}$ be the swap. Prove $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch}) \simeq S^1$. Compare the maps out of both sides with @cor:hits-yoneda-data, and use @thm:hits-circle-suspension. This finishes @ex:scir-double.
:::

::: exercise exr:scir-cyclic {level=2}
Let $n \ge 1$, and let $c : \mathrm{Fin}(n) \simeq \mathrm{Fin}(n)$ be the cyclic shift, which sends each element to the next one and the last element to the first. Prove that the total space of $P_{(\mathrm{Fin}(n), c)}$ is equivalent to $S^1$. Draw the total space for $n = 4$. What changes if $c$ is a permutation with two cycles?
:::

::: exercise exr:scir-auto {level=3}
Prove $(S^1 \simeq S^1) \simeq S^1 + S^1$. Use @thm:scir-self-maps, and show that the map with the data $(x, d)$ is an equivalence exactly when $d = 1$ or $d = -1$. You may use that $d \cdot z = 1$ in $\mathbb{Z}$ forces $d = 1$ or $d = -1$.
:::

::: exercise exr:scir-pi-loops {level=2}
Prove $\prod_{x : S^1} (x = x) \simeq \mathbb{Z}$. Describe the section that matches the integer $1$.
:::

::: exercise exr:scir-sphere-maps {level=2}
Let $S^2 := \Sigma S^1$, pointed at $\mathrm{N}$. Prove that the type $S^2 \to_\bullet (S^1, \mathrm{base})$ of pointed maps is contractible. Which homotopy group of $S^1$ does this compute?
:::

::: exercise exr:scir-not-retract {level=2}
Let $A$ be a type with maps $s : S^1 \to A$ and $r : A \to S^1$ and a homotopy $r \circ s \sim \mathrm{id}_{S^1}$.

1. Prove that $A$ is not contractible.
2. Prove that $A$ is not a set.
3. Show that $S^1$ is a retract of $S^1 \times S^1$. Why does this agree with parts 1 and 2?
:::

::: exercise exr:scir-figure-eight {level=2 compute=true}
Let $t_a$ and $t_b$ be the transpositions of $\mathrm{Fin}(3)$ that swap the first two and the last two elements. Build a family over $W_{\mathbf{2}}$ with the fiber $\mathrm{Fin}(3)$ and the transports $t_a$ along $\ell_a$ and $t_b$ along $\ell_b$. Use it to prove $\ell_a \bullet \ell_b \ne \ell_b \bullet \ell_a$, without @thm:scir-bouquet. Check the transports with the program.
:::

::: exercise exr:scir-count-reduced {level=2 compute=true}
Prove that there are $4 \cdot 3^{n-1}$ reduced words of length $n \ge 1$ in the letters $a^{\pm 1}$ and $b^{\pm 1}$. How many are there for a type $A$ with $k$ elements? Check the numbers $1, 4, 12, 36, 108$ for the lengths $0$ to $4$ with the program.
:::

::: exercise exr:scir-bouquet-suspension {level=2}
Let $A : \mathcal{U}_i$ be any type.

1. Prove $W_A \simeq \Sigma(A + \mathbf{1})$. Compare the maps out with @cor:hits-yoneda-data, and give a path from the image of $\mathrm{pt}$ to $\mathrm{N}$.
2. Conclude that $\Omega(\Sigma \mathrm{Fin}(n+1), \mathrm{N})$ is equivalent to the reduced words in $n$ letters.
3. Which known result is the case $n = 1$?
:::

::: exercise exr:scir-random-words {level=2 compute=true}
We can draw a word in $\mathrm{loop}$ and $\mathrm{loop}^{-1}$ in the plane. Each letter goes once around the unit circle, counterclockwise or clockwise, in $7$ straight steps. Write a program that draws $200$ random words this way. For each word compare the total turning angle around $0$, divided by $2\pi$, with the winding number of part 4 of @prop:scir-winding. Explain why they agree.
:::

::: exercise exr:scir-total-contractible {level=3}
Let $X : \mathcal{U}_0$ and $e : X \simeq X$. Prove that the total space of $P_{(X, e)}$ is contractible exactly when there merely is a path $(X, e) = (\mathbb{Z}, \mathrm{succ})$ in $\sum_{Y : \mathcal{U}_0} (Y \simeq Y)$. Then show that the word "merely" cannot be dropped: no function gives such a path for each $(X, e)$ with a contractible total space.
:::

::: exercise exr:scir-free-hom {level=3}
Let $A$ have decidable equality, with $\mathrm{red}$ and the product $u \cdot v$ on $\mathrm{Red}(A)$ as in @sec:scir-bouquet.

1. For a word $v$ let $\sigma_v$ apply the maps $\sigma_x$ for its letters in turn: $\sigma_\varnothing := \mathrm{id}$ and $\sigma_{v x} := \sigma_x \circ \sigma_v$. Prove $\sigma_{\mathrm{red}(v)}(u) = \sigma_v(u)$ for each reduced word $u$. Conclude that the product is associative, without loops and without @thm:scir-bouquet.
2. Let $G$ be a group and $h : A \to G$. Prove that there is exactly one homomorphism $H : \mathrm{Red}(A) \to G$ with $H(a^{+}) = h(a)$ for each $a : A$.
3. Part 3 of @thm:scir-bouquet also proves that the product is associative. Where does each of the two proofs do the work?
:::

::: exercise exr:scir-lean {level=2 lean=true}
Mathlib has the topological circle `AddCircle 1`, a loop `AddCircle.zsmulLoop` that goes $n$ times around it, and a winding number `AddCircle.windingNumber` on its fundamental group. Prove that the loop that goes three times backward has the winding number $-3$. Then prove that the winding number turns a product of classes into a sum. Compare with @prop:scir-winding.

```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

instance : Fact ((0 : ℝ) < 1) := ⟨one_pos⟩

example : AddCircle.windingNumber (x := ((0 : ℝ) : AddCircle (1 : ℝ)))
    (.of (.mk (AddCircle.zsmulLoop 1 0 (-3)))) = -3 := by
  sorry

example (γ δ : FundamentalGroup (AddCircle (1 : ℝ)) ((0 : ℝ) : AddCircle (1 : ℝ))) :
    AddCircle.windingNumber (γ * δ) =
      AddCircle.windingNumber γ + AddCircle.windingNumber δ := by
  sorry
```
:::

## Talk about it

- Tell a friend how the spiral stair of @fig:scir-spiral counts the turns of a walk around a pillar. Say why the stair has no top floor and no bottom floor.
- The topological proof of @thm:fgrp-circle cuts a square into small squares, and the proof of @thm:scir-loops has no such step. Discuss where the work of the topological proof went.
- *Teach it.* Explain @thm:scir-bouquet with @fig:scir-tree. Let your listener give a word in $a$ and $b$, and walk it on the tree together.
- Project: extend the program in `examples/F11/winding` to a bouquet of $k$ circles with a family of permutations of $\mathrm{Fin}(m)$. Count the components of the total space, and list the words of length at most $4$ whose transport is the identity.
