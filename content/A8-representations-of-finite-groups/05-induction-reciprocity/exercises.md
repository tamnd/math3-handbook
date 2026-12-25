---
title: Exercises
---

::: exercise exr:indr-c3-trivial {level=1}
Compute $\operatorname{Ind}_{C_3}^{S_3}1$ with the class formula, decompose it, and compare with @fig:indr-reciprocity.
:::

::: exercise exr:indr-regular {level=1}
Show that $\operatorname{Ind}_1^G 1$ is the regular character, and use reciprocity to show that each $\chi \in \operatorname{Irr}(G)$ appears in it $\chi(1)$ times.
:::

::: exercise exr:indr-s4-d4 {level=1}
Let $D_4 = \langle r, s \rangle \le S_4$ with $r = (1\ 2\ 3\ 4)$ and $s = (1\ 3)$. On its classes $1$, $r^2$, $\{r, r^3\}$, $\{(1\ 3), (2\ 4)\}$, $\{(1\ 2)(3\ 4), (1\ 4)(2\ 3)\}$, it has the characters $\lambda_1 = 1, 1, 1, -1, -1$, $\lambda_2 = 1, 1, -1, 1, -1$, $\lambda_3 = 1, 1, -1, -1, 1$ and $\rho = 2, -2, 0, 0, 0$, besides $1$. Restrict the five irreducible characters of $S_4$ to $D_4$, and find the induced characters of the five characters of $D_4$.
:::

::: exercise exr:indr-gl2-lines {level=1}
Let $q = 2$. Show that $\mathrm{GL}_2(\mathbb{F}_2)$ acts faithfully on the $3$ lines of $\mathbb{F}_2^2$, so that it is $S_3$, and that $\pi - 1$ is the character of the plane.
:::

::: exercise exr:indr-transitivity-modules {level=2}
Let $K \le H \le G$ and let $W$ be a $\mathbb{C}[K]$-module. Construct an isomorphism $\mathbb{C}[G] \otimes_{\mathbb{C}[H]}(\mathbb{C}[H] \otimes_{\mathbb{C}[K]} W) \cong \mathbb{C}[G] \otimes_{\mathbb{C}[K]} W$ of $\mathbb{C}[G]$-modules.
:::

::: exercise exr:indr-push-pull-modules {level=2}
Let $W$ be a representation of $H$ and $V$ one of $G$. Show that $g \otimes (w \otimes v) \mapsto (g \otimes w) \otimes gv$ gives an isomorphism $\operatorname{Ind}(W \otimes \operatorname{Res}V) \cong \operatorname{Ind}W \otimes V$.
:::

::: exercise exr:indr-rank-reciprocity {level=2}
Let $G$ act transitively on $X$ and on $Y$, with the permutation characters $\pi_X$ and $\pi_Y$, and let $H$ be the stabilizer of a point of $X$. Show that $\langle \pi_X, \pi_Y \rangle$ is the number of orbits of $G$ on $X \times Y$, and also the number of orbits of $H$ on $Y$. Compute it for $S_4$ on the points and on the edges.
:::

::: exercise exr:indr-dihedral {level=2}
Let $n$ be even. Find the four linear characters of $D_n$, and show that $\operatorname{Ind}\lambda_k$ for $k = 1, \dots, n/2 - 1$ are distinct and irreducible. Show that these are all the irreducible characters of $D_n$.
:::

::: exercise exr:indr-affine-p {level=2}
Let $p$ be a prime, and let $F$ be the group of the maps $x \mapsto ax + b$ of $\mathbb{Z}/p$ with $a \ne 0$. Find its classes, and show that its irreducible characters are $p - 1$ linear characters and one character of degree $p - 1$, induced from the translations.
:::

::: exercise exr:indr-q8 {level=2}
Build the character table of $Q_8$. Find four linear characters from $Q_8/\{\pm 1\}$, and induce a faithful linear character of $\langle i \rangle$.
:::

