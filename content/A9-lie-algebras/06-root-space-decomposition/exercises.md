---
title: Exercises
---

Unless an exercise says otherwise, $L$ is a semisimple Lie algebra over $\mathbb{C}$, $H$ is a maximal toral subalgebra, and $\Phi$ is the set of roots.

::: exercise exr:rtsp-sl3-roots {level=1}
Put $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = \varepsilon_2 - \varepsilon_3$ in $\mathfrak{sl}_3$. Write all six roots as combinations of $\alpha_1$ and $\alpha_2$, give a root vector for each, and find their values at $\operatorname{diag}(3, -1, -2)$.
:::

::: exercise exr:rtsp-toral-sl2 {level=1}
1. Show that the toral subalgebras of $\mathfrak{sl}_2(\mathbb{C})$ are $0$ and the lines $\mathbb{C}x$ with $x \neq 0$ semisimple.
2. Which of the lines of $e + h$, $e - f$ and $h + e - f$ are toral?
:::

::: exercise exr:rtsp-a2-strings {level=1}
Let $\alpha_1, \alpha_2$ be the roots of $\mathfrak{sl}_3$ from @exr:rtsp-sl3-roots. For each root $\alpha \neq \pm\alpha_2$ find the string of $\alpha_2$ along $\alpha$, and compare $r - q$ with $\alpha_2(h_\alpha)$.
:::

::: exercise exr:rtsp-tensor-dual {level=1}
Find the weights of the diagonal matrices of $\mathfrak{sl}_3$ on $\mathbb{C}^3 \otimes (\mathbb{C}^3)^*$, with their multiplicities. Compare them with the weights of the adjoint module.
:::

::: exercise exr:rtsp-toral-abelian {level=2}
Give a second proof of @prop:rtsp-toral-abelian. Let $x, y$ be in a toral subalgebra with $[x, y] = ay$ and $a \neq 0$. Apply @cor:nsol-triangular to the span of $\operatorname{ad} x$ and $\operatorname{ad} y$.
:::

::: exercise exr:rtsp-additive {level=2}
Give a second proof of $L_\alpha V_\mu \subseteq V_{\mu + \alpha}$. Show that $x \otimes v \mapsto xv$ is a homomorphism of $L$-modules $L \otimes V \to V$, and find the weight of $x \otimes v$.
:::

::: exercise exr:rtsp-orthogonality {level=2}
Give a second proof of part 1 of @prop:rtsp-orthogonality from the definition of $\kappa$ as a trace. How does $\operatorname{ad} x \operatorname{ad} y$ move the weight spaces of $L$?
:::

::: exercise exr:rtsp-sp4 {level=2}
Write the general element of $\mathfrak{sp}_4$ as a $4 \times 4$ matrix with ten parameters. Read off $H$, the eight roots and the root spaces without the use of @prop:rtsp-classical-roots.
:::

::: exercise exr:rtsp-sln-length {level=2}
For a root $\alpha$ of $\mathfrak{sl}_n$ count the roots $\gamma$ with $\langle\gamma, \alpha\rangle = 2, 1, 0, -1, -2$. Deduce $(\alpha, \alpha) = \tfrac1n$ from @eq:rtsp-length.
:::

::: exercise exr:rtsp-direct-sum {level=2}
Let $L = L_1 \oplus L_2$ with semisimple ideals $L_1$ and $L_2$, and let $H_i$ be a maximal toral subalgebra of $L_i$ with the set of roots $\Phi_i$. Show that $H = H_1 \oplus H_2$ is a maximal toral subalgebra of $L$. Find the roots of $L$, and show that roots from different summands are orthogonal.
:::

::: exercise exr:rtsp-compute {level=2 compute=true}
Use the Go functions `SP`, `SO` and `Roots` to print the roots of $\mathfrak{sp}_4$ and $\mathfrak{so}_5$ with the diagonals of their coroots. Compare the output with @eq:rtsp-classical-coroots.
:::

::: exercise exr:rtsp-lean {level=2 lean=true}
Prove in Lean that the root spaces of a Lie algebra with nondegenerate Killing form have dimension $1$. Use `LieAlgebra.IsKilling.finrank_rootSpace_eq_one`.

