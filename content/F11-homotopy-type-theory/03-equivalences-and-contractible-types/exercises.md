---
title: Exercises
---

::: exercise exr:eqvt-inverse-composite {level=1}
Let $f : A \to B$ and $g : B \to C$ be contractible maps. Prove that $g \circ f$ is a contractible map, and that $f$ has an inverse that is a contractible map. Use the cycle of @sec:eqvt-adjoint to move between the three definitions, and say at each step which form you use.
:::

::: exercise exr:eqvt-contractible-unit {level=1}
Let $!_A : A \to \mathbf{1}$ be the map with value $\star$. Prove that $A$ is contractible exactly when $!_A$ is an equivalence. Give the data in both directions.
:::

::: exercise exr:eqvt-unit-laws {level=1}
Give an inverse with two homotopies for the first projection $A \times \mathbf{1} \to A$, and for the map $\mathbf{0} + A \to A$ that is the identity on $\mathrm{inr}$.
:::

::: exercise exr:eqvt-two-times {level=1}
Prove $\mathbf{2} \times A \simeq A + A$ with an explicit pair of maps and two homotopies.
:::

::: exercise exr:eqvt-fin-five {level=1 compute=true}
Let $f : \mathrm{Fin}(5) \to \mathrm{Fin}(3)$ have the values $2, 0, 2, 1, 0$. List the three fibers of $f$ and their sizes. Then explain, in type theory, why $f$ is not a contractible map: name a fiber and two of its elements with no path between them. Check your list with the program in examples/F11/equivalences.
:::

::: exercise exr:eqvt-retract-prop {level=2}
Let any two elements of $B$ have a path between them, and let $A$ be a retract of $B$ by $(s, r, H)$. Give, for all $x, y : A$, a path $x = y$.
:::

::: exercise exr:eqvt-swap-not-id {level=2}
Let $s : \mathbf{2} \to \mathbf{2}$ be the swap of @ex:eqvt-swap. Prove that $s$ is a contractible map, with the centers of both fibers. Then prove that there is no homotopy $s \sim \mathrm{id}_{\mathbf{2}}$: give a map $(s \sim \mathrm{id}_{\mathbf{2}}) \to \mathbf{0}$.
:::

::: exercise exr:eqvt-two-of-six {level=2}
Let $f : A \to B$, $g : B \to C$ and $h : C \to D$, and let $g \circ f$ and $h \circ g$ be equivalences. Prove that $f$, $g$ and $h$ are equivalences. Hint: first find a left and a right inverse of $g$.
:::

::: exercise exr:eqvt-coproduct-paths {level=2}
Let $a_0 : A$. Define $\mathrm{code} : A + B \to \mathcal{U}$ by $\mathrm{code}(\mathrm{inl}(a)) := (a_0 = a)$ and $\mathrm{code}(\mathrm{inr}(b)) := \mathbf{0}$. Use @thm:eqvt-fundamental-identity to prove $(\mathrm{inl}(a_0) = z) \simeq \mathrm{code}(z)$ for all $z : A + B$. Compare the work with the proof of @thm:pths-coproduct.
:::

::: exercise exr:eqvt-composite-fibre {level=2}
Let $f : A \to B$, $g : B \to C$ and $c : C$. Prove
$$\mathrm{fib}_{g \circ f}(c) \simeq \sum_{w : \mathrm{fib}_g(c)} \mathrm{fib}_f(\mathrm{pr}_1 w),$$
with an explicit pair of maps and two homotopies.
:::

::: exercise exr:eqvt-total-counterexample {level=2}
Define $P, Q : \mathbf{2} \to \mathcal{U}$ by $P(0_{\mathbf{2}}) := \mathbf{1}$, $P(1_{\mathbf{2}}) := \mathbf{0}$, $Q(0_{\mathbf{2}}) := \mathbf{0}$ and $Q(1_{\mathbf{2}}) := \mathbf{1}$. Prove $\sum_{x : \mathbf{2}} P(x) \simeq \sum_{x : \mathbf{2}} Q(x)$. Then give a map from $\prod_{x : \mathbf{2}} (P(x) \to Q(x))$ to $\mathbf{0}$. Which hypothesis of @thm:eqvt-total fails for the equivalence of total spaces?
:::

