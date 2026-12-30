---
title: Exercises
---

::: exercise exr:hfib-constant-map {level=1}
Let $(A, a_0)$ and $(B, b_0)$ be pointed types, and let $c : A \to B$ be the constant map with value $b_0$. Prove $\mathrm{fib}_c(b_0) \simeq A \times \Omega(B, b_0)$.
:::

::: exercise exr:hfib-point-fibre {level=1}
Let $(A, a_0)$ be a pointed type and $\hat a_0 : \mathbf{1} \to A$ the map with value $a_0$. Prove $\mathrm{fib}_{\hat a_0}(a_0) \simeq \Omega(A, a_0)$. What does @thm:hfib-long-exact say for this map?
:::

::: exercise exr:hfib-circle-route {level=1}
Use @thm:hfib-coverings and $\pi_1(S^1) \cong \mathbb{Z}$. Prove that an action of $\mathbb{Z}$ on a set $X$ is the same as an equivalence $X \simeq X$, namely the action of $1$. Get the three classes of @ex:hfib-circle-three again.
:::

::: exercise exr:hfib-loop-h-space {level=1}
Let $(A, a_0)$ be a pointed type. Prove that $\Omega(A, a_0)$ with $\mu(p, q) := p \bullet q$ and the unit $\mathrm{refl}$ is an H-space. Are its translations equivalences?
:::

::: exercise exr:hfib-and {level=2}
Prove that $\mathbf{2}$ with $\mu(x, y) := x \wedge y$ and the unit $1_{\mathbf{2}}$ is an H-space, and that the translation by $0_{\mathbf{2}}$ is not an equivalence. Which hypothesis of @prop:hfib-translations fails?
:::

::: exercise exr:hfib-xor-double {level=2}
Let $H$ be the family of @ex:hfib-xor over $\Sigma \mathbf{2}$, and let $\varphi : S^1 \simeq \Sigma \mathbf{2}$ be the equivalence of @thm:hits-circle-suspension. Prove $H \circ \varphi = \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$, the family of @ex:scir-double. Then prove $\mathbf{2} * \mathbf{2} \simeq S^1$ in two ways: with @ex:scir-double, and with @prop:hits-join-two.
:::

::: exercise exr:hfib-commutative {level=2}
Let $(A, e, \mu, l, r)$ be an H-space. Prove that $\pi_1(A, e)$ is commutative. Hint: for loops $p$ and $q$ at $e$, compare the loop $\mathrm{ap}_\mu(\mathrm{pair}^=(p, q))$ with $p \bullet q$ and with $q \bullet p$, by $l$ and $r$.
:::

::: exercise exr:hfib-surjective {level=2}
Let $f : E \to B$ be a pointed map whose fiber over the base point is $0$-connected. Prove that $\pi_1(f)$ is surjective.
:::

::: exercise exr:hfib-connecting {level=2}
Use only the long exact sequence of $S^1 \to E \to S^2$ and the fact that $E$ is $2$-connected (@thm:hfib-hopf, parts 1 and 2). Prove that $\pi_1(S^2)$ is trivial and that $\partial_1 : \pi_2(S^2) \to \pi_1(\mathrm{fib}_p(\mathrm{N}))$ is an isomorphism. Why does the map $\partial_0$ give no information here?
:::

::: exercise exr:hfib-truncated-product {level=2}
Prove that $\pi_n(S^2, \mathrm{N})$ and $\pi_n(S^3 \times \lVert S^2 \rVert_2)$ are isomorphic for each $n \ge 1$, with the base point $(\mathrm{N}, \lvert \mathrm{N} \rvert_2)$. Use @cor:trnc-homotopy-groups, @cor:hfib-sphere-groups and @exr:scir-product-groups.
:::

::: exercise exr:hfib-torus {level=2}
Let $T := S^1 \times S^1$, pointed at $t_0 := (\mathrm{base}, \mathrm{base})$, and let $U$ be its universal covering of @prop:hfib-universal. Prove $U(t_0) \simeq \mathbb{Z} \times \mathbb{Z}$, and prove that $\sum_t U(t)$ is contractible.
:::

::: exercise exr:hfib-count {level=2 compute=true}
With @thm:act-burnside, compute by hand the number of conjugacy classes of $S_3$, and the number of orbits of $S_3$ on pairs $(\sigma, \tau)$ under $f \cdot (\sigma, \tau) := (f \sigma f^{-1}, f \tau f^{-1})$. Then count the pairs that generate a transitive subgroup. Compare with the numbers $3$, $11$ and $26$ of the program in `examples/F11/coverings`.
:::

::: exercise exr:hfib-hopf-identity {level=2 compute=true}
Check @eq:hfib-hopf-identity by hand. Find all points of $S^3$ over $(0, 1)$, and over $(1, 0)$. Then run the test of the program in `examples/F11/coverings` that checks the identity at random points.
:::

::: exercise exr:hfib-lean-identity {level=2 lean=true}
Prove the identity in Lean, and say why it shows that the map sends $S^3$ to $S^2$.

```lean
import Mathlib.Analysis.Complex.Basic

open Complex ComplexConjugate

theorem hopf_identity (z w : ℂ) :
    normSq (2 * z * conj w) + (normSq z - normSq w) ^ 2 =
      (normSq z + normSq w) ^ 2 := by
  sorry
```
:::

::: exercise exr:hfib-not-equivalent {level=3}
This exercise is about spaces, with the tools of Volume G5. In topology $\mathbb{C}P^\infty$ has $\pi_2 \cong \mathbb{Z}$ and no other nontrivial homotopy groups, like the type $\lVert S^2 \rVert_2$. So the spaces $S^2$ and $S^3 \times \mathbb{C}P^\infty$ have isomorphic homotopy groups. Prove that they are not homotopy equivalent, by their homology in degree $4$.
:::

::: exercise exr:hfib-two-torsors {level=3}
Let $B := \sum_{X : \mathcal{U}_0} \lVert X \simeq \mathbf{2} \rVert_{-1}$, pointed at $(\mathbf{2}, \lvert \mathrm{id} \rvert_{-1})$. Prove that $B$ is $0$-connected and that $\Omega(B) \simeq \mathbf{2}$. Then prove that the family $(X, s) \mapsto X$ has a contractible total space. Which covering of @prop:hfib-universal is it?
:::

::: exercise exr:hfib-subgroups {level=3 compute=true}
Prove that the free group on two letters has exactly $13$ subgroups of index $3$. Use coverings of the figure eight with three sheets and a chosen point in the fiber, and the $26$ pairs of @exr:hfib-count. Compare with the count of @prop:covr-hall-count and with the program.
:::

## Talk about it

- Explain to a friend why a family of sets over the circle is a set with one bijection. Use @fig:hfib-coverings.
- The classical classification of coverings needs local conditions on the space, and @thm:hfib-coverings needs none. Discuss what the conditions do in topology.
- *Teach it.* Show @fig:hfib-rings and explain why each two rings link once. Then say what the type theory proves and what it does not prove about the rings.
- Project: extend the program in `examples/F11/coverings` to four sheets. Count the coverings of the figure eight with four sheets, and the subgroups of index $4$ of the free group.