```lean
import Mathlib

open LieAlgebra LieModule

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L] [LieAlgebra.IsKilling K L]
    (H : LieSubalgebra K L) [H.IsCartanSubalgebra] [IsTriangularizable K H L]
    (α : Weight K H L) (hα : α.IsNonZero) :
    Module.finrank K (rootSpace H α) = 1 := by
  sorry
```
:::

::: exercise exr:rtsp-dim-one {level=3}
Give a second proof of @thm:rtsp-dim-one with traces. Consider the sum of $\mathbb{C}f_\alpha$, $H$ and all $L_{k\alpha}$ with $k \geq 1$, and compute the trace of $\operatorname{ad} h_\alpha$ on it in two ways.
:::

::: exercise exr:rtsp-string {level=3}
Give a second proof of @prop:rtsp-string that does not use @cor:sltw-count. For a run of integers $a \leq i \leq b$ such that all $\beta + i\alpha$ are roots and $\beta + (a - 1)\alpha$, $\beta + (b + 1)\alpha$ are not, compute the trace of $\operatorname{ad} h_\alpha$ on the sum of the $L_{\beta + i\alpha}$.
:::

::: exercise exr:rtsp-so-odd {level=3}
Let $V = \mathbb{C}^{2n+1}$ with the symmetric form $\beta$ of Section 6.9. For $v, w \in V$ let $\varphi(v \wedge w)$ be the operator $u \mapsto \beta(w, u)v - \beta(v, u)w$. Show that $\varphi$ is an isomorphism of $\mathfrak{so}_{2n+1}$-modules from $\Lambda^2V$ onto $\mathfrak{so}_{2n+1}$. Deduce the roots of $\mathfrak{so}_{2n+1}$ from the weights of $V$.
:::

::: exercise exr:rtsp-nilpotent-cartan {level=3}
1. Let $L$ be a nilpotent Lie algebra of finite dimension over $\mathbb{C}$, and let $K \neq L$ be a subalgebra. Show with @thm:nsol-engel-common that $N_L(K) \neq K$.
2. Deduce that $L$ is its only Cartan subalgebra. Check this on the Heisenberg algebra for $K = \mathbb{C}p$: which elements normalize $K$?
:::

::: exercise exr:rtsp-sln-conjugate {level=4 source=humphreys1972}
Let $n \geq 2$, and let $D$ be the space of diagonal matrices in $\mathfrak{sl}_n(\mathbb{C})$.

1. Let $T$ be a toral subalgebra of $\mathfrak{sl}_n$. Show that $gTg^{-1} \subseteq D$ for some $g \in \operatorname{SL}_n(\mathbb{C})$.
2. Deduce that every maximal toral subalgebra of $\mathfrak{sl}_n$ is $gDg^{-1}$ for some $g \in \operatorname{SL}_n(\mathbb{C})$.
3. Let $K$ be a Cartan subalgebra of $\mathfrak{sl}_n$. Show that $K$ contains $x_s$ and $x_n$ for each $x \in K$, and that the $x_s$ form a toral subalgebra $T$ with $[T, K] = 0$.
4. Show that $K = T$, and that $K$ is a maximal toral subalgebra. Consider the weight spaces of $T$ on $\mathbb{C}^n$, and use @exr:rtsp-nilpotent-cartan.
:::

::: exercise exr:rtsp-g2 {level=4 source=killing1888}
Killing studied the roots of the characteristic equation $\det(t - \operatorname{ad} x) = 0$. Let $\dim H = 2$, and let $\alpha, \beta \in \Phi$ with $\beta(h_\alpha) = -3$ and $\alpha(h_\beta) = -1$.

1. Show that the $12$ functions $\pm\alpha$, $\pm\beta$, $\pm(\alpha + \beta)$, $\pm(2\alpha + \beta)$, $\pm(3\alpha + \beta)$, $\pm(3\alpha + 2\beta)$ are roots.
2. Find the lengths and the angles of these vectors, and show that there are no other roots.
3. Let $h \in H$ with $a = \alpha(h)$ and $b = \beta(h)$. Write down the characteristic polynomial of $\operatorname{ad} h$, and find $\dim L$.
:::
