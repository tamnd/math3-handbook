---
title: Exercises
---

::: exercise exr:chor-regular-character {level=1}
Let $\chi_{\mathrm{reg}}$ be the character of the regular representation of $G$.

1. Use the matrices of @alg:rgal-regular to show that $\chi_{\mathrm{reg}}(1) = |G|$ and $\chi_{\mathrm{reg}}(g) = 0$ for $g \ne 1$.
2. For $S_3$, compute $\langle \chi_{\mathrm{reg}}, \chi \rangle$ for the three irreducible characters, and check the result at each class.
3. Show that $\langle \chi_{\mathrm{reg}}, \chi_{\mathrm{reg}} \rangle = |G|$.
:::

::: exercise exr:chor-s3-permutation {level=1}
Let $\pi$ be the character of $S_3$ on $\{1, 2, 3\}$. Show that $\langle \pi, \pi \rangle = 2$ and $\langle \pi, 1 \rangle = 1$, and deduce that $\pi - 1$ is the character of the plane.
:::

::: exercise exr:chor-s4-exterior {level=1}
Let $V$ be the standard representation of $S_4$.

1. Use the eigenvalues of @fig:chor-eigenvalues to compute $\sum_{i<j}\lambda_i\lambda_j$ at each class.
2. Check the result with @prop:chor-sym-alt.
3. Show that $\Lambda^2 V$ is irreducible, and that its character is $\chi_3'$.
:::

::: exercise exr:chor-c4-table {level=1}
Let $C_4 = \langle g \rangle$, and let $\chi_k(g^j) = i^{kj}$ for $k = 0, 1, 2, 3$.

1. Show that the $\chi_k$ are orthonormal.
2. The rotation of the plane through a right angle gives a representation of $C_4$. Find its character and write it as a sum of the $\chi_k$.
:::

::: exercise exr:chor-basic-proof {level=2}
This exercise proves parts 2 and 3 of @prop:chor-basic with an inner product.

1. Let $(u, v)$ be a Hermitian inner product on $V$. Show that $\langle u, v \rangle_G = \sum_g (\rho(g)u, \rho(g)v)$ is a Hermitian inner product with $\langle \rho(h)u, \rho(h)v \rangle_G = \langle u, v \rangle_G$.
2. Deduce that in a basis that is orthonormal for $\langle \cdot, \cdot \rangle_G$, each $\rho(g)$ is a unitary matrix.
3. Deduce that $\rho(g)$ is diagonalizable with eigenvalues of absolute value $1$, and that $\chi(g^{-1}) = \overline{\chi(g)}$.
:::

::: exercise exr:chor-sym-alt-proof {level=2}
Prove @prop:chor-sym-alt without eigenvectors. Let $T$ be the swap on $\mathbb{C}^n \otimes \mathbb{C}^n$, and let $A$ be an $n \times n$ matrix.

1. Show that $\operatorname{tr}((A \otimes A)T) = \operatorname{tr}(A^2)$.
2. Show that $\frac{1}{2}(1 + T)$ is the projection onto $\mathrm{Sym}$ along $\mathrm{Alt}$, and that it commutes with $A \otimes A$.
3. Deduce the trace of $A \otimes A$ on $\mathrm{Sym}$ and on $\mathrm{Alt}$, and so the proposition.
:::

::: exercise exr:chor-kernel {level=2}
Let $\rho$ have the character $\chi$.

1. Show that $\chi(g) = \chi(1)$ exactly when $\rho(g) = I$.
2. Deduce that $\ker\rho = \{g : \chi(g) = \chi(1)\}$, so that the character finds the kernel.
3. Find the kernels of the five irreducible characters of $S_4$.
:::

::: exercise exr:chor-sum-squares-proof {level=2}
1. Prove @cor:chor-sum-squares from @thm:chor-basis: count a basis of $\mathcal{C}(G)$, and expand $\chi_{\mathrm{reg}}$ in the basis $\operatorname{Irr}(G)$.
2. The groups $D_4$ and $Q_8$ have order $8$ and $5$ classes. Find the degrees of their irreducible characters.
:::

::: exercise exr:chor-dihedral-count {level=2}
Let $D_n = \langle r, s \rangle$ have order $2n$, with $r^n = s^2 = 1$ and $srs^{-1} = r^{-1}$, for $n \ge 3$.

1. Find the classes of $D_n$, and show that there are $(n + 3)/2$ of them for odd $n$ and $(n + 6)/2$ for even $n$.
2. Let $\rho_k$ send $r$ to the rotation through $2\pi k/n$ and $s$ to a reflection. Show that the $\rho_k$ with $0 < k < n/2$ are irreducible and pairwise not equivalent.
3. Use @cor:chor-sum-squares to find the number of linear characters and the degrees of all irreducible characters of $D_n$.
:::

::: exercise exr:chor-s3-class-sums {level=2}
In $\mathbb{C}[S_3]$ let $z_1 = 1$, $z_2$ the sum of the three reflections, and $z_3 = r + r^2$.

1. Show that $z_2^2 = 3z_1 + 3z_3$, $z_2z_3 = 2z_2$ and $z_3^2 = 2z_1 + z_3$.
2. Check that the three central characters of Section 3.6 respect these products.
3. Write the three central idempotents in terms of $z_1, z_2, z_3$, and check $e_\chi^2 = e_\chi$ for the plane with part 1.
:::