::: exercise exr:eqvt-qinv-id {level=2}
For $g, k : A \to A$ define $\mathrm{happly}_{g,k} : (g = k) \to (g \sim k)$ by path induction, with $\mathrm{happly}_{g,g}(\mathrm{refl}_g) := \lambda x.\, \mathrm{refl}_{g(x)}$. Assume function extensionality as a named hypothesis: each $\mathrm{happly}_{g,k}$ has an inverse with two homotopies. Prove that the type $\sum_{g : A \to A} ((g \sim \mathrm{id}_A) \times (g \sim \mathrm{id}_A))$ of inverses with two homotopies for $\mathrm{id}_A$ is equivalent to $\prod_{x : A} (x = x)$.
:::

::: exercise exr:eqvt-transfer {level=2}
Let $e : A \to B$ be an equivalence. Prove that $A$ is contractible exactly when $B$ is, and that any two elements of $A$ have a path between them exactly when the same holds in $B$. Use @thm:eqvt-ap-equivalence in one direction.
:::

::: exercise exr:eqvt-count {level=2 compute=true}
Count the pairs $(s, r)$ of maps $s : \mathrm{Fin}(2) \to \mathrm{Fin}(3)$ and $r : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ with $r \circ s = \mathrm{id}$, first by hand and then with a program. Then test all $256$ maps $\mathrm{Fin}(4) \to \mathrm{Fin}(4)$ by their fibers and count the maps with exactly one point in each fiber. The numbers are $12$ and $24$. Explain both numbers.
:::

::: exercise exr:eqvt-identity-system {level=3}
Let $R : A \to A \to \mathcal{U}$ and $\rho : \prod_{a : A} R(a, a)$. Assume the induction rule of based paths for $R$ up to a path: for each $a : A$, each $D : \prod_{y : A} (R(a, y) \to \mathcal{U})$ and each $d : D(a, \rho(a))$ there is $s : \prod_{y : A} \prod_{t : R(a, y)} D(y, t)$ with a path $s(a, \rho(a)) = d$. Prove that each family of maps $h_a : \prod_{y : A} ((a = y) \to R(a, y))$ with a path $h_a(a, \mathrm{refl}_a) = \rho(a)$ consists of equivalences. Then prove that two such families $h_a$ and $h'_a$ agree up to a homotopy: give $h_a(y, p) = h'_a(y, p)$ for all $y$ and $p$.
:::

::: exercise exr:eqvt-pullback-composite {level=3}
Let $f : A \to B$, $g : B \to C$ and $k : D \to C$. Write $P := B \times_C D$ with its projections $\pi_1, \pi_2$ and its homotopy $\pi$. Prove $A \times_B P \simeq A \times_C D$, where $A \times_B P$ is the pullback of $f$ and $\pi_1$, and $A \times_C D$ is the pullback of $g \circ f$ and $k$. Give the map, all homotopies of the squares that you use, and the order of each composite. Use @prop:eqvt-pullback-paste.
:::

::: exercise exr:eqvt-lean-bijective {level=2 lean=true}
In Lean, build an `Equiv` from a map with exactly one preimage of each point. Use `Function.bijective_iff_existsUnique` and `Equiv.ofBijective`. Why does Lean need no data beyond the existence of the preimages, while @thm:eqvt-contractible-fibres needs a center and a contraction?

```lean
noncomputable example {α β : Type} (f : α → β) (h : ∀ b : β, ∃! a : α, f a = b) :
    α ≃ β := by
  sorry
```
:::

## Talk about it

- Tell a friend why "$f$ has an inverse with two homotopies" is not the same kind of statement as "$f$ is a bijection", although for finite sets it gives the same maps.
- The triangle law ties two homotopies together. Discuss why one law is enough, and what the second triangle law of category theory would add.
- *Teach it.* Explain the fundamental theorem of identity types with the singleton type of @fig:eqvt-singleton as the picture. Show why a contractible total space forces each map $\kappa_x$ to be an equivalence.
- Project: Extend the program in examples/F11/equivalences to count, for $n \le 4$, the maps $\mathrm{Fin}(n) \to \mathrm{Fin}(n)$ with a left inverse, with a right inverse, and with both. Explain the three counts.
