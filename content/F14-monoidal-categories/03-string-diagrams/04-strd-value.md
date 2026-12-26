---
title: The value of a diagram
---

In the category of vector spaces the product is not strict. What is then the value of the picture of @fig:strd-value, in which $g \colon () \to b$ stands above $f \colon a \, b \to c$, and a strand $c$ runs on the right? The first step must create a unit in $A \otimes C$, and there are two ways.

::: figure fig:strd-value {fig=f14-strd-value width=0.95}
One picture and two choices of brackets. Left: a box $g$ with no strand above it, the box $f$, and a strand $c$. Right: two composites for this picture. The left route puts the unit next to $A$, and the right route puts it next to $C$. The arrows without $X_f$ or $X_g$ are formal isomorphisms, so both routes give the same morphism.
:::

Let $\mathcal{C}$ be a monoidal category. In this section $r(p)$ is the normal form of a word $p$, with all brackets on the right (@def:mlch-word). For objects $X_a$ and a bracketed word $v$ the object $v(X)$ is the product of the $X_a$ with the brackets and units of $v$. An assignment $X$ of $\Sigma$ in $\mathcal{C}$ now has an object $X_a$ for each letter and a morphism $X_f \colon r(s(f))(X) \to r(t(f))(X)$ for each box $f$. For $f \colon a \, b \to c$ this is $X_a \otimes X_b \to X_c$, and for $g \colon () \to b$ it is $I \to X_b$.

A *bracketed form* of a layer $(u, f, v)$ is a bracketed word $z$ in the letters of $S$ and one new letter $\bullet$, whose plain word is $u \bullet v$. For a bracketed word $y$ let $z[y]$ be $z$ with $y$ in the place of $\bullet$. The *step* of this form is the morphism $z[X_f] \colon z[r(s(f))](X) \to z[r(t(f))](X)$ that is $X_f$ at the place of $\bullet$ and the identity at all other places. For $z = (a \otimes \bullet) \otimes c$ the step is $(1 \otimes X_f) \otimes 1$.

::: definition def:strd-bracketed (Bracketed composite)
Let $d \colon p \to q$ be a diagram with the layers $l_1, \dots, l_n$, and let $v$ and $w$ be bracketed words with the plain words $p$ and $q$. A *bracketed composite* of $d$ from $v$ to $w$ is a morphism $v(X) \to w(X)$ of the form
$$ c_n \circ z_n[X_{f_n}] \circ c_{n-1} \circ \dots \circ c_1 \circ z_1[X_{f_1}] \circ c_0 , $$
where $z_i$ is a bracketed form of the layer $l_i$ and each $c_i$ is a formal isomorphism between the words that stand before and after it. For $n = 0$ it is a formal isomorphism $c_0$.
:::

Such composites exist: take any forms $z_i$, and the formal isomorphisms $c_i$ from @thm:mlch-coherence.

::: theorem thm:strd-value (A diagram has one value)
Let $X$ be an assignment of $\Sigma$ in a monoidal category $\mathcal{C}$. Let $d \colon p \to q$ be a diagram, and let $v$ and $w$ be bracketed words with $\bar v = p$ and $\bar w = q$.

1. All bracketed composites of $d$ from $v$ to $w$ are equal. We call this morphism the *value* $d_{v, w}(X) \colon v(X) \to w(X)$.
2. If $d \sim d'$, then $d_{v, w}(X) = d'_{v, w}(X)$.
3. For $e \colon q \to q'$ and $h \colon x \to y$, and bracketed words $w'$, $v_1$, $w_1$ for $q'$, $x$ and $y$,
$$ (e \circ d)_{v, w'}(X) = e_{w, w'}(X) \circ d_{v, w}(X) , \qquad (d \otimes h)_{v \otimes v_1, \, w \otimes w_1}(X) = d_{v, w}(X) \otimes h_{v_1, w_1}(X) . $$
:::

::: proof
We build a strict monoidal category from the objects $X_a$. @thm:strd-free gives $d$ a value there, and we compare each bracketed composite with it.

