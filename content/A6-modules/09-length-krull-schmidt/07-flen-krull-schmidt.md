---
title: The Krull-Schmidt theorem
---

## The theorem

A module of finite length splits into indecomposable modules: if $M$ is not indecomposable, then $M = N \oplus K$ with $N, K \neq 0$, and both have smaller length by @cor:flen-length-rules. The question is whether the pieces are unique. As submodules they are not: $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ is the sum of two of its three lines in three ways. But the pieces are unique up to isomorphism. This is the **Krull-Schmidt theorem**.

::: theorem thm:flen-krull-schmidt (Krull-Schmidt) {lean="none: the Krull-Schmidt theorem is not in Mathlib"}
Let $M$ have finite length.

1. $M$ is a direct sum $M_1 \oplus \dots \oplus M_m$ of indecomposable modules, with $m \geq 0$.
2. If also $M = N_1 \oplus \dots \oplus N_n$ with indecomposable $N_j$, then $m = n$, and after a change of the order of the $N_j$, $M_i \cong N_i$ for each $i$.
:::

The proof exchanges one summand at a time (@fig:flen-exchange).

::: lemma lem:flen-exchange (The exchange lemma) {lean="none: the exchange lemma needs a long induction on the summands with local endomorphism rings, which is not in Lean yet"}
Let $M = M_1 \oplus M' = N_1 \oplus \dots \oplus N_n$, where $\operatorname{End}_R(M_1)$ is local and each $N_j$ is indecomposable. Then there is a $j$ with $M_1 \cong N_j$ and $M = N_j \oplus M'$.
:::

::: proof
Let $\pi : M \to M_1$ be the projection along $M'$, and $q_j : M \to N_j$ the projection along the other $N_i$. For $x \in M_1$, $x = \pi(x) = \sum_j \pi q_j(x)$. So the identity of $M_1$ is the sum of the maps $\pi q_j|_{M_1}$, which are endomorphisms of $M_1$. In a local ring a sum of non-units is a non-unit, so some $\alpha = \pi q_j |_{M_1}$ is an automorphism of $M_1$.

Let $\varphi = q_j|_{M_1} : M_1 \to N_j$ and $\psi = \pi|_{N_j} : N_j \to M_1$, so $\psi\varphi = \alpha$. Then $e = \varphi\alpha^{-1}\psi$ is an idempotent of $\operatorname{End}_R(N_j)$, since $e^2 = \varphi\alpha^{-1}(\psi\varphi)\alpha^{-1}\psi = e$. Also $e\varphi = \varphi \neq 0$, since $\alpha$ is injective and $M_1 \neq 0$. As $N_j$ is indecomposable, $e = 1$. So $\psi$ is injective, and it is onto since $\psi(\varphi\alpha^{-1}) = 1$. So $\psi : N_j \to M_1$ is an isomorphism.

If $y \in N_j \cap M'$, then $\psi(y) = \pi(y) = 0$, so $y = 0$. If $x \in M_1$, then $x = \psi(y) = \pi(y)$ for some $y \in N_j$, and $x = y - (y - \pi(y))$ with $y - \pi(y) \in M'$. So $N_j + M'$ contains $M_1 + M' = M$, and $M = N_j \oplus M'$.
:::

::: figure fig:flen-exchange {fig=a6-flen-exchange width=0.9}
The exchange step. Top: $M = M_1 \oplus M'$. Bottom: $M = N_1 \oplus N_2 \oplus N_3$. The maps $\varphi = q_j|_{M_1}$ and $\psi = \pi|_{N_j}$ are inverse isomorphisms up to the automorphism $\alpha = \psi\varphi$, here for $j = 2$. Then $N_2$ takes the place of $M_1$: $M = N_2 \oplus M'$.
:::

::: proof (Proof of @thm:flen-krull-schmidt)
Part 1 is the argument at the start of the section, by induction on $\ell(M)$. For part 2 we use induction on $m$. If $m = 0$, then $M = 0$, so $n = 0$. Let $m \geq 1$, and put $M' = M_2 \oplus \dots \oplus M_m$. The module $M_1$ has finite length, so $\operatorname{End}_R(M_1)$ is local by @thm:flen-local-endomorphisms. By @lem:flen-exchange there is a $j$ with $M_1 \cong N_j$ and $M = N_j \oplus M'$. Renumber the $N_i$ so that $j = 1$. Then
$$ M' \cong M/N_1 \cong N_2 \oplus \dots \oplus N_n . $$
Let $\theta$ be such an isomorphism. Then $M' = M_2 \oplus \dots \oplus M_m = \theta(N_2) \oplus \dots \oplus \theta(N_n)$, two decompositions into indecomposable modules. By induction, $m - 1 = n - 1$, and after a change of order $M_i \cong \theta(N_i) \cong N_i$ for $i \geq 2$.
:::

