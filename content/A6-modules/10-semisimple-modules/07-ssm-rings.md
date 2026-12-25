---
title: Semisimple rings
---

## Rings whose modules all split

For some rings every module is semisimple. Over a field this is the statement that each subspace has a complement. The ring $\mathbb{Q}[C_6]$ of the opening has the same property. It is enough to look at the ring as a module over itself.

::: definition def:ssm-semisimple-ring (Semisimple ring)
A ring $R$ is a **semisimple ring** when the left $R$-module ${}_R R$ is semisimple.
:::

::: lean def:ssm-semisimple-ring
:::

::: theorem thm:ssm-ring-modules (Modules over a semisimple ring)
For a ring $R$ the following are equivalent.

1. $R$ is semisimple.
2. Each left $R$-module is semisimple.
3. Each left $R$-module is projective.
:::

::: proof
1 implies 2. Each module $M$ is a quotient of a free module $R^{(I)}$, a direct sum of copies of $R$ (@prop:modh-quotient-of-free). The free module is semisimple, and so is its quotient $M$, by @prop:ssm-sub-quotient.

2 implies 3. Let $p : F \to M$ be onto, with $F$ free and kernel $K$. By 2, $F$ is semisimple, so $F = K \oplus P$ for a submodule $P$ (@thm:ssm-equivalent). Then $p$ restricts to an isomorphism $P \cong M$. So $M$ is a direct summand of a free module, and it is projective (@thm:proj-equivalent).

3 implies 1. Let $L$ be a left ideal. The module $R/L$ is projective, so the exact sequence $0 \to L \to R \to R/L \to 0$ splits (@thm:proj-equivalent). So $L$ has a complement in $R$, and $R$ is semisimple by @thm:ssm-equivalent.
:::

::: lean thm:ssm-ring-modules
:::

::: corollary cor:ssm-ring-finite (A semisimple ring is a finite sum) {lean="none: this library has not stated the finite direct sum and the finite number of simple modules yet"}
Let $R$ be a semisimple ring. Then $R = L_1 \oplus \dots \oplus L_N$ for finitely many simple left ideals $L_a$. Each simple left $R$-module is isomorphic to some $L_a$, so $R$ has only finitely many simple modules up to isomorphism.
:::

::: proof
By @thm:ssm-equivalent, $R = \bigoplus_{a \in I} L_a$ with simple left ideals $L_a$. The element $1$ has finitely many nonzero components, so $1$ lies in a finite sum $\bigoplus_{a \in F} L_a$. This sum is a left ideal that contains $1$, so it is $R$, and $I = F$. Let $S$ be simple and $s \neq 0$ in $S$. The map $R \to S$, $r \mapsto rs$, is onto, so it is nonzero on some $L_a$. By @thm:ssm-schur it is an isomorphism $L_a \cong S$.
:::

So $R$ has finite length as a left module, and the simple modules are the summands of $R$. Group them by type as $R \cong S_1^{n_1} \oplus \dots \oplus S_r^{n_r}$. Then @thm:lmod-end-of-r and @thm:ssm-end-isotypic give
$$ R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R) \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r) , $$
with $D_i = \operatorname{End}_R(S_i)$. Chapter 11 turns this into the Artin-Wedderburn theorem.

## Examples

::: proposition prop:ssm-matrix-ring (Matrix rings and products)
1. For a division ring $D$ and $n \geq 1$, $M_n(D)$ is a semisimple ring.
2. A finite product $R_1 \times \dots \times R_r$ of semisimple rings is a semisimple ring.
:::

::: proof
1. In the proof of @prop:ssm-matrix-simple, $M_n(D) = C_1 \oplus \dots \oplus C_n$ with each $C_j \cong D^n$ simple.

2. Let $R = R_1 \times \dots \times R_r$, and let $e_i$ be the element with $1$ in place $i$ and $0$ elsewhere. Then $R = Re_1 \oplus \dots \oplus Re_r$ as a left module, and $Re_i = 0 \times \dots \times R_i \times \dots \times 0$. The ring $R$ acts on $Re_i$ through its factor $R_i$, so the $R$-submodules of $Re_i$ are the left ideals of $R_i$. So $Re_i$ is a sum of simple $R$-modules, since $R_i$ is semisimple, and so is $R$.
:::

