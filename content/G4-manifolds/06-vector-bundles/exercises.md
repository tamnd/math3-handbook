---
title: Exercises
---

::: exercise exr:vbd-ts1-angle {level=1}
Let $\partial_\theta$ be the field $(-y, x)$ on $S^1$. Show that $TS^1 \to S^1 \times \mathbb{R}$, $(p, c\,\partial_\theta|_p) \mapsto (p, c)$, is an isomorphism of vector bundles. Write its inverse as a map into $S^1 \times \mathbb{R}^2$, with $TS^1 \subseteq S^1 \times \mathbb{R}^2$.
:::

::: exercise exr:vbd-mobius-not-cylinder {level=1}
Remove the zero section from the cylinder $E_0$ and from the Möbius band $E_1$.

1. Show that what is left of $E_0$ has two components, the points with $v > 0$ and the points with $v < 0$.
2. Show that what is left of $E_1$ is connected: join $[t, 1]$ to $[t, -1]$ by a path that avoids the zero section.
3. Deduce once more that $E_0$ and $E_1$ are not isomorphic.
:::

::: exercise exr:vbd-rank-sum {level=1}
Let $M$ have dimension $n$. Give the rank of each bundle, and the dimension of its total space: $TM \oplus T^*M$; $\mathrm{Hom}(TM, TM)$; $TM \otimes TM \otimes T^*M$; $\gamma^1_n$ over $\mathbb{R}P^n$; $\gamma^2(\mathbb{R}^5)$ over $\mathrm{Gr}(2, \mathbb{R}^5)$; the normal bundle of a surface in $\mathbb{R}^5$.
:::

::: exercise exr:vbd-frames {level=2}
On $M = \mathbb{R}^2 \setminus \{ \mathbf{0} \}$ let $X_1 = (x\,\partial/\partial x + y\,\partial/\partial y)/r$ and $X_2 = -y\,\partial/\partial x + x\,\partial/\partial y$, with $r = \sqrt{x^2 + y^2}$.

1. Show that $X_1, X_2$ is a global frame of $TM$.
2. Let $\Phi$ be the trivialization of @thm:vbd-frame-trivial for this frame, and $\Psi$ the one of the frame $\partial/\partial x, \partial/\partial y$. Find the matrix $g(p)$ with $\Psi \circ \Phi^{-1}(p, \mathbf{c}) = (p, g(p)\mathbf{c})$, and its determinant.
3. What is the winding number of the loop $\theta \mapsto g(\cos\theta, \sin\theta)$?
:::

::: exercise exr:vbd-tt2 {level=2}
Let $T^2$ be the torus of revolution @eq:smf-torus with $0 < b < a$.

1. Show that $\mathbf{x}_u$ and $\mathbf{x}_v$, read as fields on $T^2$, are well defined and smooth, though the angles $u$ and $v$ are only defined up to $2\pi$.
2. Show that they are a basis of each tangent plane, so that $T^2$ is parallelizable.
3. Show that the torus $T^n = S^1 \times \dots \times S^1$ is parallelizable.
:::

::: exercise exr:vbd-tm-cocycle {level=2}
Let $(U_\alpha, \varphi_\alpha)$ be the charts of an atlas of $M$, and $g_{\alpha\beta}(p)$ the Jacobian matrix of $\varphi_\alpha \circ \varphi_\beta^{-1}$ at $\varphi_\beta(p)$, as in @ex:vbd-tangent-transition.

1. Prove @eq:vbd-cocycle for these matrices with the chain rule, without @thm:vbd-cocycle.
2. Show that $h_{\alpha\beta} = (g_{\alpha\beta}^{-1})^{\mathsf T}$ is a cocycle too.
3. Show that $\det g_{\alpha\beta}$ is a cocycle of $1 \times 1$ matrices. Compute it for the two stereographic charts of $S^2$, and show that it is negative on the whole overlap.
:::

::: exercise exr:vbd-tautological-rp1 {level=2}
Take $n = 1$ in @eq:vbd-tautological-transition.

