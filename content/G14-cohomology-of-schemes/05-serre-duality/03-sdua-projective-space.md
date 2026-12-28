---
title: Duality on projective space
---

## A class moves cohomology

Let $\alpha \in \operatorname{Ext}^1(\mathcal{F}, \mathcal{G})$ belong to an extension $0 \to \mathcal{G} \to \mathcal{E} \to \mathcal{F} \to 0$. The connecting maps $H^j(\mathcal{F}) \to H^{j+1}(\mathcal{G})$ raise the degree by $1$. In the same way a class of degree $i$ raises the degree by $i$. We define this map for all $i$ at once.

Let $X$ be a ringed space, $\mathcal{F}$ and $\mathcal{G}$ two $\mathcal{O}_X$-modules, $\varepsilon : \mathcal{F} \to \mathcal{I}^\bullet$ and $\mathcal{G} \to \mathcal{J}^\bullet$ injective resolutions, and $\alpha \in \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G})$. The class $\alpha$ is given by a morphism $a : \mathcal{F} \to \mathcal{J}^i$ with $da = 0$. By @thm:resl-comparison there are morphisms $a^j : \mathcal{I}^j \to \mathcal{J}^{i+j}$ with $a^0\varepsilon = a$ and $da^j = a^{j+1}d$, and any two choices are homotopic. A change of $a$ by $d \circ b$ with $b : \mathcal{F} \to \mathcal{J}^{i-1}$ gives homotopic morphisms too. So $\alpha$ gives a well-defined map
$$ \alpha_\ast : H^j(X, \mathcal{F}) \to H^{i+j}(X, \mathcal{G}) , \qquad [s] \mapsto [a^j(s)] \quad \text{for } s \in \Gamma(X, \mathcal{I}^j) , \ ds = 0 . $$ {#eq:sdua-action}
It is additive in $\alpha$. For $i = 0$ it is the usual map. For $\varphi : \mathcal{F}' \to \mathcal{F}$ we have $(\varphi^\ast\alpha)_\ast = \alpha_\ast \circ \varphi_\ast$. With connecting maps it agrees up to a sign.

::: lemma lem:sdua-product (Connecting maps and products) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $0 \to \mathcal{K} \to \mathcal{E} \to \mathcal{F} \to 0$ be an exact sequence of $\mathcal{O}_X$-modules. Let $\alpha \in \operatorname{Ext}^i_X(\mathcal{K}, \mathcal{G})$ and $\beta \in H^j(X, \mathcal{F})$, with the connecting images $\partial\alpha \in \operatorname{Ext}^{i+1}_X(\mathcal{F}, \mathcal{G})$ and $\delta\beta \in H^{j+1}(X, \mathcal{K})$. Then $(\partial\alpha)_\ast(\beta) = (-1)^{j+1}\alpha_\ast(\delta\beta)$ in $H^{i+j+1}(X, \mathcal{G})$.
:::

::: proof
By part 2 of @thm:resl-horseshoe there are injective resolutions with $0 \to \mathcal{I}_K^\bullet \to \mathcal{I}_E^\bullet \to \mathcal{I}_F^\bullet \to 0$ exact and $\mathcal{I}_E^j = \mathcal{I}_K^j \oplus \mathcal{I}_F^j$ in each degree. Let $a^j : \mathcal{I}_K^j \to \mathcal{J}^{i+j}$ belong to $\alpha$. Let $\tilde a^j : \mathcal{I}_E^j \to \mathcal{J}^{i+j}$ be $a^j$ on the first summand and $0$ on the second. Then $c^j = d\tilde a^j - \tilde a^{j+1}d$ is $0$ on $\mathcal{I}_K^j$, so it is a morphism $\mathcal{I}_F^j \to \mathcal{J}^{i+j+1}$, and $c^{j+1}d = d\tilde a^{j+1}d = -dc^j$. So the morphisms $(-1)^jc^j$ commute with $d$.

The restriction of $\tilde a^0$ to $\mathcal{E}$ extends $a$, and its image under $d$ is $c^0$, restricted to $\mathcal{F}$. So $\partial\alpha$ is given by $c^0|_{\mathcal{F}}$, and $(\partial\alpha)_\ast$ is given by $(-1)^jc^j$. Let $s \in \Gamma(X, \mathcal{I}_F^j)$ be a cocycle for $\beta$, and lift it to $(0, s) \in \Gamma(X, \mathcal{I}_E^j)$. Then $\delta\beta$ is the class of $d(0, s) \in \Gamma(X, \mathcal{I}_K^{j+1})$, and
$$ (-1)^jc^j(s) = (-1)^j\bigl(d\tilde a^j(0, s) - \tilde a^{j+1}d(0, s)\bigr) = (-1)^{j+1}a^{j+1}(d(0, s)) . \qquad \square $$
:::

## The theorem

Let $k$ be a field, $P = \mathbb{P}^n_k$ and $\omega = \omega_P \cong \mathcal{O}(-n-1)$. By @prop:cpsp-trace there is a canonical isomorphism $t : H^n(P, \omega) \to k$, the trace. For $n = 0$ it is the identity of $k$. We write $V^\vee$ for the dual of a vector space $V$ over $k$.

::: theorem thm:sdua-projective-space (Duality on projective space) {lean="none: not in Mathlib at the pinned version"}
Let $k$ be a field, $n \geq 0$, $P = \mathbb{P}^n_k$, and let $\mathcal{F}$ be a coherent sheaf on $P$.

1. For $0 \leq i \leq n$ the pairing
$$ \operatorname{Ext}^i_P(\mathcal{F}, \omega) \times H^{n-i}(P, \mathcal{F}) \to k , \qquad (\alpha, \beta) \mapsto t(\alpha_\ast(\beta)) $$ {#eq:sdua-projective-space}
is a perfect pairing of vector spaces of finite dimension.

2. For $i > n$ we have $\operatorname{Ext}^i_P(\mathcal{F}, \omega) = 0$.
:::

::: proof
The pairing gives linear maps $D^i_{\mathcal{F}} : \operatorname{Ext}^i_P(\mathcal{F}, \omega) \to H^{n-i}(P, \mathcal{F})^\vee$, natural in $\mathcal{F}$. The spaces $H^{n-i}(P, \mathcal{F})$ have finite dimension by @thm:sfin-serre. So for part 1 we show that $D^i_{\mathcal{F}}$ is bijective. If $n = 0$, then $\mathcal{F}$ is a vector space of finite dimension, and both parts follow from the definitions. Let $n \geq 1$.

*The case $i = 0$.* For $\mathcal{F} = \mathcal{O}(m)$ the pairing is $H^0(\omega(-m)) \times H^n(\mathcal{O}(m)) \to k$, and it is perfect by @thm:cpsp-pairing. So $D^0$ is bijective for finite sums of sheaves $\mathcal{O}(m)$. By @cor:qcoh-graded-presentation each $\mathcal{F}$ has a presentation $\mathcal{E}_1 \to \mathcal{E}_0 \to \mathcal{F} \to 0$ by such sums. The functor $\operatorname{Hom}(-, \omega)$ is left exact. The functor $H^n(P, -)$ is right exact on coherent sheaves, because $H^{n+1}$ is $0$ by @cor:cech-bound. So $H^n(P, -)^\vee$ is left exact too. The five lemma (@thm:chcx-five) for the two rows
$$ \begin{array}{ccccccc} 0 & \to & \operatorname{Hom}(\mathcal{F}, \omega) & \to & \operatorname{Hom}(\mathcal{E}_0, \omega) & \to & \operatorname{Hom}(\mathcal{E}_1, \omega) \\ 0 & \to & H^n(\mathcal{F})^\vee & \to & H^n(\mathcal{E}_0)^\vee & \to & H^n(\mathcal{E}_1)^\vee \end{array} $$
with the vertical maps $D^0$ shows that $D^0_{\mathcal{F}}$ is bijective.

*The step to $i \geq 1$.* By @thm:qcoh-serre there is an onto morphism $\mathcal{E} = \mathcal{O}(-m)^r \to \mathcal{F}$ with $m \geq 1$. Let $\mathcal{K}$ be its kernel. For $i \geq 1$ we have $\operatorname{Ext}^i(\mathcal{E}, \omega) = H^i(\omega(m))^r = 0$ by @thm:cpsp-cohomology and @cor:cech-bound. For $1 \leq i \leq n$ we also have $H^{n-i}(\mathcal{E}) = 0$, because $n - i < n$ and $-m < 0$. So the rows of the diagram
$$ \begin{array}{ccccccc} \operatorname{Ext}^{i-1}(\mathcal{E}, \omega) & \to & \operatorname{Ext}^{i-1}(\mathcal{K}, \omega) & \to & \operatorname{Ext}^i(\mathcal{F}, \omega) & \to & 0 \\ H^{n-i+1}(\mathcal{E})^\vee & \to & H^{n-i+1}(\mathcal{K})^\vee & \to & H^{n-i}(\mathcal{F})^\vee & \to & 0 \end{array} $$
are exact for $1 \leq i \leq n$. The vertical maps are $D^{i-1}_{\mathcal{E}}$, $D^{i-1}_{\mathcal{K}}$ and $D^i_{\mathcal{F}}$. The left square commutes, and the right one commutes up to a sign by @lem:sdua-product. If $D^{i-1}$ is bijective for all coherent sheaves, then $D^i_{\mathcal{F}}$ is bijective. This proves part 1 by induction.

*The degrees $i > n$.* The upper row is exact for all $i \geq 1$. For $i = n + 1$ the group $\operatorname{Ext}^n(\mathcal{K}, \omega)$ is dual to $H^0(\mathcal{K}) \subseteq H^0(\mathcal{E}) = 0$, so $\operatorname{Ext}^{n+1}(\mathcal{F}, \omega) = 0$ for all coherent $\mathcal{F}$. For $i > n + 1$ the row gives $\operatorname{Ext}^i(\mathcal{F}, \omega) \cong \operatorname{Ext}^{i-1}(\mathcal{K}, \omega)$, which is $0$ by induction. $\square$
:::

For $\mathcal{F}$ locally free the theorem says that $H^i(P, \mathcal{F}^\vee \otimes \omega)$ and $H^{n-i}(P, \mathcal{F})$ are dual, and for $\mathcal{F} = \mathcal{O}(m)$ it is @cor:cpsp-duality again. The gain is that $\mathcal{F}$ may be the structure sheaf of a subscheme.

::: example ex:sdua-quartic-again (The quartic table a second time)
Let $C \subset P = \mathbb{P}^2_k$ be the zero scheme of a form $f$ of degree $d \geq 1$. The resolution $0 \to \mathcal{O}(-d) \xrightarrow{f} \mathcal{O} \to \mathcal{O}_C \to 0$ and part 4 of @prop:sdua-ext-rules give
$$ \mathcal{E}xt^1(\mathcal{O}_C, \omega) = \mathcal{O}_C(d - 3) , \qquad \mathcal{E}xt^i(\mathcal{O}_C, \omega) = 0 \text{ for } i \neq 1 . $$
So the spectral sequence has one row, and $\operatorname{Ext}^{1+p}_P(\mathcal{O}_C(m), \omega) = H^p(C, \mathcal{O}_C(d - 3 - m))$. By @thm:sdua-projective-space this space is dual to $H^{1-p}(C, \mathcal{O}_C(m))$. For $d = 4$ and $p = 0$ this is @eq:sdua-quartic, now with a pairing behind the numbers.
:::

The example shows how to pass to a subscheme $X$ of codimension $r$. The sheaf $\mathcal{E}xt^r(\mathcal{O}_X, \omega_P)$ takes the place of $\omega$. If the other $\operatorname{Ext}$ sheaves vanish, as they do here, the duality of $P$ goes over to $X$ in all degrees.

::: check chk:sdua-projective-space

1. Let $Z \subset \mathbb{P}^n_k$ be a finite set of $s$ rational points. Find the dimensions of $\operatorname{Ext}^i(\mathcal{O}_Z(m), \omega)$ for all $i$ and $m$ from the theorem, and once more from @prop:sdua-ext-affine for $n = 2$.
2. Where does the proof of the step to $i \geq 1$ fail if we take $m = 0$?
3. Let $L \subset \mathbb{P}^3_k$ be a line. Which of the sheaves $\mathcal{E}xt^i(\mathcal{O}_L, \omega)$ is not $0$? Use the Koszul complex, and find the sheaf.
:::
