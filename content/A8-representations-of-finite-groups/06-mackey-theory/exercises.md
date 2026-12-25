---
title: Exercises
---

::: exercise exr:mck-s3-double-cosets {level=1}
Let $H = K = \{1, (1\ 2)\}$ in $S_3$. List the double cosets $HgK$, and check their sizes with @prop:mck-double-coset-size.
:::

::: exercise exr:mck-a4-inertia {level=1}
Let $\mu$ be a linear character of $V_4 \le A_4$ other than $1$. Find $I_{A_4}(\mu)$, and deduce that $\operatorname{Ind}_{V_4}^{A_4}\mu$ is irreducible of degree $3$.
:::

::: exercise exr:mck-gl2-order {level=1}
Show that $\mathrm{GL}_2$ over the field with $3$ elements has order $48$. Find $|B|$, the number of lines, and the number of irreducible characters of each degree.
:::

::: exercise exr:mck-s4-s3 {level=1}
Let $S_3 \le S_4$ fix the point $4$. Find the double cosets $S_3 \backslash S_4 / S_3$, and use @thm:mck-formula to compute $\operatorname{Res}_{S_3}\operatorname{Ind}_{S_3}^{S_4}1$. Compare with the action on $\{1, 2, 3, 4\}$.
:::

::: exercise exr:mck-size-fibers {level=2}
Prove @prop:mck-double-coset-size in another way. Show that each fiber of the map $H \times K \to HgK$, $(h, k) \mapsto hgk$, has $|H \cap gKg^{-1}|$ elements.
:::

::: exercise exr:mck-normal-norm {level=2}
Prove @prop:mck-normal-criterion without @thm:mck-criterion. Use reciprocity and $\operatorname{Res}_H\operatorname{Ind}_H\psi = \sum_{sH}{}^s\psi$ to show that $\langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle = [I_G(\psi) : H]$ for $\psi$ irreducible.
:::

::: exercise exr:mck-rank-pairs {level=2}
Show that the rank of $G$ on $G/H$ is $|H \backslash G / H|$. Use this to find the rank of $S_n$ on the $2$-element subsets of $\{1, \dots, n\}$ for $n \ge 4$.
:::

::: exercise exr:mck-affine-seven {level=2}
Write the character table of $\operatorname{Aff}(\mathbb{Z}/7)$. Give its $7$ classes with their sizes, and check the orthogonality of the rows.
:::

::: exercise exr:mck-steinberg-norm {level=2}
Show that $\langle \mathrm{St}, \mathrm{St} \rangle = 1$ directly from the values in @prop:mck-steinberg and the class sizes in Section 6.6.
:::

::: exercise exr:mck-index-two-induction {level=2}
Let $N$ have index $2$ in $G$, with $\varepsilon$ as in @cor:mck-index-two, and let $\psi \in \operatorname{Irr}(N)$ with ${}^s\psi = \psi$ for all $s$. Show that $\operatorname{Ind}_N^G\psi = \chi + \chi\varepsilon$ with $\chi \ne \chi\varepsilon$ and $\operatorname{Res}_N\chi = \psi$.
:::

::: exercise exr:mck-compute {level=2 compute=true}
Run `mackey.Principal` for $q = 3, 5, 7$. Print the degrees, and check that the sums of their squares are $48$, $480$ and $2016$. Check the number of cuspidal characters against @thm:mck-gl2-degrees.
:::

::: exercise exr:mck-lean-double-coset {level=2 lean=true}
Mathlib writes the double coset $HaK$ as `DoubleCoset.doubleCoset a H K`. Show that $a$ lies in its own double coset.

```lean
import Mathlib.GroupTheory.DoubleCoset

example {G : Type*} [Group G] (H K : Subgroup G) (a : G) :
    a ∈ DoubleCoset.doubleCoset a (H : Set G) K := by
  sorry
```
:::

::: lean exr:mck-lean-double-coset
:::

::: exercise exr:mck-intertwining-direct {level=3}
Prove @cor:mck-intertwining directly from @def:indr-induced-character, summing over $G$ and then over double cosets $KsH$. Then deduce @thm:mck-formula from it with reciprocity.
:::

::: exercise exr:mck-clifford-module {level=3}
Let $V$ be an irreducible representation of $G$, $N$ normal, and $W \subseteq V$ an irreducible $N$-subspace. Show that $gW$ is $N$-stable and isomorphic to ${}^gW$, that $V = \sum_g gW$, and that $G$ permutes the isotypic parts of $\operatorname{Res}_N V$ transitively.
:::

::: exercise exr:mck-little-group-count {level=3}
In @thm:mck-little-group, prove parts 2 and 3 without Clifford's theorem. Compute $\langle \theta_{i, \rho}, \theta_{j, \rho'} \rangle$ with reciprocity and @thm:mck-formula, and then use the degree count after the proof.
:::

::: exercise exr:mck-borel {level=3}
Use @thm:mck-little-group to find the irreducible characters of $B = U \rtimes T$ in $\mathrm{GL}_2(F)$. Deduce that each cuspidal character of $\mathrm{GL}_2(F)$ restricts irreducibly to $B$.
:::

::: exercise exr:mck-cuspidal-values {level=4 source=fultonharris1991}
Let $\varphi$ be a linear character of $E^{\times}$ with $\varphi^q \ne \varphi$. Let $\chi_{\varphi}$ be $(q - 1)\varphi(a)$ at $aI$, $-\varphi(a)$ at $J(a)$, $0$ at split classes, and $-(\varphi(\zeta) + \varphi(\zeta^q))$ at elliptic $\zeta$. Show that $\langle \chi_{\varphi}, \chi_{\varphi} \rangle = 1$, that $\chi_{\varphi}$ is orthogonal to the characters on the list 1 to 3 of @thm:mck-gl2-degrees, and that $\chi_{\varphi} \perp \chi_{\varphi'}$ for $\varphi' \notin \{\varphi, \varphi^q\}$.
:::

::: exercise exr:mck-tensor {level=4 source=curtisreiner1962}
Prove Mackey's tensor product theorem: $\operatorname{Ind}_H^G\psi \cdot \operatorname{Ind}_K^G\varphi = \sum_{s \in S}\operatorname{Ind}_{K_s}^G(\operatorname{Res}_{K_s}{}^s\psi \cdot \operatorname{Res}_{K_s}\varphi)$. Apply it to $\psi = \varphi = 1$, and interpret it with the action on $G/H \times G/K$.
:::
