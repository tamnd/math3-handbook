---
title: Flat modules
---

## Tensoring keeps injective maps

Chapter 5 tensored the injective map $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ with $\mathbb{Z}/2$ (@fig:tnsm-not-left-exact). The result is multiplication by $2$ on $\mathbb{Z}/2$, the zero map, which is not injective. Tensored with $\mathbb{Q}$, the same map becomes multiplication by $2$ on $\mathbb{Q}$, which is injective. Tensored with $\mathbb{Z}^n$, it becomes multiplication by $2$ on $\mathbb{Z}^n$, which is injective too. @fig:injf-flat shows the first two cases.

::: definition def:injf-flat (Flat module)
Let $R$ be a ring. A left $R$-module $N$ is a **flat module** if for each injective linear map $f: A \to B$ of right $R$-modules, the map $f \otimes 1: A \otimes_R N \to B \otimes_R N$ is injective.
:::

::: lean def:injf-flat
:::

By @thm:tnsm-right-exact, $N$ is flat exactly when $- \otimes_R N$ sends each short exact sequence to a short exact sequence.

::: figure fig:injf-flat {fig=a6-injf-flat width=0.9}
The injective map $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ after tensoring. Top: with $\mathbb{Q}$ it becomes $\mathbb{Q} \xrightarrow{2} \mathbb{Q}$, and distinct points stay distinct. Bottom: with $\mathbb{Z}/2$ it becomes the zero map $\mathbb{Z}/2 \to \mathbb{Z}/2$, which sends $1 \otimes 1$ to $2 \otimes 1 = 1 \otimes 2 = 0$.
:::

::: proposition prop:injf-projective-flat (Projective modules are flat)
Let $R$ be a ring.

1. The left $R$-module $R$ is flat.
2. A direct sum $\bigoplus_j N_j$ of left $R$-modules is flat exactly when each $N_j$ is flat.
3. Each free module and each projective module is flat.
:::

::: proof
1. By @prop:tnsm-unit, $A \otimes_R R \cong A$ by $a \otimes r \mapsto ar$. Since $f(a) r = f(ar)$, this isomorphism turns $f \otimes 1$ into $f$.

2. By @prop:tnsm-direct-sums, $A \otimes \bigoplus_j N_j \cong \bigoplus_j (A \otimes N_j)$, and this turns $f \otimes 1$ into the map $(f \otimes 1_{N_j})_j$, which acts in each coordinate. Such a map is injective exactly when the map in each coordinate is injective.

3. A free module is a direct sum of copies of $R$, and a projective module is a direct summand of a free module (@thm:proj-equivalent). Apply 1 and 2.
:::

::: lean prop:injf-projective-flat
:::

## Flat modules over a principal ideal domain

Let $R$ be an integral domain, $N$ an $R$-module, and $rn = 0$ with $r \neq 0$ and $n \neq 0$. Multiplication by $r$ is injective on $R$. Tensored with $N$, it becomes multiplication by $r$ on $N$, which kills $n$. So a flat module over a domain has no torsion. This explains $\mathbb{Z}/2$. To show that $\mathbb{Q}$ is flat, we reduce to finitely generated submodules.

::: lemma lem:injf-finite (Flatness from finitely generated pieces) {lean="none: the proof needs that each element of a tensor product comes from a finitely generated submodule, a flatness lemma that Mathlib does not have in this form"}
Let $N$ be a left $R$-module such that each finitely generated submodule of $N$ lies in a flat submodule of $N$. Then $N$ is flat.
:::

::: proof
Let $f: A \to B$ be injective, and let $u = \sum_i a_i \otimes n_i$ in $A \otimes N$ with $(f \otimes 1)(u) = 0$. Write $B \otimes N = F/K$ as in @def:tnsm-tensor-product. Then $\sum_i [f(a_i), n_i] \in K$, so it is a finite integer combination of the generators @eq:tnsm-relations. These generators involve finitely many elements of $N$. Let $N'$ be a flat submodule of $N$ that contains them and the $n_i$. The same generators lie in the subgroup $K'$ for $B \otimes N'$. So $\sum_i f(a_i) \otimes n_i = 0$ in $B \otimes N'$. Since $N'$ is flat, $u' = \sum_i a_i \otimes n_i$ is $0$ in $A \otimes N'$. The map $A \otimes N' \to A \otimes N$ given by the inclusion sends $u'$ to $u$, so $u = 0$.
:::

::: theorem thm:injf-flat-torsion-free (Flat means torsion-free)
Let $R$ be an integral domain and $N$ an $R$-module.

1. If $N$ is flat, then $N$ has no torsion elements except $0$.
2. If $R$ is a principal ideal domain and $N$ has no torsion elements except $0$, then $N$ is flat.
:::

