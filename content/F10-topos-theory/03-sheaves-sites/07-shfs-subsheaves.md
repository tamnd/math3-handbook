---
title: Subsheaves
---

By @thm:shfs-classifier the subsheaves of a sheaf $F$ correspond to the maps $F \to \Omega_J$. Meets and implications of subsheaves are those of subpresheaves. Joins and images need a closure, so "or" and "there exists" become local.

## Closure of a subpresheaf

A **subsheaf** of a sheaf $F$ is a subpresheaf $A \subseteq F$ that is a sheaf, that is, a closed subpresheaf (@lem:shfs-closed-sub). In this section $\operatorname{Sub}(F)$ is the set of the subsheaves of $F$. For a subpresheaf $A \subseteq F$, let
$$ \overline{A}(c) = \{ x \in F(c) \ : \ \chi_A(x) \in J(c) \} . $$
So $x \in \overline{A}(c)$ if $x$ is locally in $A$: its restrictions along some covering sieve lie in $A$.

::: proposition prop:shfs-subsheaves (The lattice of subsheaves) {lean="none: Mathlib has the sheafification of a subpresheaf as CategoryTheory.Subfunctor.sheafify, and this chapter has no Lean ties"}
Let $F$ be a sheaf on a site $(\mathcal{C}, J)$.

1. For a subpresheaf $A \subseteq F$, $\overline{A}$ is the smallest subsheaf of $F$ that contains $A$, and $\overline{A} \cong \mathbf{a} A$.
2. $\operatorname{Sub}(F)$ is a complete lattice. The meet of a family is its intersection, and the join of $(A_i)_i$ is $\overline{\bigcup_i A_i}$. The least element is $\overline{\varnothing}$.
3. $A \wedge \bigvee_i B_i = \bigvee_i (A \wedge B_i)$ in $\operatorname{Sub}(F)$. So $\operatorname{Sub}(F)$ is a Heyting algebra, and for subsheaves $A$ and $B$ the implication $A \Rightarrow B$ is the implication of subpresheaves of @prop:pshf-implication.
:::

::: proof
1. If $x \in \overline{A}(c)$, then $\chi_A(x \cdot f) = f^* \chi_A(x)$ covers, so $\overline{A}$ is a subpresheaf. It contains $A$, since $\chi_A(x)$ is maximal for $x \in A(c)$. It is closed in $F$: let $R = \chi_{\overline{A}}(x)$ cover $c$. For $f \in R$, $x \cdot f \in \overline{A}$, so $f^* \chi_A(x) = \chi_A(x \cdot f)$ covers. By transitivity, $\chi_A(x)$ covers, and $x \in \overline{A}(c)$. By @lem:shfs-closed-sub, $\overline{A}$ is a sheaf. If $A \subseteq B$ with $B$ a subsheaf and $x \in \overline{A}(c)$, then $\chi_B(x) \supseteq \chi_A(x)$ covers, so $x \in B(c)$. Finally, the inclusion $A \to \overline{A}$ is injective and locally surjective. By @prop:shfs-local-iso, $\mathbf{a} A \cong \mathbf{a} \overline{A} \cong \overline{A}$.

2. Let $A_i$ be subsheaves, and let $\chi_{\bigcap_i A_i}(x)$ cover. It lies in each $\chi_{A_i}(x)$, so these cover, and $x \in A_i$ for each $i$. So the intersection is closed, and it is the meet (@prop:pshf-sub-lattice). By part 1, $\overline{\bigcup_i A_i}$ is the least subsheaf that contains each $A_i$. For the empty family this is $\overline{\varnothing}$.

3. The join is monotone, so the right side is in the left side. Let $x \in A(c)$ lie in $\overline{\bigcup_i B_i}$. For $f$ in the covering sieve $\chi_{\bigcup_i B_i}(x)$, the element $x \cdot f$ lies in $A$ and in some $B_i$. So $\chi_{\bigcup_i (A \cap B_i)}(x)$ contains this covering sieve, and $x$ lies in the right side. By @prop:pshf-complete-heyting, $\operatorname{Sub}(F)$ is a Heyting algebra.

   The implication $I$ of $A$ and $B$ as subpresheaves is the largest subpresheaf $C$ with $C \cap A \subseteq B$. If $I$ is closed, it is also the largest such subsheaf. Let $\chi_I(x)$ cover $c$, and let $f \colon d \to c$ with $x \cdot f \in A$. For $g$ in the covering sieve $f^* \chi_I(x)$, we have $x \cdot fg \in I$ and $x \cdot fg \in A$, so $x \cdot fg \in B$. So $\chi_B(x \cdot f)$ covers, and $x \cdot f \in B$ since $B$ is closed. By @prop:pshf-implication, $x \in I(c)$.
:::

The least subsheaf $\overline{\varnothing}$ is the initial sheaf of Section 3.4, with one element at the stages that the empty sieve covers. So the negation $\neg A = A \Rightarrow \overline{\varnothing}$ in $\operatorname{Sub}(F)$ can differ from the negation of subpresheaves.

## Or is local

By part 2, $x$ lies in the join $A \vee B$ of two subsheaves if $x$ restricts into $A$ or into $B$ on each member of a covering sieve. Then $x$ need not lie in $A$ or in $B$.

::: example ex:shfs-union (A join that is larger than the union)
On the discrete space $X = \{p, q\}$, let $A$ be the subsheaf of $1$ with one element at $\varnothing$ and $\{p\}$ and none elsewhere. Let $B$ be the same for $q$. Both are closed: at $X$, $\chi_A$ is $\{ \varnothing, \{p\} \}$, which does not cover $X$. Their union has no element at $X$. Its closure has one, since $\chi_{A \cup B}$ at $X$ is the covering sieve $\{ \varnothing, \{p\}, \{q\} \}$. So $A \vee B = 1$, while $A \cup B \neq 1$.
:::