*A strict category.* Let $\mathcal{C}_X$ have the words $p \in S^*$ as objects. A morphism $p \to q$ in $\mathcal{C}_X$ is a morphism $r(p)(X) \to r(q)(X)$ of $\mathcal{C}$, and composition is that of $\mathcal{C}$. Let $c_{p, q} \colon r(p) \otimes r(q) \to r(p \, q)$ be the formal isomorphism, which is unique by @thm:mlch-coherence. We write it also for its value in $\mathcal{C}$. Set $p \otimes q = p \, q$, and for $h \colon p \to p'$ and $k \colon q \to q'$ in $\mathcal{C}_X$
$$ h \mathbin{\underline{\otimes}} k = c_{p', q'} \circ (h \otimes k) \circ c_{p, q}^{-1} . $$
This is a functor by the interchange law of $\mathcal{C}$, since $c_{p', q'}^{-1} \circ c_{p', q'} = 1$ in the middle of a composite. It is strictly associative: for a third morphism $l$ the two products are $(h \otimes k) \otimes l$ and $h \otimes (k \otimes l)$, each between two formal isomorphisms. By naturality of $\alpha$ these two differ by associators only, and formal isomorphisms between the same words are equal by @thm:mlch-coherence. In the same way $h \mathbin{\underline{\otimes}} 1_{()} = h$ follows from the naturality of $\rho$, because $c_{p, ()} = \rho$, and $1_{()} \mathbin{\underline{\otimes}} h = h$ from that of $\lambda$. So $\mathcal{C}_X$ is a strict monoidal category.

*The strict value.* The letters $a$ as objects of $\mathcal{C}_X$, and the morphisms $X_f \colon s(f) \to t(f)$ of $\mathcal{C}_X$, are an assignment of $\Sigma$ in $\mathcal{C}_X$. By @thm:strd-free there is a strict monoidal functor $D \colon \mathcal{D}(\Sigma) \to \mathcal{C}_X$ with $D(p) = p$ and $D(f) = X_f$. The morphism $D(d) \colon r(p)(X) \to r(q)(X)$ depends only on the class of $d$. For a layer, $D(u, f, v) = 1_u \mathbin{\underline{\otimes}} X_f \mathbin{\underline{\otimes}} 1_v$. By definition this is $1 \otimes (X_f \otimes 1)$ on the word $r(u) \otimes (\bullet \otimes r(v))$, between two formal isomorphisms.

*Comparison for one layer.* Let $z$ be a bracketed form of $(u, f, v)$. The words $z$ and $r(u) \otimes (\bullet \otimes r(v))$ over the letters $S \cup \{\bullet\}$ have the same plain word $u \bullet v$. So there is a formal isomorphism between them, and it is natural in the object at the place of $\bullet$ (@cor:mlch-diagrams). Naturality at the morphism $X_f$ says that $z[X_f]$ is $1 \otimes (X_f \otimes 1)$ between two formal isomorphisms. If we put the words $r(s(f))$ or $r(t(f))$ in the place of $\bullet$, a formal isomorphism stays formal. So $z[X_f] = k' \circ D(u, f, v) \circ k$ with formal isomorphisms $k$ and $k'$.

