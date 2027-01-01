---
title: Exercises
---

::: exercise exr:clfm-graded-one {level=1}
Let $G$ be a finite group, let $n \geq 2$, and let $G$ act on $\mathbb{Z}/n$ with the trivial action. We identify $\mathbb{Z}/n \otimes \mathbb{Z}/n$ with $\mathbb{Z}/n$ by $x \otimes y \mapsto xy$. Let $a, b \in H^1(G, \mathbb{Z}/n)$.

1. Show that $a \cup b = -\,b \cup a$ in $H^2(G, \mathbb{Z}/n)$.
2. Show that $2(a \cup a) = 0$, and that $a \cup a = 0$ when $n$ is odd.
:::

::: exercise exr:clfm-zhat-rec {level=1}
Take the class formation $(\widehat{\mathbb{Z}}, \mathbb{Z})$ of @ex:clfm-zhat.

1. Use @ex:clfm-zhat-rec to compute $\operatorname{rec}_{K_{12}/K_2}(5)$ as an element of $2\widehat{\mathbb{Z}}/12\widehat{\mathbb{Z}}$.
2. Let $\chi$ be the character of $\operatorname{Gal}(K_{12}/K_2)$ with $\chi(F_{K_2}) = \frac16$. Compute the two sides of @eq:clfm-character-formula for $a = 5$ without the result of part 1.
3. Which $a \in C_{K_2}$ have $\operatorname{rec}_{K_{12}/K_2}(a) = 0$? Compare the answer with $N_{K_{12}/K_2}C_{K_{12}}$.
:::

::: exercise exr:clfm-cyclic-pairing {level=2}
Let $G$ be cyclic of order $n \geq 2$ with the generator $\sigma$, and let $G$ act on $A = B = \mathbb{Z}/n$ with the trivial action. We identify $A \otimes B$ with $\mathbb{Z}/n$ as in @exr:clfm-graded-one.

1. Show that $\widehat{H}^{-1}(G, B) = \mathbb{Z}/n$, $H^1(G, A) = \operatorname{Hom}(G, \mathbb{Z}/n)$ and $\widehat{H}^0(G, A \otimes B) = \mathbb{Z}/n$.
2. Use @eq:clfm-low to compute $[f] \cup [b] \in \widehat{H}^0(G, \mathbb{Z}/n)$ for a homomorphism $f\colon G \to \mathbb{Z}/n$ and $b \in \mathbb{Z}/n$.
3. For which $n$ is the pairing $H^1(G, A) \times \widehat{H}^{-1}(G, B) \to \widehat{H}^0(G, \mathbb{Z}/n)$ zero? For which $n$ does it identify each group with the dual of the other?
:::

::: exercise exr:clfm-cor-res {level=2}
Let $K \subseteq K' \subseteq L$ be fields of a class formation with $L/K$ normal.