The proof of part 2 uses only that each $\operatorname{End}_R(M_i)$ is local. Azumaya proved the theorem in this form, also for infinite direct sums [@azumaya1950].

::: example ex:flen-t2-columns (The columns of $T_2(k)$)
Let $R = T_2(k)$, the upper triangular $2 \times 2$ matrices over a field $k$. Left multiplication acts on each column by itself. So $R = C_1 \oplus C_2$ as a left module, with $C_1 = kE_{11}$ and $C_2 = kE_{12} + kE_{22}$.

$C_1$ has dimension $1$, so it is simple. In $C_2$, the product of $\begin{bmatrix} p & q \\ 0 & r \end{bmatrix}$ and $bE_{12} + dE_{22}$ is $(pb + qd)E_{12} + rdE_{22}$. A line $k(bE_{12} + dE_{22})$ is a submodule only when $d = 0$, since $E_{12}$ maps $E_{22}$ to $E_{12}$. So $kE_{12}$ is the only simple submodule of $C_2$. If $C_2 = N \oplus K$ with $N, K \neq 0$, then $N$ and $K$ have finite length, so each contains a simple submodule, and these two are different. So $C_2$ is indecomposable, but not simple.

The series $R \supset C_2 \supset kE_{12} \supset 0$ gives $\ell(R) = 3$. On $kE_{12}$ and on $C_1$ the matrix acts through $p$, and on $C_2/kE_{12}$ it acts through $r$. These two simple modules are not isomorphic, since $E_{11}$ acts on them as $1$ and as $0$. By @thm:flen-krull-schmidt, each split of $R$ into two indecomposable left ideals has one summand isomorphic to $C_1$ and one isomorphic to $C_2$. For example $R = k(E_{11} + E_{12}) \oplus C_2$ is another such split.
:::

## Modules over a principal ideal domain

::: proposition prop:flen-kx-indecomposable (Indecomposable modules over a principal ideal domain) {lean="none: the proof needs the primary decomposition with uniqueness for modules of finite length over a principal ideal domain, which is not in Lean yet"}
Let $R$ be a principal ideal domain that is not a field. A module $M$ of finite length is indecomposable exactly when $M \cong R/(p^e)$ for a prime $p$ and an $e \geq 1$.
:::

::: proof
The submodules of $R/(p^e)$ are the $(p^i)/(p^e)$ for $0 \leq i \leq e$, by the correspondence, since the ideals that contain $p^e$ are the $(p^i)$. They form a chain, so two nonzero submodules meet in a nonzero submodule, and $R/(p^e)$ is indecomposable.

Conversely, $M$ is Noetherian, so it is finitely generated by @thm:noeth-equivalent. For a prime $p$ the chain $R \supset (p) \supset (p^2) \supset \cdots$ does not stop, so $R$ has infinite length, and $M$ has no summand $R$. By @thm:snf-elementary, $M \cong R/(q_1) \oplus \dots \oplus R/(q_l)$ with each $q_i$ a power of a prime. If $M$ is indecomposable, then $l = 1$.
:::

For $R = \mathbb{Z}$, @thm:flen-krull-schmidt says that the elementary divisors of a finite abelian group are unique. For $R = k[x]$, it gives the uniqueness of the Jordan form. Let $A$ be an $n \times n$ matrix over $k$, and let $\chi_A$ split. The module $V_A$ is $k^n$ with $x$ acting as $A$, and it has finite length, since its submodules are subspaces. Its indecomposable summands are the $k[x]/((x - \lambda)^e)$, and on each of them $x$ acts by a Jordan block $J_e(\lambda)$ (@thm:canf-jordan). So the blocks of $A$ are unique up to order.

::: example ex:flen-jordan-blocks (Two blocks)
Let $A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$. Then $V_A \cong k[x]/(x^2) \oplus k[x]/(x - 1)$: the first summand is spanned by $e_2$ and $Ae_2 = e_1$, and the second by $e_3$ (@fig:flen-jordan-blocks). The endomorphism rings of the summands are $k[x]/(x^2)$ and $k$, both local.
:::

