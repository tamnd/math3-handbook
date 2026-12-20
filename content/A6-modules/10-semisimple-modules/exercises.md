---
title: Exercises
---

::: exercise exr:ssm-z12 {level=1}
1. Write $\mathbb{Z}/12$ as a sum of indecomposable $\mathbb{Z}$-modules. Show that $\mathbb{Z}/4$ is indecomposable.
2. Is $\mathbb{Z}/12$ semisimple? Find its socle, and show that $(6)$ has no complement in $\mathbb{Z}/12$.
3. Find the simple $\mathbb{Z}/12$-modules up to isomorphism.
:::

::: exercise exr:ssm-char2 {level=1}
Let $k$ be a field and $M = k[x]/(x^2 - 1)$ as a $k[x]$-module. Show that $M$ is semisimple when $\operatorname{char} k \neq 2$, and find two simple summands. Show that $M$ is not semisimple when $\operatorname{char} k = 2$.
:::

::: exercise exr:ssm-z36 {level=1}
Find the socle of $\mathbb{Z}/36$ and of $\mathbb{Z}/6 \oplus \mathbb{Z}/36$. Write each socle as a sum of isotypic components.
:::

::: exercise exr:ssm-which-simple {level=1}
Decide which modules are simple, and find the ring of endomorphisms of each simple one.

1. $\mathbb{Q}$ over $\mathbb{Z}$, and $\mathbb{Q}$ over $\mathbb{Q}$.
2. $k(t)$ over the field $k(t)$, and $k(t)$ over $k[t]$.
3. $\mathbb{R}^2$ over $\mathbb{R}[x]$, with $x$ acting as the rotation by $\pi/3$.
:::

::: exercise exr:ssm-quaternion-matrix {level=2}
Let $\mathbb{H}$ be the real quaternions and $R = M_2(\mathbb{H})$.

1. Show that $\mathbb{H}^2$ is a simple left $R$-module. What is its real dimension?
2. Find $\operatorname{End}_R(\mathbb{H}^2)$, and show that it is isomorphic to $\mathbb{H}$.
3. Find the real dimension of $R$, and the number of copies of $\mathbb{H}^2$ in ${}_R R$.
:::

::: exercise exr:ssm-q-c4 {level=2}
1. Write $\mathbb{Q}[C_4]$ as a product of fields, and find the dimensions of its simple modules.
2. Do the same for $\mathbb{F}_3[C_4]$ and $\mathbb{F}_5[C_4]$.
3. Show that $\mathbb{F}_2[C_4] \cong \mathbb{F}_2[x]/((x+1)^4)$, and find its socle.
:::

::: exercise exr:ssm-f2-dim3 {level=2}
Classify the semisimple $\mathbb{F}_2[x]$-modules of dimension $3$ over $\mathbb{F}_2$ up to isomorphism. Show that there are $8$ classes, and give a matrix for each.
:::

::: exercise exr:ssm-no-nilpotent-ideal {level=2}
A left ideal $I$ is nilpotent when $I^n = 0$ for some $n$. Let $R$ be a semisimple ring.

1. Let $I$ be a left ideal of $R$. Show that $I = Re$ for an element $e$ with $e^2 = e$. Use a complement $J$ and write $1 = e + f$ with $e \in I$ and $f \in J$.
2. Deduce that $R$ has no nilpotent left ideal other than $0$.
3. Find a nilpotent left ideal of $T_2(k)$ and of $\mathbb{Z}/8$.
:::

::: exercise exr:ssm-submodules-count {level=2}
1. Let $p$ be a prime. Show that $(\mathbb{Z}/p)^2$ has exactly $p + 3$ submodules.
2. Show that $\mathbb{Q}[C_6]$ has exactly $16$ submodules, and that each of them is an ideal.
:::

::: exercise exr:ssm-multiplicities {level=2}
Let $M = \mathbb{Z}/6 \oplus \mathbb{Z}/10 \oplus \mathbb{Z}/15$. Write $M$ as a direct sum of simple modules, and find its isotypic components and multiplicities. Check @prop:ssm-multiplicity for $S = \mathbb{Z}/2$ by counting the elements $v$ with $2v = 0$. Find the order of $\operatorname{End}_{\mathbb{Z}}(M)$.
:::

::: exercise exr:ssm-real-blocks {level=3}
Let $S_1 = \mathbb{R}[x]/(x^2 + 1)$ and $S_2 = \mathbb{R}[x]/(x - 1)$, and $M = S_1^2 \oplus S_2$, of real dimension $5$.