1. Describe the two charts $U_1$ and $U_2$ of $\mathbb{R}P^1$ and show that $U_1 \cap U_2$ has two components.
2. Show that $g_{12} = x^1/x^2$ is positive on one component and negative on the other.
3. Compare with @eq:vbd-mobius-cocycle, through the diffeomorphism $h$ of @prop:vbd-tautological-mobius. Which component corresponds to $A$ and which to $B$?
:::

::: exercise exr:vbd-pullback-double {level=2}
Let $f \colon S^1 \to S^1$ be $f(z) = z^2$. Write $q = (\cos s, \sin s)$.

1. Show that $\sigma(q) = (q, [2s, 1])$ is a well defined section of $f^*E_1$, using @eq:vbd-mobius-operations.
2. Deduce that $f^*E_1$ is trivial.
3. For $f(z) = z^3$, is $f^*E_1$ trivial? Use the sign product of @thm:vbd-line-bundles-circle or a section.
:::

::: exercise exr:vbd-normal-level-set {level=2}
Let $F \colon \mathbb{R}^n \to \mathbb{R}^{n - m}$ be smooth with the regular value $c$, and $M = F^{-1}(c)$.

1. Show that the gradients $\nabla F^1, \dots, \nabla F^{n - m}$ are a global frame of $NM$, so that $NM$ is trivial.
2. Give the frame for $S^{n-1} \subseteq \mathbb{R}^n$, and for the torus $(\sqrt{x^2 + y^2} - 2)^2 + z^2 = 1$.
3. Let $\mathbf{N}(t)$ be the unit normal $\mathbf{x}_t \times \mathbf{x}_s / \lvert \mathbf{x}_t \times \mathbf{x}_s \rvert$ of the Möbius surface @eq:vbd-mobius-surface at $(t, 0)$. Show that $\mathbf{N}(t + 2\pi) = -\mathbf{N}(t)$, and deduce that this surface is not a regular level set of a function $\mathbb{R}^3 \to \mathbb{R}$.
:::

::: exercise exr:vbd-tsn-sum {level=2}
Show that $TS^n \oplus \varepsilon^1 \to S^n \times \mathbb{R}^{n+1}$, $(p, v, c) \mapsto (p, v + cp)$, is an isomorphism. Deduce that $TS^n \oplus NS^n$ is trivial, and that $TS^n$ is stably trivial for each $n$. For which $n$ do you know that $TS^n$ itself is trivial?
:::

::: exercise exr:vbd-ts3-quaternion {level=3}
Let $Y_1(q) = qi$, $Y_2(q) = qj$, $Y_3(q) = qk$ on $S^3$, with right multiplication.

1. Write $Y_1, Y_2, Y_3$ in coordinates, and show that they are a global frame of $TS^3$.
2. Show that $Y_m(q) = \sum_l A_{lm}(q) X_l(q)$, where $X_l$ are the fields of @eq:vbd-s3-frame and $A(q)$ is the matrix of the map $v \mapsto qv\bar{q}$ on the imaginary quaternions, in the basis $i, j, k$.
3. Compute $A(q)$ for $q = \cos\alpha + i\sin\alpha$, and show that it is a rotation. About which axis, and by which angle?
:::

::: exercise exr:vbd-tube-curve {level=3}
Let $\mathbf{c} \colon \mathbb{R} \to \mathbb{R}^3$ be a smooth curve with unit speed and period $L$, whose image $C$ is an embedded circle. Let $T = \mathbf{c}'$.

1. Let $U$ solve $U' = -(U \cdot T')\,T$ with $U(0) \perp T(0)$ and $\lvert U(0) \rvert = 1$. Show that $U(t) \perp T(t)$ and $\lvert U(t) \rvert = 1$ for all $t$, and that $W = T \times U$ satisfies $W' = -(W \cdot T')\,T$.
2. Show that $U(L) = \cos\alpha \, U(0) + \sin\alpha \, W(0)$ for some angle $\alpha$.
3. Let $V(t) = \cos(\alpha t/L)\,U(t) - \sin(\alpha t/L)\,W(t)$. Show that $V(L) = V(0)$, and deduce that $V$ and $T \times V$ give a global frame of $NC$.
4. Deduce from @thm:vbd-tubular that a thin tube round $C$ is diffeomorphic to $S^1 \times D^2$.
:::