1. Check that $\operatorname{cor}(\operatorname{res} u_{L/K}) = [K' : K]u_{L/K}$ in two ways: with @prop:tcoh-cor-res, and with parts 1 and 3 of @prop:clfm-fundamental-class.
2. Show that $\operatorname{res}\colon H^2(L/K) \to H^2(L/K')$ is surjective, and find its kernel.
3. Show that $\operatorname{cor}\colon H^2(L/K') \to H^2(L/K)$ is injective, and find its image.
:::

::: exercise exr:clfm-transfer-extreme {level=2}
This exercise looks at part 3 of @thm:clfm-functorial in two extreme cases. Let $L/K$ be a normal layer of a class formation with $\Gamma = \operatorname{Gal}(L/K)$.

1. Let $K' = L$, so that the subgroup is $H = 1$. What do parts 2 and 3 of @thm:clfm-functorial say? Check each statement directly from @thm:clfm-reciprocity.
2. Let $\Gamma \cong S_3$, and let $K'$ be the field with $\operatorname{Gal}(L/K') = A_3$. Show that $\operatorname{Ver}\colon \Gamma^{\mathrm{ab}} \to A_3$ is trivial, and deduce that $C_K \subseteq N_{L/K'}C_L$.
:::

::: exercise exr:clfm-s3 {level=2}
Let $L/K$ be a normal layer of a class formation with $\operatorname{Gal}(L/K) \cong S_3$. Let $E$ be the field with $\operatorname{Gal}(L/E) = A_3$, and let $K''$ be a field with $[L : K''] = 2$.

1. Show that $E$ is the largest abelian subextension of $L/K$, and that $[C_K : N_{L/K}C_L] = 2$.
2. Show that $N_{K''/K}C_{K''} = C_K$, although $[K'' : K] = 3$.
3. Explain why part 2 does not contradict @thm:clfm-norm-limitation.
:::

::: exercise exr:clfm-splitting-c2 {level=2}
Let $G = \{1, \tau\}$, let $C = \mathbb{Z}$ with the trivial action, and let $u = \delta\chi_\tau$ with $\chi_\tau(\tau) = \frac12$.

1. Show that $\varphi(\tau, \tau) = 1$ and $\varphi = 0$ at the other three pairs gives a cocycle for $u$ of the form that @def:clfm-splitting-module uses.
2. Write down the action of $\tau$ on $C(u) = \mathbb{Z} \oplus \mathbb{Z}x_\tau$.
3. Show that $x_\tau$ and $1 - x_\tau$ form a basis of $C(u)$ that $\tau$ exchanges. Conclude that $C(u) \cong \mathbb{Z}[G]$, and that $\widehat{H}^q(G, C(u)) = 0$ for all $q$.
:::

::: exercise exr:clfm-tate-sylow {level=3}
Let $G$ be a finite group, let $C$ be a $G$-module, and let $u \in H^2(G, C)$. Suppose that the two hypotheses of @thm:clfm-tate hold for each subgroup $H$ of $G$ whose order is a power of a prime. Show that the conclusion of @thm:clfm-tate still holds for $G$.
:::

::: exercise exr:clfm-qz {level=3}
Let $G = \widehat{\mathbb{Z}}$, and let $C = \mathbb{Q}/\mathbb{Z}$ with the trivial action. Let $K_m \subseteq K_n$ be fields as in @ex:clfm-zhat, and let $\Gamma = \operatorname{Gal}(K_n/K_m)$ with $k = n/m > 1$.

1. Use the sequence $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ to show that $\widehat{H}^q(\Gamma, \mathbb{Q}/\mathbb{Z}) \cong \widehat{H}^{q+1}(\Gamma, \mathbb{Z})$ for all $q$.
2. Find $H^1(\Gamma, \mathbb{Q}/\mathbb{Z})$ and $H^2(\Gamma, \mathbb{Q}/\mathbb{Z})$. Which axioms of @def:clfm-formation fail?
3. Explain the failure in one sentence: what happens to the degrees?
:::

::: exercise exr:clfm-cup-unique {level=3}
This exercise shows what the uniqueness in @thm:clfm-cup gives.

1. Let $c$ be an integer. Show that the maps $(a, b) \mapsto c\,(a \cup b)$ have properties 1 and 3 of @thm:clfm-cup. Which value of $c$ does property 2 force?
2. Define $a \cup' b = (-1)^{pq}\, t_*(b \cup a)$ for $a \in \widehat{H}^p(G, A)$ and $b \in \widehat{H}^q(G, B)$, with $t$ as in part 2 of @prop:clfm-cup-rules. Use only the properties of $\cup$ to show that $\cup'$ has properties 1, 2 and 3 of @thm:clfm-cup.
3. Deduce part 2 of @prop:clfm-cup-rules from the uniqueness.
:::

::: exercise exr:clfm-zp {level=3}
Let $p$ be a prime, let $G = \mathbb{Z}_p$, and let $C = \mathbb{Z}$ with the trivial action.

1. Show that the open subgroups of $\mathbb{Z}_p$ are the groups $p^k\mathbb{Z}_p$ with $k \geq 0$. Write $K_{p^k}$ for the field with $G_{K_{p^k}} = p^k\mathbb{Z}_p$.
2. Show that $(G, C)$ is a class formation, with $\operatorname{inv}(\delta\chi) = \chi(F)$ for $F = p^j + p^l\mathbb{Z}_p$ in $\operatorname{Gal}(K_{p^l}/K_{p^j})$.
3. Find the reciprocity maps and the norm groups of the layers over $K_1$.
4. Let $\ell \neq p$ be a prime. Show that $\ell\mathbb{Z}$ is a subgroup of finite index of $C_{K_1}$ that is not a norm group.
:::

::: exercise exr:clfm-weil {level=3}
Let $L/K$ be a normal layer of a class formation, let $\Gamma = \operatorname{Gal}(L/K)$, and let $\varphi$ be a cocycle for $u_{L/K}$ with $\varphi(1, \sigma) = \varphi(\sigma, 1) = 0$. On the set $W = C_L \times \Gamma$ put
$$ (a, \sigma)(b, \tau) = \big(a + \sigma b + \varphi(\sigma, \tau), \sigma\tau\big) . $$

1. Show that $W$ is a group with the neutral element $(0, 1)$. Show that $a \mapsto (a, 1)$ embeds $C_L$ as a normal subgroup with the quotient $\Gamma$.
2. Show that conjugation by $(0, \sigma)$ acts on $C_L$ as $\sigma$.
3. Take $(\widehat{\mathbb{Z}}, \mathbb{Z})$, the layer $K_n/K_1$, and the cocycle $\varphi(\sigma^k, \sigma^l) = 1$ for $k + l \geq n$ and $0$ else, where $\sigma = F_{K_1}$ and $0 \leq k, l < n$. Show that $(a, \sigma^k) \mapsto na + k$ is an isomorphism $W \to \mathbb{Z}$.
:::

::: exercise exr:clfm-periodic {level=4 source=hambleton2014}
Let $G$ be a finite group. We say that $G$ has *periodic cohomology* when there are $n \neq 0$ and $g \in \widehat{H}^n(G, \mathbb{Z})$ such that $a \mapsto g \cup a$ is an isomorphism $\widehat{H}^k(G, A) \to \widehat{H}^{k+n}(G, A)$ for all $k$ and all $G$-modules $A$.

1. Show that each subgroup of a group with periodic cohomology has periodic cohomology.
2. Use the fact that each element of $H^q(C_p \times C_p, \mathbb{Z})$ with $q \geq 1$ has order $1$ or $p$. Show that $C_p \times C_p$ does not have periodic cohomology. Conclude that each subgroup of order $p^2$ of a group with periodic cohomology is cyclic.
3. Suppose that there is an exact sequence $0 \to \mathbb{Z} \to F_{n-1} \to \dots \to F_0 \to \mathbb{Z} \to 0$ of $G$-modules, with each $F_i$ free over $\mathbb{Z}[G]$. Show that $\widehat{H}^k(G, A) \cong \widehat{H}^{k+n}(G, A)$ for all $k$ and $A$. Let $n \geq 2$, and let $G$ act freely and cellularly on a finite complex of dimension $n - 1$ with the homotopy type of $S^{n-1}$, with the trivial action on $H_{n-1}$. Then the cellular chains give such a sequence.
4. The group $S_3$ has periodic cohomology. Read in the source which theorem says that $S_3$ does not act freely by homeomorphisms on a sphere.
:::

::: exercise exr:clfm-compute-c6 {level=2 compute=true}
Let $G$ be cyclic of order $n$ with the generator $\sigma$, and let $x_a \in H^1(G, \mathbb{Z}/n)$ be the homomorphism with $x_a(\sigma) = a$. Compute the class of $\bar\sigma \cup (x_a \cup x_b)$ in $\widehat{H}^0(G, \mathbb{Z}/n) = \mathbb{Z}/n$ for all $a, b$ and for $n = 5$ and $n = 6$. Use the package `examples/T6/cup` or your own program. Explain the two tables with @exr:clfm-graded-one.
:::

::: exercise exr:clfm-lean-zmod {level=2 lean=true}
Take the layer $K_n/K_1$ of the class formation $(\widehat{\mathbb{Z}}, \mathbb{Z})$, with $n \geq 1$. Here $C^G = \mathbb{Z}$, $N_GC = n\mathbb{Z}$ and $G^{\mathrm{ab}} = G \cong \mathbb{Z}/n$. So @cor:clfm-tate-ab says that $C^G/N_GC \cong \mathbb{Z}/n$. In Lean, show that the map $\mathbb{Z} \to$ `ZMod n` is surjective with the kernel $n\mathbb{Z}$.

```lean
import Mathlib

example (n : ℕ) :
    (Int.castAddHom (ZMod n)).ker = AddSubgroup.zmultiples (n : ℤ) ∧
      Function.Surjective (Int.castAddHom (ZMod n)) := by
  sorry
```
:::

## Talk about it

- In @ex:clfm-zhat the Frobenius gives every invariant. Which object plays the part of the Frobenius in an arbitrary class formation, and where do the axioms use it?
- Tate's theorem needs its hypotheses for all subgroups. Find the place in the proof where a proper subgroup enters. Could the proof work with the hypotheses for $G$ only?
- *Teach it.* Explain in five minutes why the norm group of a layer sees only its largest abelian subextension. Use the index count and one example with $S_3$.