1. Write the matrix $A$ of $x$ on $M$ in a basis made of bases $1, x$ of the summands.
2. Use @thm:ssm-end-isotypic to show that $\operatorname{End}_{\mathbb{R}[x]}(M) \cong M_2(\mathbb{C}) \times \mathbb{R}$. Find the real dimension of the space of real matrices that commute with $A$.
3. Describe these matrices as block matrices.
:::

::: exercise exr:ssm-c2xc2 {level=3}
Let $G = C_2 \times C_2$ with generators $a$ and $b$.

1. Show that $\mathbb{F}_3[G] \cong \mathbb{F}_3^4$ as rings. Use the elements $(1 \pm a)(1 \pm b)/4$.
2. Show that $\mathbb{F}_2[G]$ is not semisimple, and that its socle is the line spanned by $(1 + a)(1 + b)$.
:::

::: exercise exr:ssm-socle-essential {level=3}
Let $M$ be a module of finite length. Show that each submodule $N \neq 0$ of $M$ meets $\operatorname{soc}(M)$ in a submodule other than $0$. Deduce that a map $f : M \to M'$ is injective when its restriction to $\operatorname{soc}(M)$ is injective. Find a $\mathbb{Z}$-module $M \neq 0$ with socle $0$.
:::

::: exercise exr:ssm-tensor-split {level=3}
Use @prop:tnsm-cc to show that $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ is a semisimple ring. Find its simple modules, and compare with the $\mathbb{R}$-algebra $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{R}[x]/(x^2)$.
:::

::: exercise exr:ssm-schur1905 {level=4 source=schur1905}
Schur based the theory of group characters on his lemma [@schur1905]. Let $G$ be a finite group, $k = \mathbb{C}$, and $\rho : G \to \operatorname{GL}_n(\mathbb{C})$ a homomorphism for which $\mathbb{C}^n$ is a simple $\mathbb{C}[G]$-module.

1. Let $X$ be any $n \times n$ matrix. Show that $\bar X = \sum_{g \in G} \rho(g) X \rho(g)^{-1}$ commutes with each $\rho(h)$.
2. Use @prop:ssm-schur-closed to show that $\bar X = (|G| \operatorname{tr} X / n) I$.
3. Check part 2 for the group $C_4$ acting on $\mathbb{C}^1$ through $g \mapsto i$.
:::

::: exercise exr:ssm-maschke1899 {level=4 source=maschke1899}
Maschke proved that each representation of a finite group in characteristic $0$ is a sum of simple ones [@maschke1899]. Let $G$ be finite, $k$ a field with $|G| \neq 0$ in $k$, $V$ a $k[G]$-module, and $W$ a submodule.

1. Let $\pi : V \to W$ be a $k$-linear projection onto $W$. Show that $\bar\pi = \frac{1}{|G|} \sum_{g \in G} g \pi g^{-1}$ is $k[G]$-linear, onto $W$, and equal to $\pi$ on $W$.
2. Deduce that $\ker \bar\pi$ is a complement of $W$, so $V$ is semisimple.
3. For $G = C_2$, $k = \mathbb{F}_2$, $V = k[G]$ and $W$ the line of $1 + g$, show that the averaging fails, as @prop:ssm-f2-c2 says it must.
:::

::: exercise exr:ssm-compute {level=2 compute=true}
Use `Dims` and `Test` of `examples/A6/semisimple`, or a program of your own that follows @alg:ssm-cyclic and @alg:ssm-test.

1. List the dimensions of the simple summands of $\mathbb{Q}[C_n]$ for $n \leq 30$. Check that their number is the number of divisors of $n$.
2. List the number of simple summands of $\mathbb{F}_2[C_n]$ for odd $n \leq 21$. For which $n$ is it $2$?
3. Decide which of the $2 \times 2$ matrices with entries in $\{0, 1\}$ give a semisimple $V_A$ over $\mathbb{Q}$.
:::

::: exercise exr:ssm-lean {level=2 lean=true}
In Mathlib, `IsSimpleModule R M` says that $M$ is a simple $R$-module. Prove Schur's lemma in the form of @thm:ssm-schur: a map between simple modules other than $0$ is bijective.

```lean
example {R M N : Type*} [Ring R] [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    [IsSimpleModule R M] [IsSimpleModule R N] (f : M →ₗ[R] N) (h : f ≠ 0) :
    Function.Bijective f := by
  sorry
```
:::