*Conclusion.* Insert this in the composite of @def:strd-bracketed for each layer. Between two neighbouring morphisms $D(l_i)$ and $D(l_{i+1})$ stands a composite of formal isomorphisms from $r(p_i)$ to $r(p_i)$, where $p_i$ is the word between the two layers. By @thm:mlch-coherence it is the identity. What remains is
$$ c' \circ D(l_n) \circ \dots \circ D(l_1) \circ c = c' \circ D(d) \circ c , $$ {#eq:strd-value-formula}
with the formal isomorphisms $c \colon v \to r(p)$ and $c' \colon r(q) \to w$. Again they are unique. So the right side of @eq:strd-value-formula depends only on $v$, $w$ and the class of $d$. This proves parts 1 and 2.

For part 3, a bracketed composite of $d$ from $v$ to $w$, followed by one of $e$ from $w$ to $w'$, is one of $e \circ d$. The morphism $d_{v, w}(X) \otimes h_{v_1, w_1}(X)$ is $(1 \otimes h_{v_1, w_1}(X)) \circ (d_{v, w}(X) \otimes 1)$. If we write out both factors, each step gets one more factor $v_1$ on the right or $w$ on the left. So this is a bracketed composite of $d \otimes h$.
:::

The units enter through the words. If a box has an empty source, then $r(s(f)) = I$, and a formal isomorphism with $\lambda^{-1}$ or $\rho^{-1}$ creates this unit.

::: example ex:strd-three-values (One picture in three categories)
Let $f \colon a \to ()$ stand above $g \colon () \to b$, as in @ex:strd-cup. The value is $X_g \circ X_f \colon X_a \to I \to X_b$.

1. In $(\mathsf{Vect}_K, \otimes, K)$ the box $f$ is a linear form and $g$ is a vector $y = X_g(1)$. The value is $x \mapsto X_f(x) \, y$, a linear map of rank at most 1.
2. In $(\mathsf{Set}, \times, 1)$ there is one map $X_a \to 1$, and $g$ is an element $y$ of $X_b$. The value is the constant map $y$.
3. In $\mathsf{Set}$ with the disjoint union, the unit is $\emptyset$ (@ex:mnct-union). A map $X_a \to \emptyset$ exists only for $X_a = \emptyset$, and then the value is the empty map.
:::

## Soundness and completeness

Two diagrams are *parallel* if they have the same source and the same target.

::: corollary cor:strd-sound (Equations between pictures are true)
Let $X$ be an assignment of $\Sigma$ in a monoidal category $\mathcal{C}$. Let $R$ be a set of pairs $(d_i, e_i)$ of parallel diagrams that have the same values under $X$. Suppose that we come from a diagram $d$ to a diagram $d'$ by finitely many steps, and each step is an interchange move or replaces neighbouring layers $x \cdot d_i \cdot y$ by $x \cdot e_i \cdot y$ or back. Then $d_{v, w}(X) = d'_{v, w}(X)$ for all bracketed words $v$ and $w$ of the source and the target.
:::

::: proof
By @eq:strd-value-formula it is enough to show $D(d) = D(d')$ for the strict functor $D$ of the proof of @thm:strd-value. A move does not change $D(d)$. By assumption $D(d_i) = D(e_i)$, so $D(x \cdot d_i \cdot y) = 1_x \mathbin{\underline{\otimes}} D(d_i) \mathbin{\underline{\otimes}} 1_y = D(x \cdot e_i \cdot y)$. The layers above and below give the same factors on both sides.
:::

::: corollary cor:strd-complete (The move finds all general equations)
Let $d$ and $e$ be parallel diagrams over $\Sigma$. If they have the same value for each assignment of $\Sigma$ in each strict monoidal category, then $d \sim e$.
:::

::: proof
The category $\mathcal{D}(\Sigma)$ is strict by @thm:strd-free. Take in it the assignment $X_a = a$ and $X_f = f$. The identity functor of $\mathcal{D}(\Sigma)$ is strict monoidal and sends $a$ to $X_a$ and $f$ to $X_f$. By the uniqueness in @thm:strd-free it gives the values, so the value of $d$ is the class of $d$. Equal values mean equal classes, and this is $d \sim e$.
:::

One category may not be enough here. In $\mathsf{Set}$ with $\times$ any two boxes $a \to ()$ have the same value, but two different boxes are not equivalent.

::: check chk:strd-value
1. Write a bracketed composite for the picture with $i \colon () \to a$ to the right of a strand $a$, followed by $m \colon a \, a \to a$. Which unit map does it contain?
2. Let $f \colon a \to a$. Is there an assignment for which $f \circ f$ and $f$ have the same value? Does $f \circ f \sim f$ follow?
3. Why does @cor:strd-complete need only strict monoidal categories in its hypothesis?
:::