The same happens with functions on the line. In @fig:shfs-union, the sheaf is $C$, the continuous functions, and $A(U)$ and $B(U)$ are the functions $f$ with $f \ge -1$ and with $f \le 1$ on $U$. These are subsheaves, since the conditions are tested at points. The function $f(t) = t$ lies in neither, but it lies in $A$ on $(-1, \infty)$ and in $B$ on $(-\infty, 1)$, so it lies in $A \vee B$.

::: figure fig:shfs-union {fig=f10-shfs-union width=0.95}
The function $f(t) = t$ on the line, with the bands $f \ge -1$ and $f \le 1$ of the subsheaves $A$ and $B$. On $(-1, \infty)$ the graph lies in the band of $A$, and on $(-\infty, 1)$ it lies in the band of $B$. The two intervals cover the line, so $f \in A \vee B$. The program checks the two bounds on sample points of each interval.
:::

## Images and universal images

A map $\varphi \colon F \to G$ of sheaves gives three operations on subsheaves. For $B \in \operatorname{Sub}(G)$ let $\varphi^{-1}(B)(c) = \{ x : \varphi(x) \in B(c) \}$. For $A \in \operatorname{Sub}(F)$ let $\varphi(A)(c) = \{ \varphi(x) : x \in A(c) \}$, and let
$$ \begin{aligned} \exists_\varphi (A) &= \overline{\varphi(A)} , \\ \forall_\varphi(A)(c) &= \{ y \in G(c) : \varphi(x) = y \cdot f \text{ implies } x \in A(d), \text{ for all } f \colon d \to c \text{ and } x \in F(d) \} . \end{aligned} $$

::: proposition prop:shfs-quantifiers (Images and universal images) {lean="none: Mathlib has the image of a subpresheaf as CategoryTheory.Subfunctor.image, and this chapter has no Lean ties"}
Let $\varphi \colon F \to G$ be a map of sheaves. Then $\varphi^{-1}(B)$, $\exists_\varphi(A)$ and $\forall_\varphi(A)$ are subsheaves, and for $A \in \operatorname{Sub}(F)$ and $B \in \operatorname{Sub}(G)$,
$$ \exists_\varphi(A) \le B \iff A \le \varphi^{-1}(B) , \qquad \varphi^{-1}(B) \le A \iff B \le \forall_\varphi(A) . $$
So $\exists_\varphi \dashv \varphi^{-1} \dashv \forall_\varphi$.
:::

::: proof
*Inverse image.* We have $x \cdot f \in \varphi^{-1}(B)$ if and only if $\varphi(x) \cdot f \in B$, so $\chi_{\varphi^{-1}(B)}(x) = \chi_B(\varphi(x))$. This sieve is closed by @lem:shfs-closed-sub, so $\varphi^{-1}(B)$ is a subsheaf by the same lemma.

*Image.* $\varphi(A)$ is a subpresheaf, since $\varphi(x) \cdot f = \varphi(x \cdot f)$. By @prop:shfs-subsheaves, $\exists_\varphi(A)$ is the least subsheaf that contains $\varphi(A)$. So $\exists_\varphi(A) \le B$ says $\varphi(A) \subseteq B$, that is, $A \le \varphi^{-1}(B)$.

*Universal image.* Let $y \in \forall_\varphi(A)(c)$ and $g \colon e \to c$. If $\varphi(x) = (y \cdot g) \cdot f$, then $\varphi(x) = y \cdot gf$, so $x \in A$. Thus $\forall_\varphi(A)$ is a subpresheaf. It is closed: let $R = \chi_{\forall_\varphi(A)}(y)$ cover $c$, and let $\varphi(x) = y \cdot f$ with $x \in F(d)$. For $g$ in the covering sieve $f^* R$, the element $y \cdot fg$ lies in $\forall_\varphi(A)$, and $\varphi(x \cdot g) = y \cdot fg$. With the arrow $1$ in the definition, $x \cdot g \in A$. So $\chi_A(x)$ covers $d$, and $x \in A$ since $A$ is closed. So $y \in \forall_\varphi(A)(c)$.

For the adjunction, let $B \le \forall_\varphi(A)$ and $x \in \varphi^{-1}(B)(c)$. Then $\varphi(x) = \varphi(x) \cdot 1_c$ lies in $\forall_\varphi(A)$, so $x \in A$. Conversely, let $\varphi^{-1}(B) \le A$, let $y \in B(c)$, and let $\varphi(x) = y \cdot f$. Then $\varphi(x) \in B$, so $x \in \varphi^{-1}(B) \subseteq A$. Thus $y \in \forall_\varphi(A)$.
:::

The image needs a closure, and the universal image does not. In @ex:shfs-exp, the image of $\exp$ misses $z$ at $S^1$, but $\exists_{\exp}$ of the whole sheaf is the whole sheaf. In words, $y \in \exists_\varphi(A)$ says that $y$ comes from $A$ locally, and $y \in \forall_\varphi(A)$ says that each element over each restriction of $y$ lies in $A$. @exr:shfs-image computes the image of a map in two ways.

::: check chk:shfs-subsheaves
1. For the trivial topology, what are $\overline{A}$ and the join of subsheaves?
2. In @ex:shfs-union, what is $A \wedge B$, and what is $\neg A$ in $\operatorname{Sub}(1)$?
3. Let $\varphi \colon F \to 1$. What is $\forall_\varphi(A)$ at a stage $c$?
:::
