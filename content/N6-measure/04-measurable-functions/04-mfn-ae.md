---
title: Almost everywhere
---

An integral does not see null sets. Change a function at countably many points of $\mathbb{R}$, and its Lebesgue integral will not change. So we want to treat two functions that agree outside a null set as the same function. This section shows when that is safe for measurability.

## Functions equal almost everywhere

Let $(X, \mathcal{A}, \mu)$ be a measure space. By @def:salg-null-set, $f = g$ $\mu$-almost everywhere when the set $\{f \ne g\}$ lies in a null set. With Lebesgue measure this is the [[almost-everywhere|almost everywhere]] of N3 (@def:leb-almost-everywhere). For example the Dirichlet function $\mathbf{1}_{\mathbb{Q}}$ is $0$ almost everywhere on $\mathbb{R}$, since $\mathbb{Q}$ is countable.

Equality a.e. is an equivalence relation. Only transitivity needs a word: if $f = g$ off a null set $Z_1$ and $g = h$ off a null set $Z_2$, then $f = h$ off $Z_1 \cup Z_2$, which is null. In the same way, $f_n \to f$ a.e. means that $f_n(x) \to f(x)$ for each $x$ outside a null set.

@ex:salg-not-complete showed the trouble: a function that is $0$ almost everywhere need not be measurable. The cure is a complete measure.

::: proposition prop:mfn-ae-change (Changes on a null set)
Let $(X, \mathcal{A}, \mu)$ be a complete measure space.

1. If $f : X \to \overline{\mathbb{R}}$ is measurable and $g = f$ a.e., then $g$ is measurable.
2. If $f_n$ are measurable and $f_n \to f$ a.e., then $f$ is measurable.
:::

::: proof
1. Let $Z$ be a null set that contains $\{f \ne g\}$. For each $t$,
$$ \{g > t\} = \big(\{f > t\} \setminus Z\big) \cup \big(\{g > t\} \cap Z\big) . $$
The first set is measurable. The second is a subset of the null set $Z$, so it is measurable since $\mu$ is complete.
2. Let $Z$ be a null set off which $f_n \to f$. The functions $f_n \mathbf{1}_{X \setminus Z}$ are measurable by @thm:mfn-operations, and they converge at each point to $f \mathbf{1}_{X \setminus Z}$. This limit is measurable by @thm:mfn-limits, and it is equal to $f$ off $Z$. Part 1 ends the proof.
:::

## Borel and Lebesgue measurable functions

On $\mathbb{R}$ there are two σ-algebras in play. A function $f : \mathbb{R} \to \mathbb{R}$ is Borel measurable when its sets $\{f > t\}$ are Borel sets, and it is a Lebesgue measurable function when they are [[lebesgue-measurable-set|Lebesgue measurable sets]] (@def:omeas-lebesgue-measure). Every Borel measurable function is Lebesgue measurable. Lebesgue measure is complete, so @prop:mfn-ae-change applies to it, and this is the main reason to use it.

The converse fails. By @exr:omeas-non-borel there is a Lebesgue measurable set $A$ of measure $0$ that is not a Borel set. Then $\mathbf{1}_A$ is Lebesgue measurable, and it is $0$ almost everywhere, but it is not Borel measurable. This is the only kind of difference, as the next result shows.

::: proposition prop:mfn-borel-version (A Borel function in each class)
Let $f : \mathbb{R} \to \mathbb{R}$ be Lebesgue measurable. Then there is a Borel measurable function $g$ with $f = g$ almost everywhere.
:::

::: proof
For each rational $q$, the set $\{f > q\}$ is Lebesgue measurable. By @cor:omeas-borel-modulo-null it is $B_q \cup N_q$ with $B_q$ a Borel set and $N_q$ in a Borel null set $Z_q$. Let $Z = \bigcup_q Z_q$, a Borel null set. Put $g = f$ off $Z$ and $g = 0$ on $Z$. Since $N_q \subseteq Z$, we have $\{f > q\} \setminus Z = B_q \setminus Z$. A point has $f(x) > t$ exactly when $f(x) > q$ for some rational $q > t$. So for real $t$,
$$ \{g > t\} = \bigcup_{q > t} \big(B_q \setminus Z\big) \ \cup \ \big(Z \text{ if } t < 0\big) , $$
where $q$ runs over the rationals. This is a Borel set, so $g$ is Borel measurable, and $\{f \ne g\} \subseteq Z$.
:::

So for questions of integrals, which do not see null sets, Borel and Lebesgue measurable functions are the same. The difference shows up in compositions. If $g$ is Borel measurable and $f$ is Lebesgue measurable, then $g \circ f$ is Lebesgue measurable by @prop:mfn-composition, but $f \circ g$ need not be (@exr:mfn-composition-lebesgue). This is why many books ask for Borel functions as the outer function of a composition.

::: check chk:mfn-ae
1. Let $f = \mathbf{1}_{\mathbb{Q}}$ and $g = \mathbf{1}_{\mathbb{Q} \cap [0, 1]} + 2 \cdot \mathbf{1}_{\{\sqrt 2\}}$ on $\mathbb{R}$. Are $f$ and $g$ equal Lebesgue almost everywhere? Are they equal $\delta_{\sqrt 2}$-almost everywhere?
2. Let $f_n(x) = x^n$ on $[0, 1]$. Find a function that is the limit of $f_n$ almost everywhere, and is continuous.
:::