::: exercise exr:indr-compute {level=2 compute=true}
Build $S_5$ as permutations of $\{1, \dots, 5\}$ and of its action on the $10$ pairs $\{i, j\}$. Use `induce.PermRank` to find the permutation character and the rank. Decompose it into $1$, the character $\chi_4 = \pi - 1$ of the points, and one more irreducible character $\chi_5$, and check that $\chi_5$ has norm $1$. Do the same for $A_5$ acting by conjugation on its $6$ subgroups of order $5$, and check that the rank is $2$.
:::

::: exercise exr:indr-lean-char-tensor {level=2 lean=true}
Mathlib writes the tensor product of representations $\rho$ and $\sigma$ as `ρ.tprod σ`. Show that its character is the product of the characters, which @prop:indr-push-pull uses, with `Representation.char_tensor`.

```lean
import Mathlib.RepresentationTheory.Character

example {k G V W : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [AddCommGroup W] [Module k W] [FiniteDimensional k V] [FiniteDimensional k W]
    (ρ : Representation k G V) (σ : Representation k G W) (g : G) :
    (ρ.tprod σ).character g = ρ.character g * σ.character g := by
  sorry
```
:::

::: lean exr:indr-lean-char-tensor
:::

::: exercise exr:indr-doubly-transitive-commutant {level=3}
Let $G$ act transitively on $X$ with rank $r$. Show that the matrices $T$ on $\mathbb{C}X$ that commute with $G$ are those with $T_{gx, gy} = T_{x, y}$, and that they form a space of dimension $r$. Deduce @prop:indr-rank from @prop:chor-hom-dim.
:::

::: exercise exr:indr-artin-span {level=3}
Show without Artin's theorem that the characters $\operatorname{Ind}_A^G\lambda$, for $A$ cyclic and $\lambda$ linear, span the class functions of $G$ over $\mathbb{C}$. Use reciprocity on a class function orthogonal to all of them.
:::

::: exercise exr:indr-function-character {level=3}
Compute the character of the function model $F$ of @prop:indr-function-model directly. Use the subspaces $F_i$ of functions supported on $Hg_i^{-1}$, and find the trace of $g$ on $F_i$ when $g$ maps $F_i$ to itself.
:::

::: exercise exr:indr-normal-restriction {level=3}
Let $H$ be normal in $G$ and $\psi \in \operatorname{Irr}(H)$. For $g \in G$ put $\psi^g(h) = \psi(g^{-1}hg)$. Show that $\operatorname{Res}\operatorname{Ind}\psi = \sum_i \psi^{g_i}$ over coset representatives, and that $\operatorname{Ind}\psi$ is irreducible exactly when $\psi^g \ne \psi$ for each $g \notin H$. Check this with $D_n$ and $F_{20}$.
:::

::: exercise exr:indr-brauer-reduction {level=4 source=brauer1947}
Let $V$ be the set of integer combinations of virtual characters $\operatorname{Ind}_E^G\varphi$, with $E$ elementary and $\varphi \in R(E)$.

1. Show that $V$ is an ideal of the ring $R(G)$.
2. Show that $|G| \cdot 1 \in V$.
3. Suppose that for each prime $p$ dividing $|G|$ there is an integer $m_p$ prime to $p$ with $m_p \cdot 1 \in V$. Show that $V = R(G)$.
4. Each irreducible character of an elementary group is induced from a linear character of a subgroup [@serre1977, Section 8.5]. Deduce @thm:indr-brauer from part 3.
:::

::: exercise exr:indr-frobenius-1898 {level=4 source=frobenius1898}
Frobenius defined $\operatorname{Ind}\psi$ by the formula of @def:indr-induced-character, with no module.

1. Show from reciprocity that $\operatorname{Ind}\psi$ is a character when $\psi$ is a character.
2. Show that $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = [G : H]$ for $\chi \in \operatorname{Irr}(G)$ exactly when $\chi$ is $0$ outside $H$.
3. Find such a $\chi$ for $A_4 \le S_4$.
:::