::: proof
Part 1 is the argument above. For part 2, let $N_0$ be a finitely generated submodule of $N$. It is finitely generated and has no torsion, so it is free by @cor:snf-torsion-free and flat by @prop:injf-projective-flat. By @lem:injf-finite, with $N' = N_0$, $N$ is flat.
:::

::: lean thm:injf-flat-torsion-free
:::

::: proposition prop:injf-q-not-projective (The rationals are flat, not projective)
Over $\mathbb{Z}$, the group $\mathbb{Q}$ is flat and injective, but it is not projective.
:::

::: proof
$\mathbb{Q}$ has no torsion, so it is flat by @thm:injf-flat-torsion-free, and it is divisible, so it is injective (@ex:injf-divisible-groups). Suppose that $\mathbb{Q}$ is projective. By @thm:proj-equivalent it is a direct summand of a free group $F$ with a basis $(e_k)$. Some coordinate function $F \to \mathbb{Z}$ is nonzero on $\mathbb{Q}$, and this gives a nonzero homomorphism $\mathbb{Q} \to \mathbb{Z}$. But $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$ (@ex:injf-first).
:::

::: lean prop:injf-q-not-projective
:::

@exr:proj-q-not-projective gave a second proof. By @thm:injf-flat-torsion-free, the group $\mathbb{Z}^{\mathbb{N}}$ of integer sequences is flat too. It is not free (@thm:pidm-baer-specker), and so not projective either (@sec:injf-table).

## The character module test

Flat and injective modules are tied by characters. For a commutative ring $R$ and an $R$-module $N$, the character module $N^+$ is an $R$-module with $(r\varphi)(n) = \varphi(rn)$.

::: proposition prop:injf-lambek (The character module test)
Let $R$ be a commutative ring and $N$ an $R$-module. Then $N$ is flat exactly when $N^+$ is an injective $R$-module.
:::

::: proof
Let $f: A \to B$ be injective. Since $R$ is commutative, $a \otimes n \mapsto n \otimes a$ is an isomorphism $A \otimes N \cong N \otimes A$, by @thm:tnsm-universal applied in both directions, and it turns $f \otimes 1$ into $1 \otimes f$. Apply @thm:hadj-adjunction with $S = \mathbb{Z}$, the bimodule $N$ and $P = \mathbb{Q}/\mathbb{Z}$:
$$ (N \otimes_R A)^+ = \operatorname{Hom}_{\mathbb{Z}}(N \otimes_R A, \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Hom}_R(A, N^+) . $$
By part 3 of that theorem, the isomorphisms turn $(1 \otimes f)^+$ into $f^*: \operatorname{Hom}_R(B, N^+) \to \operatorname{Hom}_R(A, N^+)$. By part 2 of @prop:injf-character, $1 \otimes f$ is injective exactly when $(1 \otimes f)^+$ is onto, that is, when $f^*$ is onto. So $1 \otimes f$ is injective for each injective $f$ exactly when each $f^*$ is onto, that is, when $N^+$ is injective.
:::

::: lean prop:injf-lambek
:::

For $N = \mathbb{Z}$, $N^+ = \mathbb{Q}/\mathbb{Z}$ is injective, and $\mathbb{Z}$ is flat. For $N = \mathbb{Z}/n$, $N^+ \cong \mathbb{Z}/n$ is not injective, and $\mathbb{Z}/n$ is not flat. For $N = \mathbb{Q}$ the test says that $\mathbb{Q}^+ = \operatorname{Hom}(\mathbb{Q}, \mathbb{Q}/\mathbb{Z})$ is divisible. This is also easy to check directly: for $\varphi \in \mathbb{Q}^+$ and $n \geq 1$, the map $\psi(x) = \varphi(x/n)$ has $n\psi = \varphi$. For a ring that is not commutative, the same proof shows that a left module $N$ is flat exactly when the right module $N^+$ is injective [@lambek1964].

::: check chk:injf-flat
1. Find an injective map $f$ of abelian groups such that $f \otimes 1$ is not injective on $- \otimes (\mathbb{Z} \oplus \mathbb{Z}/3)$.
2. Which of $\mathbb{Z}[1/2]$, $\mathbb{Q}/\mathbb{Z}$ and $\mathbb{Z}^3 \oplus \mathbb{Q}$ are flat over $\mathbb{Z}$?
3. Over $R = \mathbb{Z}/4$, tensor the injective map $\mathbb{Z}/2 \to \mathbb{Z}/4$, $1 \mapsto 2$, with $\mathbb{Z}/2$. Is $\mathbb{Z}/2$ a flat $\mathbb{Z}/4$-module?
:::
