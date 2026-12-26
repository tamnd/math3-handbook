---
title: The universal property of Day convolution
---

A linear map is determined by the images of a basis. A functor on presheaves that keeps colimits is determined by its values on the representable ones. Does this also hold for monoidal functors?

## Presheaves

Let $\mathcal{A}$ be a small monoidal category. Apply @thm:cody-day to the monoidal category $\mathcal{A}^{\mathrm{op}}$. We get a product on presheaves,
$$ (V * W)(c) = \int^{a, b} \mathcal{A}(c, a \otimes b) \times V(a) \times W(b) , $$ {#eq:cody-day-presheaf}
and the Yoneda embedding $\mathsf{y} \colon \mathcal{A} \to [\mathcal{A}^{\mathrm{op}}, \mathsf{Set}]$ is a monoidal functor with $\mathsf{y}(a) * \mathsf{y}(b) \cong \mathsf{y}(a \otimes b)$, $u * v \mapsto u \otimes v$. For $x \in V(a)$ and $y \in W(b)$ the element $x * y$ lies in $(V * W)(a \otimes b)$, and morphisms act from the right. The formulas of the theorem become
$$ \alpha((x * y) * z) = (x * (y * z)) \, \alpha_{a, b, c} , \qquad \lambda(1_I * x) = x \lambda_a , \qquad \rho(x * 1_I) = x \rho_a . $$ {#eq:cody-presheaf-structure}

As an example, let $\mathcal{A} = \mathbb{N}$, and let $X$ be an object of a monoidal category $\mathcal{E}$ with coproducts that $\otimes$ keeps. The functor $n \mapsto X^{\otimes n}$ is monoidal: its structure maps are formal morphisms, so the diagrams for them commute (@cor:mlch-diagrams). It extends to sequences of sets by
$$ \widehat{F}(W) = \coprod_{n} W_n \cdot X^{\otimes n} , $$ {#eq:cody-power-series}
a power series in $X$ with sets as coefficients. By @eq:cody-cauchy-product, $\widehat{F}(V) \otimes \widehat{F}(W) \cong \widehat{F}(V * W)$.

## The theorem

::: theorem thm:cody-day-universal (Universal property of Day convolution)
Let $\mathcal{A}$ be a small monoidal category. Let $\mathcal{E}$ be a locally small, cocomplete monoidal category in which $\otimes$ keeps colimits in each variable.

1. Let $(F, \varphi, \varphi_0) \colon \mathcal{A} \to \mathcal{E}$ be a monoidal functor. Then $\widehat{F} = - \otimes_{\mathcal{A}} F$ is a monoidal functor $[\mathcal{A}^{\mathrm{op}}, \mathsf{Set}] \to \mathcal{E}$ that keeps colimits, and there is a monoidal isomorphism $F \cong \widehat{F} \circ \mathsf{y}$.
2. Restriction along $\mathsf{y}$ is an equivalence from the category of monoidal functors $[\mathcal{A}^{\mathrm{op}}, \mathsf{Set}] \to \mathcal{E}$ that keep colimits to the category of monoidal functors $\mathcal{A} \to \mathcal{E}$. The morphisms in both categories are the monoidal transformations.
:::

::: proof
*Notation.* For $x \in V(a)$ let $j_x \colon F(a) \to \widehat{F}(V) = \int^a V(a) \cdot F(a)$ be the structure map of the coend. The cowedge condition says $j_{x f} = j_x F(f)$ for $f \colon a' \to a$. For $t \colon V \to V'$ we have $\widehat{F}(t) j_x = j_{t(x)}$. Maps out of $\widehat{F}(V)$ are tested on the $j_x$. The functor $\widehat{F}$ keeps colimits by @prop:cody-tensor-hom.

*The structure maps.* Since $\otimes$ keeps colimits in each variable, $\widehat{F}(V) \otimes \widehat{F}(W)$ is the coend of $(V(a) \times W(b)) \cdot (F(a) \otimes F(b))$, with the structure maps $j_x \otimes j_y$. On the other side, by @thm:cody-fubini and @thm:cody-co-yoneda,
$$ \begin{aligned} \widehat{F}(V * W) &= \int^c \Bigl( \int^{a, b} \mathcal{A}(c, a \otimes b) \times V(a) \times W(b) \Bigr) \cdot F(c) \\ &\cong \int^{a, b} (V(a) \times W(b)) \cdot \int^c \mathcal{A}(c, a \otimes b) \cdot F(c) \\ &\cong \int^{a, b} (V(a) \times W(b)) \cdot F(a \otimes b) . \end{aligned} $$
The second line uses that $S \cdot -$ and $- \cdot F(c)$ keep coends. For the first functor this is rule 3 of @sec:cody-co-yoneda, and the second one is left adjoint to $\mathcal{E}(F(c), -)$ by @eq:cody-copower. The structure maps of this coend are $j_{x * y} \colon F(a \otimes b) \to \widehat{F}(V * W)$. So the isomorphisms $\varphi_{a, b}$ give an isomorphism $\widehat\varphi \colon \widehat{F}(V) \otimes \widehat{F}(W) \to \widehat{F}(V * W)$ with
$$ \widehat\varphi \, (j_x \otimes j_y) = j_{x * y} \, \varphi_{a, b} . $$ {#eq:cody-hat-phi}
It is natural in $V$ and $W$. Put $\widehat\varphi_0 = j_{1_I} \varphi_0 \colon I \to F(I) \to \widehat{F}(\mathsf{y}(I))$. The map $j_{1_a} \colon F(a) \to \widehat{F}(\mathsf{y}(a))$ is an isomorphism for each $a$, by @ex:cody-tensors.

*The axioms.* Compose both sides of @eq:mnct-lax-assoc with $(j_x \otimes j_y) \otimes j_z$. By @eq:cody-hat-phi and @eq:cody-presheaf-structure,
$$ \begin{aligned} \widehat{F}(\alpha) \, \widehat\varphi \, (\widehat\varphi \otimes 1) ((j_x \otimes j_y) \otimes j_z) &= \widehat{F}(\alpha) \, j_{(x * y) * z} \, \varphi (\varphi \otimes 1) = j_{x * (y * z)} \, F(\alpha) \varphi (\varphi \otimes 1) , \\ \widehat\varphi \, (1 \otimes \widehat\varphi) \, \alpha \, ((j_x \otimes j_y) \otimes j_z) &= \widehat\varphi \, (j_x \otimes j_{y * z}) (1 \otimes \varphi) \, \alpha = j_{x * (y * z)} \, \varphi (1 \otimes \varphi) \alpha . \end{aligned} $$
They agree, because $F$ is monoidal. For the left unit,
$$ \widehat{F}(\lambda) \, \widehat\varphi \, (\widehat\varphi_0 \otimes j_x) = \widehat{F}(\lambda) \, j_{1_I * x} \, \varphi (\varphi_0 \otimes 1) = j_x \, F(\lambda_a) \varphi (\varphi_0 \otimes 1) = j_x \lambda_{F(a)} = \lambda \, (1 \otimes j_x) . $$
The right unit is similar. So $\widehat{F}$ is a monoidal functor.

*The isomorphism.* Put $\kappa_a = j_{1_a} \colon F(a) \to \widehat{F}(\mathsf{y}(a))$. It is natural, since $\widehat{F}(\mathsf{y}(f)) j_{1_a} = j_f = j_{1_b} F(f)$ for $f \colon a \to b$. The map $\mathsf{y}(a) * \mathsf{y}(b) \to \mathsf{y}(a \otimes b)$ sends $1_a * 1_b$ to $1_{a \otimes b}$. So @eq:cody-hat-phi for $x = 1_a$ and $y = 1_b$ says that $\kappa$ is compatible with the structure maps, and the unit condition is the definition of $\widehat\varphi_0$. This proves part 1. It also shows that the functor in part 2 is essentially surjective.

*Fully faithful.* Let $L$ and $M$ be monoidal functors on $[\mathcal{A}^{\mathrm{op}}, \mathsf{Set}]$ that keep colimits, and $\tau \colon L \mathsf{y} \to M \mathsf{y}$ a monoidal transformation. For $x \in V(a)$ let $\hat x \colon \mathsf{y}(a) \to V$ be the map with $\hat x(1_a) = x$. By @thm:kan-density, $V$ is the colimit of the presheaves $\mathsf{y}(a)$ over the elements $x$, with the maps $\hat x$. The functor $L$ keeps this colimit. So there is exactly one map $\bar\tau_V \colon L(V) \to M(V)$ with $\bar\tau_V L(\hat x) = M(\hat x) \tau_a$ for all $x$. The maps $\bar\tau_V$ are natural in $V$, extend $\tau$, and are the only choice.

We show that $\bar\tau$ is monoidal. Consider the two maps $L(V) \otimes L(W) \to M(V * W)$ in @eq:mnct-transformation. The maps $L(\hat x) \otimes L(\hat y)$ are the structure maps of a colimit, because $\otimes$ and $L$ keep colimits. So it is enough to compare after these maps. By naturality we are in the case $V = \mathsf{y}(a)$, $W = \mathsf{y}(b)$. There $\mathsf{y}(a) * \mathsf{y}(b) \cong \mathsf{y}(a \otimes b)$, and $\tau$ is monoidal. The unit is $\mathsf{y}(I)$, so the unit condition for $\bar\tau$ is that for $\tau$.
:::

Brian Day found the convolution in 1970 [@day1970]. The universal property is due to Im and Kelly [@imkelly1986].

::: example ex:cody-free-monoid (The free monoid)
In @eq:cody-power-series let $W = E$ be the sequence $(1, 1, 1, \ldots)$. It is a monoid for $*$: each product $E_i \times E_j \to E_{i + j}$ is the only map to a set with one element. A monoidal functor sends monoids to monoids, so $\widehat{F}(E) = \coprod_n X^{\otimes n}$ is a monoid in $\mathcal{E}$. The product joins $X^{\otimes i} \otimes X^{\otimes j}$ to $X^{\otimes (i + j)}$. For $\mathcal{E} = \mathsf{Set}$ it is the monoid of words in the alphabet $X$, and for $\mathcal{E} = \mathsf{Vect}_K$ it is the tensor algebra of $X$.
:::

::: check chk:cody-universal
1. Let $\mathcal{E} = \mathsf{Set}$, and let $X$ have $3$ elements. How many elements has the part of degree $4$ of $\widehat{F}(E)$?
2. Where does the proof use that $\otimes$ keeps colimits in each variable?
3. Let $L$ be a lax monoidal functor on presheaves that keeps colimits, and let $L \circ \mathsf{y}$ be strong monoidal. Show that $L$ is strong monoidal.
:::
