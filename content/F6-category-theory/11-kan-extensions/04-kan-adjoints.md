---
title: Adjoints as Kan extensions
---

This section shows that adjoint functors are Kan extensions, and that left adjoints preserve left Kan extensions.

## Adjoints

::: theorem thm:kan-adjoints (Adjoints are Kan extensions)
Let $F \colon \mathcal{C} \to \mathcal{D}$ be left adjoint to $G \colon \mathcal{D} \to \mathcal{C}$, with the unit $\eta \colon 1_{\mathcal{C}} \Rightarrow G F$ and the counit $\varepsilon \colon F G \Rightarrow 1_{\mathcal{D}}$. For each functor $A \colon \mathcal{C} \to \mathcal{E}$, the pair $(A G, A \eta)$ is a left Kan extension of $A$ along $F$. In particular,
$$ G \cong \operatorname{Lan}_F 1_{\mathcal{C}} , \qquad F \cong \operatorname{Ran}_G 1_{\mathcal{D}} , $$ {#eq:kan-adjoints}
with the unit $\eta$ and the counit $\varepsilon$.
:::

::: proof
Let $S \colon \mathcal{D} \to \mathcal{E}$ be a functor, and let $\alpha \colon A \Rightarrow S F$. The transformation $\beta$ with $\beta F \circ A \eta = \alpha$ is $\beta_Y = S(\varepsilon_Y) \circ \alpha_{G(Y)}$. The two triangle identities of @thm:adj-unit-counit show that it satisfies @eq:kan-left and that it is the only one, and @exr:kan-prove-adjoints writes this out. For $A = 1_{\mathcal{C}}$ this is the first half of @eq:kan-adjoints. The second half is the dual statement for the adjunction $G^{\mathrm{op}} \dashv F^{\mathrm{op}}$.
:::

::: lean thm:kan-adjoints
:::

A Kan extension that every functor $A$ preserves, as in the theorem, is called absolute. A converse holds for the second half of @eq:kan-adjoints. A functor $G \colon \mathcal{D} \to \mathcal{C}$ has a left adjoint exactly when $\operatorname{Ran}_G 1_{\mathcal{D}}$ exists and $G$ preserves it, and then the left adjoint is $\operatorname{Ran}_G 1_{\mathcal{D}}$ [@maclane1998, Section X.7].

In a poset as a category, a colimit is a least upper bound. So @eq:kan-pointwise and @eq:kan-adjoints give the formula $G(y) = \max \{ x : F(x) \le y \}$ for the upper adjoint of a Galois connection (@def:adj-galois). @fig:kan-adjoints computes it for one $F$.

::: figure fig:kan-adjoints {fig=f6-kan-adjoints width=0.95}
A right adjoint as a left Kan extension, for the Galois connection $F(x) = \lceil x/3 \rceil$. Left: the chains $P = \{0, 1, 2, 3, 4, 5, 6\}$ and $Q = \{0, 1, 2\}$, with $F \colon P \to Q$ in ink and its right adjoint $G(y) = 3 y$ in accent. Right: the comma category $(F \downarrow 1) = \{x : F(x) \le 1\} = \{0, 1, 2, 3\}$. Its largest element is $3$, so its colimit in $P$ is $3 = G(1)$. Among the $84$ monotone maps $L \colon Q \to P$, $G$ is the least one with $x \le L(F(x))$ for all $x$, which is the universal property of $\operatorname{Lan}_F(1_P)$. Among the $36$ monotone maps $R \colon P \to Q$, $F$ is the greatest one with $R(G(y)) \le y$ for all $y$, so $F = \operatorname{Ran}_G(1_Q)$.
:::

Two more adjunctions give two more instances.

1. *Free monoids.* Let $F \colon \mathsf{Set} \to \mathsf{Mon}$ send a set to the free monoid of its words, and let $U$ be the forgetful functor. Then $U \cong \operatorname{Lan}_F 1_{\mathsf{Set}}$, and the unit $X \to U F(X)$ sends a letter to the word of length $1$.
2. *Exponentials.* By @prop:adj-exponential, $- \times Y \dashv (-)^Y$ on $\mathsf{Set}$. So $(-)^Y \cong \operatorname{Lan}_{- \times Y} 1_{\mathsf{Set}}$ and $- \times Y \cong \operatorname{Ran}_{(-)^Y} 1_{\mathsf{Set}}$.

## Left adjoints preserve left Kan extensions

::: proposition prop:kan-preserve (Left adjoints preserve left Kan extensions)
Let $(L, \eta)$ be a left Kan extension of $F \colon \mathcal{C} \to \mathcal{E}$ along $K \colon \mathcal{C} \to \mathcal{D}$, and let $A \colon \mathcal{E} \to \mathcal{E}'$ be a left adjoint. Then $(A L, A \eta)$ is a left Kan extension of $A F$ along $K$. Dually, right adjoints preserve right Kan extensions.
:::

::: proof
Let $B$ be the right adjoint of $A$, with the unit $\nu$ and the counit $\mu$. For a functor $S \colon \mathcal{D} \to \mathcal{E}'$, compose three bijections: $\beta \mapsto B \beta \circ \nu L$ from $A L \Rightarrow S$ to $L \Rightarrow B S$, then @eq:kan-left for $(L, \eta)$ to $F \Rightarrow B S K$, then $\gamma \mapsto \mu S K \circ A \gamma$ to $A F \Rightarrow S K$. The composite sends $\beta$ to
$$ \mu S K \circ A B \beta K \circ A \nu L K \circ A \eta = \beta K \circ \mu A L K \circ A \nu L K \circ A \eta = \beta K \circ A \eta , $$
by the naturality of $\mu$ and the triangle identity $\mu A \circ A \nu = 1$. So $\beta \mapsto \beta K \circ A \eta$ is a bijection, which is @eq:kan-left for $(A L, A \eta)$.
:::

::: lean prop:kan-preserve
:::

Three instances follow.

1. *Colimits.* With @prop:kan-limits, the proposition says that a left adjoint preserves colimits, as in @thm:adj-preserves-limits.
2. *Products in $\mathsf{Set}$.* The functor $- \times Y$ is a left adjoint. So $(\operatorname{Lan}_K F) \times Y$ is a left Kan extension of $F \times Y$ along $K$, for each $F \colon \mathcal{C} \to \mathsf{Set}$.
3. *Free abelian groups.* The functor $\mathbb{Z}[-] \colon \mathsf{Set} \to \mathsf{Ab}$ is left adjoint to the forgetful functor. So for an $H$-set $X$, the permutation module $\mathbb{Z}[G \times_H X]$ is the left Kan extension of $\mathbb{Z}[X]$ along $\mathsf{B}H \to \mathsf{B}G$, which is the induced representation.

## All concepts are Kan extensions

Mac Lane named a section of his book "All concepts are Kan extensions" [@maclane1998, Section X.7]. This book has met five instances.

1. Colimits and limits are the Kan extensions along $\mathcal{C} \to \mathsf{1}$ (@prop:kan-limits).
2. Adjoint functors are Kan extensions of identity functors (@thm:kan-adjoints).
3. Representable functors and the Yoneda lemma. An object $c$ of a locally small $\mathcal{C}$ is a functor $c \colon \mathsf{1} \to \mathcal{C}$, and $(c \downarrow d)$ is the discrete category on $\mathcal{C}(c, d)$. So @eq:kan-pointwise gives $\operatorname{Lan}_c \{\ast\} = \operatorname{Hom}(c, -)$, and @eq:kan-left says that the transformations $\operatorname{Hom}(c, -) \Rightarrow S$ correspond to the elements of $S(c)$, which is the covariant Yoneda lemma (@cor:yon-covariant).
4. Induced and coinduced $G$-sets are the Kan extensions along $\mathsf{B}H \to \mathsf{B}G$ (@sec:kan-induced).
5. The density theorem of @sec:kan-density says that the identity functor of the presheaves is a Kan extension of the Yoneda embedding along itself.

::: check chk:kan-adjoints
1. For the Galois connection of @fig:kan-adjoints, compute $(\operatorname{Ran}_G 1_Q)(4)$ by the pointwise formula, and compare it with $F(4)$.
2. The diagonal functor $\Delta \colon \mathsf{Set} \to \mathsf{Set} \times \mathsf{Set}$ is left adjoint to the product functor. Write the product functor as a left Kan extension of $1_{\mathsf{Set}}$ along $\Delta$, and give its unit.
3. Let $\mathcal{C}$ be the poset $0 < 1$, and let $c = 1$. Compute $\operatorname{Lan}_c \{\ast\}$ at both objects.
:::