::: exercise exr:chor-cube-compute {level=2 compute=true}
Build the $24$ rotations of the cube as in @exr:rgal-cube-diagonals, as permutations of the $26$ nonzero vectors of $\{-1, 0, 1\}^3$. The $6$ vectors with one nonzero entry are the face centers, the $12$ with two are the edge midpoints, and the $8$ with three are the vertices. Use the action on the diagonals to match each rotation with its class in $S_4$. Then compute the permutation characters on the faces, the edges and the vertices, and decompose them with @alg:chor-decompose.
:::

::: exercise exr:chor-lean-char-one {level=2 lean=true}
Mathlib defines the character of a representation $\rho$ of finite dimension as `ρ.character`, the function $g \mapsto \operatorname{tr}\rho(g)$. Prove the first claim of @prop:chor-basic, $\chi(1) = \dim V$, with `Representation.char_one`, or by unfolding the definition.

```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) :
    ρ.character 1 = Module.finrank k V := by
  sorry
```
:::

::: lean exr:chor-lean-char-one
:::

::: exercise exr:chor-orthogonality-proof {level=3}
Prove @thm:chor-orthogonality through invariants.

1. For a representation $U$, show that $p = \frac{1}{|G|}\sum_g \rho_U(g)$ is a projection onto $U^G$, so that $\dim U^G = \frac{1}{|G|}\sum_g \chi_U(g)$.
2. Deduce that $\dim \operatorname{Hom}_G(V, W) = \langle \chi_W, \chi_V \rangle$.
3. Use Schur's lemma to find $\dim \operatorname{Hom}_G(V, W)$ for irreducible $V$ and $W$, and conclude.
:::

::: exercise exr:chor-idempotents-proof {level=3}
Prove parts 1 and 3 of @thm:chor-central-idempotents by computing in $\mathbb{C}[G]$.

1. Use the relations between matrix entries in the proof of @thm:chor-orthogonality to show, for $\chi, \psi \in \operatorname{Irr}(G)$ and $g \in G$,
$$ \frac{1}{|G|}\sum_{h \in G}\chi(h)\psi(h^{-1}g) = \begin{cases} \chi(g)/\chi(1) & \text{if } \psi = \chi, \\ 0 & \text{otherwise.} \end{cases} $$
2. Deduce that $e_\chi e_\psi = 0$ for $\psi \ne \chi$ and $e_\chi^2 = e_\chi$.
3. Use @cor:chor-regular to show that $\sum_\chi e_\chi = 1$.
4. Show that $e_\chi$ is central.
:::

::: exercise exr:chor-fourier-proof {level=3}
1. Let $f$ be a class function and $\rho$ irreducible with the character $\chi$. Show that $\hat{f}(\rho)$ is the scalar $\frac{|G|}{\chi(1)}\langle f, \overline{\chi} \rangle$.
2. Deduce that for class functions the inversion formula of @thm:chor-fourier-inversion is $f = \sum_{\chi}\langle f, \chi \rangle\chi$.
3. Check the Plancherel formula for the function on $S_3$ that is $1$ on the reflections and $0$ elsewhere.
:::

::: exercise exr:chor-virtual-proof {level=3}
1. Show that a class function $\theta$ lies in $R(G)$ exactly when $\langle \theta, \chi \rangle \in \mathbb{Z}$ for all $\chi \in \operatorname{Irr}(G)$.
2. Let $\theta \in R(G)$ with $\langle \theta, \theta \rangle = 2$. Show that $\theta = \pm\chi \pm \psi$ for two distinct irreducible characters.
3. For $S_4$, show that $\theta = \chi_3^2 - 1 - \chi_2 - \chi_3$ is an irreducible character, using only @prop:chor-virtual-irreducible and the values of $\chi_2$ and $\chi_3$.
:::

::: exercise exr:chor-group-determinant {level=4 source=frobenius1896b}
Take a variable $x_g$ for each $g \in G$. The group determinant is $\Theta(G) = \det(x_{gh^{-1}})_{g, h \in G}$.

1. Show that the matrix $(x_{gh^{-1}})$ is $\sum_g x_g\rho_{\mathrm{reg}}(g)$.
2. Use @cor:chor-regular to show that $\Theta(G) = \prod_\rho \det\bigl(\sum_g x_g\rho(g)\bigr)^{d_\rho}$, with one $\rho$ from each class of irreducible representations.
3. Deduce Dedekind's result: for abelian $G$, $\Theta(G)$ is the product of the linear forms $\sum_g \lambda(g)x_g$ over the linear characters $\lambda$.
4. For $S_3$, find the factors of $\Theta(S_3)$ and their degrees. Show that the factor of degree $2$ becomes $(x_1 + \omega x_r + \omega^2 x_{r^2})(x_1 + \omega^2 x_r + \omega x_{r^2})$ when $x_g = 0$ for every reflection $g$.
:::

::: exercise exr:chor-basis-fourier {level=4 source=serre1977}
Prove @thm:chor-basis without A6.

1. Let $\varphi \in \mathcal{C}(G)$ and let $\rho$ be irreducible of degree $n$ with the character $\chi$. Show that $\rho_\varphi = \sum_g \overline{\varphi(g)}\rho(g)$ is the scalar $\frac{|G|}{n}\langle \chi, \varphi \rangle$.
2. Suppose that $\varphi$ is orthogonal to every irreducible character. Show that $\sum_g \overline{\varphi(g)}\sigma(g) = 0$ for every representation $\sigma$.
3. Apply part 2 to the regular representation and the vector $1 \in \mathbb{C}[G]$, and conclude that $\operatorname{Irr}(G)$ spans $\mathcal{C}(G)$.
:::