::: figure fig:flen-jordan-blocks {fig=a6-flen-jordan-blocks width=0.85}
The matrix $A$ of @ex:flen-jordan-blocks as two Jordan blocks. The block $J_2(0)$ acts on the span of $e_1$ and $e_2$, the summand $k[x]/(x^2)$, with $e_2 \mapsto e_1 \mapsto 0$. The block $J_1(1)$ acts on the line of $e_3$, the summand $k[x]/(x - 1)$, with $e_3 \mapsto e_3$.
:::

## When the length is not finite

Without finite length the summands can fail to be unique. Let $R = \mathbb{Z}[\sqrt{-5}]$, let $I = (2, 1 + \sqrt{-5})$ be the ideal of @sec:proj-ideal, and let $J = (3, 1 + \sqrt{-5})$.

::: proposition prop:flen-ks-fails (Unique decomposition fails over $\mathbb{Z}[\sqrt{-5}]$) {lean="none: the proof needs arithmetic in the ring ℤ[√-5] and a proof that an ideal is not principal, a long computation that is not in Lean yet"}
1. Each nonzero ideal of a domain is an indecomposable module.
2. $IJ = (1 + \sqrt{-5})$, so $I \oplus J \cong R \oplus IJ \cong R \oplus R$.
3. $I$ is not isomorphic to $R$. So the module $R^2$ has two decompositions into indecomposable modules, $R \oplus R$ and $I \oplus J$, that do not match.
:::

::: proof
For part 1, let $A$ and $B$ be nonzero ideals, with $a \in A$ and $b \in B$ nonzero. Then $ab \neq 0$, and $ab \in A \cap B$. So $A \cap B \neq 0$, and an ideal is never the direct sum of two nonzero ideals. For part 2, $IJ$ is generated by $6$, $2(1 + \sqrt{-5})$, $3(1 + \sqrt{-5})$ and $(1 + \sqrt{-5})^2 = -4 + 2\sqrt{-5}$. Each is a multiple of $1 + \sqrt{-5}$, since $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Conversely $1 + \sqrt{-5} = 3(1 + \sqrt{-5}) - 2(1 + \sqrt{-5}) \in IJ$. Next, $3 - 2 = 1$ with $3 \in J$ and $2 \in I$, so $I + J = R$. The map $(a, b) \mapsto a + b$ maps $I \oplus J$ onto $R$, with the kernel $\{(x, -x) : x \in I \cap J\} \cong I \cap J$. Since $I + J = R$, $I \cap J = (I \cap J)(I + J) \subseteq IJ$, and $IJ \subseteq I \cap J$, so $I \cap J = IJ$. The map $r \mapsto (-2r, 3r)$ splits the sequence, so $I \oplus J \cong R \oplus IJ$. Last, $IJ \cong R$ by $r \mapsto r(1 + \sqrt{-5})$. Part 3 is part 2 of @thm:proj-ideal-not-free.
:::

@fig:flen-ks-fails shows the two decompositions. The module $R$ is indecomposable and Noetherian, but not Artinian: $R \supset 2R \supset 4R \supset \cdots$. Its endomorphism ring is $R$, which is not local, since $3$ and $-2$ are non-units with the sum $1$. So @lem:flen-exchange does not apply.

::: figure fig:flen-ks-fails {fig=a6-flen-ks-fails width=0.9}
Two decompositions of the module $R^2$ for $R = \mathbb{Z}[\sqrt{-5}]$. Left: $R \oplus R$. Right: $I \oplus J$, with $I = (2, 1 + \sqrt{-5})$ and $J = (3, 1 + \sqrt{-5})$, which are not principal. The middle shows $I \oplus J \cong R \oplus IJ$ with $IJ = (1 + \sqrt{-5}) \cong R$. All four summands are indecomposable, and $I$ is not isomorphic to $R$.
:::

::: check chk:flen-krull-schmidt
1. Write $\mathbb{Z}/12 \oplus \mathbb{Z}/18$ as a sum of indecomposable modules.
2. Let $A = \operatorname{diag}(2, 2, 3)$ over $\mathbb{Q}$. Write $V_A$ as a sum of indecomposable $\mathbb{Q}[x]$-modules. Are the summands unique as subspaces?
3. Is the $\mathbb{Z}$-module $\mathbb{Z}$ the direct sum of two of its nonzero subgroups?
:::