::: exercise exr:vbd-line-bundles {level=3}
1. Let $L$ be a line bundle over a manifold $M$ with local trivializations whose transition functions are all positive. Show that $L$ is trivial, with a partition of unity as in the proof of @thm:vbd-line-bundles-circle.
2. Deduce that $L \otimes L$ is trivial for each line bundle $L$ over each manifold.
3. Show that $s_1[t] = [t, (\cos\tfrac{t}{2}, \sin\tfrac{t}{2})]$ and $s_2[t] = [t, (-\sin\tfrac{t}{2}, \cos\tfrac{t}{2})]$ are well defined sections of $E_1 \oplus E_1$, where $[t, (v, w)] = [t + 2\pi, (-v, -w)]$. Deduce that $E_1 \oplus E_1$ is trivial, though $E_1$ is not.
:::

::: exercise exr:vbd-clutching-ts2 {level=3}
Replace the chart $\varphi_S$ of $S^2$ by $\bar\varphi_S = \rho \circ \varphi_S$, where $\rho(u^1, u^2) = (u^1, -u^2)$.

1. Show that the clutching function of $TS^2$ for the charts $\varphi_N$ and $\bar\varphi_S$ is $\rho \, c_{TS^2}(\theta)$, and that this is the rotation by the angle $\pi - 2\theta$.
2. Deduce that its winding number is $-2$, with the determinant $1$.
3. Explain the change of sign. Show that $w(BA) = -w(A)$ and $w(AB) = w(A)$ for a constant reflection $B$.
4. In complex notation, $\bar\varphi_S \circ \varphi_N^{-1}(u) = 1/u$. Read the clutching function as multiplication by the complex derivative of $1/u$ on the circle $\lvert u \rvert = 1$.
:::

::: exercise exr:vbd-steenrod {level=4 source=steenrod1951}
Read the first sections of Part I of Steenrod's *The Topology of Fibre Bundles* [@steenrod1951], on coordinate bundles, and the section of Part II on bundles over spheres. How does Steenrod write the coordinate transformations $g_{ji}$, and which conditions does he ask of them? Compare them with @eq:vbd-cocycle. How does he build a bundle from given coordinate transformations? What is his characteristic map of a bundle over $S^n$, and how is it related to the clutching function of @def:vbd-clutching?
:::

::: exercise exr:vbd-milnorstasheff {level=4 source=milnorstasheff1974}
Read Sections 2 and 3 of Milnor and Stasheff's *Characteristic Classes* [@milnorstasheff1974]. Which examples of vector bundles do they give first? How do they prove that the canonical line bundle over $\mathbb{R}P^n$ is not trivial, and how does the proof compare with @prop:vbd-tautological-nontrivial? How do they define the Whitney sum through the Cartesian product and a pullback, and why does this agree with @def:vbd-whitney-sum?
:::

::: exercise exr:vbd-compute {level=2 compute=true}
The package `examples/G4/bundle` has `Transition`, `CocycleDefect`, `Mul`, `Winding`, `TS2Clutching` and `Rotation`.

1. Run `Winding(TS2Clutching(1), n)` for $n = 3, 4, 5, 8$ and $100$. Explain each output from the true step $4\pi/n$ of the angle. Why is $n = 4$ a borderline case?
2. Compute the winding number of the clutching function of @exr:vbd-clutching-ts2 with `Winding`, using `Mul`.
3. Write the loop $\theta \mapsto R_1(\theta) \, \operatorname{diag}(1, -1) \, R_1(\theta)^{-1}$. What does `Winding` return, and why?
:::

::: exercise exr:vbd-lean {level=2 lean=true}
In Mathlib, `Bundle.Trivial B F` is the product bundle $B \times F$, seen as a bundle over $B$ with the fibre $F$. The class `VectorBundle ℝ F E` says that a bundle `E` with fibres in the normed space $F$ is a topological vector bundle. Show that the product bundle is a vector bundle.

```lean
example (B F : Type*) [TopologicalSpace B] [NormedAddCommGroup F] [NormedSpace ℝ F] :
    VectorBundle ℝ F (Bundle.Trivial B F) := by
  sorry
```
:::

::: lean exr:vbd-lean
:::
