---
title: Copy and delete
---

In sets we can copy an element, $x \mapsto (x, x)$, and we can delete it. In vector spaces the formula $e_i \mapsto e_i \otimes e_i$ copies the vectors of one basis, but it does not copy their sums. For a random number the word "copy" is also delicate: the copy of one coin is not a second coin. Which categories have a good copy map for each object?

## Natural copying means products

By @prop:hpfm-set-comonoid the product of a category with finite products has a natural copy map. Fox proved a converse: if copying is natural, then the tensor product was a categorical product all along [@fox1976].

For the precise statement let $\mathcal{C}$ be a symmetric monoidal category. If $I$ is terminal, we write $\varepsilon_A \colon A \to I$ for the only morphism, and we have the two maps
$$ p = 1_A \otimes \varepsilon_B \colon A \otimes B \to A , \qquad q = \varepsilon_A \otimes 1_B \colon A \otimes B \to B , $$ {#eq:brcr-projections}
where the unit maps are left out.

::: theorem thm:brcr-fox (Fox's theorem)
For a symmetric monoidal category $\mathcal{C}$ the following are equivalent.

1. The unit object $I$ is terminal, and for all objects $A$ and $B$ the object $A \otimes B$ with the maps $p$ and $q$ of @eq:brcr-projections is a product of $A$ and $B$.
2. Each object $A$ has a cocommutative comonoid structure $(\Delta_A, \varepsilon_A)$ (@def:hpfm-comonoid) such that:
   - all morphisms $f \colon A \to B$ are morphisms of comonoids: $\Delta_B \circ f = (f \otimes f) \circ \Delta_A$ and $\varepsilon_B \circ f = \varepsilon_A$;
   - the structure is compatible with $\otimes$: $\varepsilon_{A \otimes B} = \varepsilon_A \otimes \varepsilon_B$ and $\Delta_{A \otimes B} = (1_A \otimes \sigma_{A, B} \otimes 1_B) \circ (\Delta_A \otimes \Delta_B)$;
   - the structure on $I$ is trivial: $\varepsilon_I = 1_I$ and $\Delta_I$ is the unit isomorphism $I \to I \otimes I$.

In this case $\Delta_A$ is the only morphism with $p \circ \Delta_A = 1_A = q \circ \Delta_A$.
:::

::: proof
*From 2 to 1.* The object $I$ is terminal. There is a morphism $\varepsilon_A \colon A \to I$, and each $f \colon A \to I$ satisfies $f = \varepsilon_I \circ f = \varepsilon_A$, by $\varepsilon_I = 1_I$ and the naturality of $\varepsilon$.

Let $f \colon T \to A$ and $g \colon T \to B$. We put $h = (f \otimes g) \circ \Delta_T$. By the naturality of $\varepsilon$ and the counit law
$$ p \circ h = (f \otimes (\varepsilon_B \circ g)) \circ \Delta_T = f \circ (1_T \otimes \varepsilon_T) \circ \Delta_T = f , $$
and in the same way $q \circ h = g$. For uniqueness we first compute
$$ \begin{aligned} (p \otimes q) \circ \Delta_{A \otimes B} &= (1_A \otimes \varepsilon_B \otimes \varepsilon_A \otimes 1_B) \circ (1_A \otimes \sigma_{A, B} \otimes 1_B) \circ (\Delta_A \otimes \Delta_B) \\ &= (1_A \otimes \varepsilon_A \otimes \varepsilon_B \otimes 1_B) \circ (\Delta_A \otimes \Delta_B) = 1_{A \otimes B} . \end{aligned} $$ {#eq:brcr-fox-key}
Here we used the compatibility of $\Delta$, then the naturality of $\sigma$ with $\sigma_{I, I} = 1$, and then the counit laws. Now let $k \colon T \to A \otimes B$ satisfy $p \circ k = f$ and $q \circ k = g$. The naturality of $\Delta$ for $k$ gives
$$ (f \otimes g) \circ \Delta_T = (p \otimes q) \circ (k \otimes k) \circ \Delta_T = (p \otimes q) \circ \Delta_{A \otimes B} \circ k = k . $$

*From 1 to 2.* A morphism into $A \otimes B$ is given by its two components, its composites with $p$ and $q$. Let $\Delta_A \colon A \to A \otimes A$ have the components $1_A$ and $1_A$. By @eq:brcr-projections these two conditions are the counit laws. So there is no other choice.

- *Naturality.* For $\varepsilon$ it holds since $I$ is terminal. For $f \colon A \to B$ we have $p \circ (f \otimes f) = f \circ p$ and $q \circ (f \otimes f) = f \circ q$. So $(f \otimes f) \circ \Delta_A$ and $\Delta_B \circ f$ both have the components $f$ and $f$.
- *Cocommutativity.* By naturality and @prop:brcr-unit, $p \circ \sigma_{A, B} = \sigma_{A, I} \circ (\varepsilon_A \otimes 1_B) = q$, where $\sigma_{I, B}$ is an identity when units are left out, and in the same way $q \circ \sigma_{A, B} = p$. So $\sigma_{A, A} \circ \Delta_A$ has the components $1_A$ and $1_A$.
- *Coassociativity.* A morphism into $A \otimes A \otimes A$ is given by three components, which we get if we delete two of the factors. For $(\Delta_A \otimes 1) \circ \Delta_A$ and for $(1 \otimes \Delta_A) \circ \Delta_A$ all three components are $1_A$, by the counit laws.
- *Compatibility.* We compose $(1 \otimes \sigma_{A, B} \otimes 1) \circ (\Delta_A \otimes \Delta_B)$ with $p$ for the object $A \otimes B$. This deletes the last two of the factors $A, B, A, B$. By the naturality of $\sigma$ the result is $(1_A \otimes \varepsilon_A) \Delta_A \otimes (1_B \otimes \varepsilon_B) \Delta_B = 1$. The same holds for $q$. So this map is $\Delta_{A \otimes B}$. The equations for $\varepsilon_{A \otimes B}$, $\varepsilon_I$ and $\Delta_I$ hold because their targets are terminal: $I \otimes I \cong I$.
:::

The step from 2 to 1 uses the counit laws, the naturality of both maps, the formula for $\Delta_{A \otimes B}$ and $\varepsilon_I = 1_I$. It does not use coassociativity or cocommutativity, so these two follow from the rest.

In $\mathsf{Vect}_K$ the space $V \otimes W$ is not the product of $V$ and $W$. So no choice of coalgebra structures on all vector spaces is natural and compatible.

## When copying is not natural

Now we keep the copy maps and give up one equation.

::: definition def:brcr-markov (Markov category)
A **Markov category** is a symmetric monoidal category in which each object $X$ has a cocommutative comonoid structure, written $\operatorname{copy}_X \colon X \to X \otimes X$ and $\operatorname{del}_X \colon X \to I$. This structure is compatible with $\otimes$ and trivial on $I$, as in part 2 of @thm:brcr-fox, and $\operatorname{del}$ is natural: $\operatorname{del}_Y \circ f = \operatorname{del}_X$ for each $f \colon X \to Y$. A morphism $f$ is *deterministic* if $\operatorname{copy}_Y \circ f = (f \otimes f) \circ \operatorname{copy}_X$.
:::

The definition is the one of [@fritz2020]. By Fox's theorem $\otimes$ is a categorical product with the maps @eq:brcr-projections exactly if all morphisms are deterministic.

::: example ex:brcr-coin (Finite sets and random maps)
The objects are the finite sets. A morphism $f \colon X \to Y$ is a matrix with entries $f(y \mid x) \ge 0$ and $\sum_y f(y \mid x) = 1$ for each $x$. The number $f(y \mid x)$ is the probability of $y$ if the input is $x$. The composite is the product of matrices. For $X = Y$ this is a [[stochastic-matrix|stochastic matrix]] (@def:stochastic-matrix). The tensor product of $X$ and $X'$ is $X \times X'$, and the entries are multiplied: $(f \otimes f')(y, y' \mid x, x') = f(y \mid x) \, f'(y' \mid x')$. The map $\operatorname{copy}$ sends $x$ to $(x, x)$ with probability 1, and $\operatorname{del}$ sends each $x$ to the one point of $I$. Deleting is natural because the columns add up to 1. The other equations hold because they hold for maps of sets.

A fair coin is the morphism $c \colon I \to \{h, t\}$ with the column $(\tfrac12, \tfrac12)$. In the order $hh, ht, th, tt$ we get
$$ \operatorname{copy} \circ c = (\tfrac12, \, 0, \, 0, \, \tfrac12) , \qquad (c \otimes c) \circ \operatorname{copy}_I = (\tfrac14, \, \tfrac14, \, \tfrac14, \, \tfrac14) . $$
On the left we throw one coin and write the result twice. On the right we throw two coins. So $c$ is not deterministic. Both distributions have the same components: if we delete one of the two results, a fair coin is left. So a joint distribution is not given by its two components, and $\otimes$ is not a categorical product.
:::

::: figure fig:brcr-copy {fig=f14-brcr-copy width=0.95}
Naturality of the copy map and its failure. Left: the equation for a deterministic $f$. The black dot is the copy map. Right: the two sides for a fair coin, as tables of the probabilities of $hh$, $ht$, $th$ and $tt$.
:::

::: check chk:brcr-copy
1. A coin has the column $(p, 1 - p)$. For which $p$ is it deterministic?
2. Which equation in part 2 of @thm:brcr-fox does the map $\Delta(e_i) = e_i \otimes e_i$ on $K^n$ violate for the morphism $e_1 \mapsto e_1 + e_2$, if we take such a structure on each space $K^n$?
3. In a Markov category, is $I$ terminal?
:::