::: lean prop:ssm-matrix-ring
:::

So each finite product $\prod M_{n_i}(D_i)$ is semisimple. Fields are semisimple, and so is $\mathbb{Q}[C_n]$ for every $n$, and $\mathbb{Z}/n$ for $n$ without square factor, as products of fields. By @thm:ssm-ring-modules each module over them is semisimple. The ring $\mathbb{Z}/4$ is not semisimple (@fig:ssm-simple), and neither is $\mathbb{F}_2[C_2]$ (@prop:ssm-f2-c2).

The ring $\mathbb{Z}$ is not semisimple: its nonzero ideals $n\mathbb{Z}$ are isomorphic to $\mathbb{Z}$, so it has no simple submodule. In the third form of the theorem, the module $\mathbb{Z}/2$ is not projective over $\mathbb{Z}$, since it is not free (@thm:proj-pid-free). For the same reasons $k[x]$ is not semisimple. A semisimple ring has finite length (@cor:ssm-ring-finite), and these rings have infinite chains of ideals.

The ring $T_2(k)$ of upper triangular matrices has finite length, and still it is not semisimple. Its column module $k^2$ has the submodule $ke_1$ (@pit:ssm-schur-converse). A vector with second entry $c \neq 0$ generates $k^2$, since $E_{22}$ and $E_{12}$ take it to $ce_2$ and $ce_1$. So the submodules are $0$, $ke_1$ and $k^2$, and $ke_1$ has no complement. So $k^2$ is not semisimple, and @thm:ssm-ring-modules applies. Chapter 12 measures this defect with the Jacobson radical.

::: example ex:ssm-f2-c3 (The ring $\mathbb{F}_2[C_3]$ and the permutation module)
Let $R = \mathbb{F}_2[C_3]$ with $C_3 = \langle g \rangle$. By @thm:ssm-cyclic-group it is semisimple, with $x^3 - 1 = (x + 1)(x^2 + x + 1)$ over $\mathbb{F}_2$. The element $e = 1 + g + g^2$ has $ge = e$, so $e^2 = 3e = e$. Then $f = 1 + e = g + g^2$ also has $f^2 = f$, and $ef = 0$. So
$$ R = Re \oplus Rf , \qquad Re = \{0, e\} \cong \mathbb{F}_2 , \qquad Rf = \{0, f, 1 + g, 1 + g^2\} \cong \mathbb{F}_4 . $$
On $Re$ the element $g$ acts as $1$. On $Rf$ it acts as an element of order $3$ in the field $\mathbb{F}_4$, with unit $f$. These are the two simple $R$-modules, by @cor:ssm-ring-finite.

Now let $C_3$ permute the coordinates of $V = \mathbb{F}_2^3$ in a cycle. By @thm:ssm-ring-modules, $V$ is semisimple. Indeed $V = eV \oplus fV$, where $eV$ is the line of $(1, 1, 1)$ and $fV$ is the plane of the vectors with coordinate sum $0$. They meet in $0$, since $1 + 1 + 1 = 1$ in $\mathbb{F}_2$. Over $\mathbb{F}_3$ the same module is not semisimple: there $1 + 1 + 1 = 0$, so the line of $(1, 1, 1)$ lies in the plane of sum $0$. Here $V \cong \mathbb{F}_3[x]/((x - 1)^3)$, since $x^3 - 1 = (x - 1)^3$ over $\mathbb{F}_3$. Its submodules form a chain, as in the proof of @thm:ssm-operator, so the line has no complement.
:::

::: check chk:ssm-rings
1. Is $\mathbb{Z}/30$ a semisimple ring? Is $\mathbb{Z}/12$?
2. How many simple modules, up to isomorphism, does $M_2(\mathbb{C}) \times \mathbb{C}$ have?
3. Which left ideals of $M_2(k)$ are simple? Give two different decompositions of $M_2(k)$ as a sum of two simple left ideals.
:::
