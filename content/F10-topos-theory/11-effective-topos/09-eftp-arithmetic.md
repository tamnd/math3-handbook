---
title: Arithmetic in the realizability topos
---

The topos $\mathsf{RT}(\mathbb{A})$ has a natural numbers object, and its arithmetic is Kleene's realizability. Here we prove this and use it: the maps $N \to N$ are the functions that a program computes, and excluded middle fails for a predicate on $U$. As before, $\mathbb{A}$ is a nontrivial partial combinatory algebra.

We often use the following form of part 5 of @prop:eftp-programs, by induction on $n$. Let $\Theta(n) \subseteq \mathbb{A}$ for each $n$. If $a \in \Theta(0)$, and $f \, \overline{n} \, b \in \Theta(n + 1)$ for all $n$ and all $b \in \Theta(n)$, then $\mathsf{r} \, a \, f \, \overline{n} \in \Theta(n)$ for all $n$.

::: proposition prop:eftp-numbers (Natural numbers) {lean="none: this chapter has no Lean ties"}
In $\mathsf{RT}(\mathbb{A})$, the object $I N$ with the point $0$ and the map $\operatorname{succ}$, both images of maps of assemblies, is a natural numbers object in the sense of @def:etop-nno.
:::

::: proof
We write $N$ for $I N$. The function $n \mapsto n + 1$ is tracked by $\operatorname{succ}$, and the point $0$ by $\mathsf{k} \, \overline{0}$. Let $(X, \delta)$ be an object, $P : 1 \to X$ and $F : X \to X$ functional. Write $P(x)$ for $P(\ast, x)$. Define predicates $H_n$ on $X$ by $H_0 = P$ and $H_{n+1}(x) = \exists x' \, (H_n(x') \wedge F(x', x))$, and put $H(n, x) = \{ \mathsf{p} \, \overline{n} \, a : a \in H_n(x) \}$.

*$H$ is functional $N \to X$.* Each law asks, for all $n$ at once, for one element that takes $\overline{n}$ and a realizer about $H_n$. We get it from the induction form above: the laws of $P$ give $\Theta(0)$, and those of $F$ give the step. For instance, for single-valuedness let $\Theta(n)$ be the set of the $c$ with $c \, a \, a' \in \delta(x, x')$ for all $a \in H_n(x)$ and $a' \in H_n(x')$. Single-valuedness of $P$ gives an element $a_0$ of $\Theta(0)$. For the step, from $H_n(y) \wedge F(y, x)$ and $H_n(y') \wedge F(y', x')$, an element $b \in \Theta(n)$ gives $\delta(y, y')$. Extensionality of $F$ gives $F(y, x')$, and single-valuedness of $F$ gives $\delta(x, x')$. These steps are uniform in $n$, so they define $f$ with $f \, \overline{n} \, b \in \Theta(n+1)$. A realizer of $H(n, x) \wedge H(n, x')$ is $w = \mathsf{p} \, (\mathsf{p} \, \overline{n} \, a) \, (\mathsf{p} \, \overline{n} \, a')$. So $\lambda^* w . \, \mathsf{r} \, a_0 \, f \, (\mathsf{p}_0 (\mathsf{p}_0 w)) \, (\mathsf{p}_1 (\mathsf{p}_0 w)) \, (\mathsf{p}_1 (\mathsf{p}_1 w))$ realizes single-valuedness of $H$. Strictness, extensionality and totality go the same way; for totality, $\Theta(n) = \bigcup_x H_n(x)$.

*Equations.* $H \circ 0 \dashv\vdash P$ and $H \circ \operatorname{succ} \dashv\vdash F \circ H$ hold by the definition of $H_{n+1}$; the realizers add or remove the tag $\overline{n}$.

*Uniqueness.* Let $K : N \to X$ satisfy both equations, and let $\Theta(n)$ be the set of the $c$ with $c \, a \in H_n(x)$ for all $x$ and $a \in K(n, x)$. $K \circ 0 \dashv\vdash P$ gives an element of $\Theta(0)$. $K \circ \operatorname{succ} \dashv\vdash F \circ K$ turns a realizer of $K(n + 1, x)$, together with $\overline{n} \in E_N(n)$, into one of $\exists x' \, (K(n, x') \wedge F(x', x))$, and $b \in \Theta(n)$ then gives one of $H_{n+1}(x)$. So the induction form gives $K \vdash H$, and $K \dashv\vdash H$ by @lem:eftp-category.
:::

::: theorem thm:eftp-functions (Maps from numbers to numbers) {lean="none: this chapter has no Lean ties"}
The maps $N \to N$ in $\mathsf{RT}(\mathbb{A})$ are the functions $f : \mathbb{N} \to \mathbb{N}$ for which some $t \in \mathbb{A}$ has $t \, \overline{n} = \overline{f(n)}$ for all $n$.

1. In $\mathsf{Eff}$ these are the total computable functions.
2. In $\mathsf{RT}(\mathcal{P}(\mathbb{N}))$, for the graph model, these are all functions $\mathbb{N} \to \mathbb{N}$.
:::

::: proof
The first claim is fullness and faithfulness in @prop:eftp-assemblies-embed. In $\mathcal{K}_1$, the numeral $\overline{n}$ is a number that a program computes from $n$. A program finds $n$ from $\overline{n}$ by a search through $\overline{0}, \overline{1}, \dots$, which stops on numerals. So if $f$ is computable, so is $n \mapsto \overline{f(n)}$ on numerals, and fact 1 of @sec:eftp-algebras gives $t$. Conversely, $f(n)$ is found from $t \, \overline{n}$ by fact 2 and the search.

In the graph model, let $\gamma$ be the function $n \mapsto n + 1$. The element $c = \lambda^* x . \, \mathsf{r} \, \{0\} \, (\lambda^* m \, b . \, \Gamma_\gamma \, b) \, x$ has $c \, \overline{n} = \{ n \}$ by induction, by @thm:eftp-graph-model. Let $e = \{ \operatorname{cp}(2^j, m) : j \in \mathbb{N}, \ m \in \overline{j} \}$. As in that theorem, $e \cdot \{ j \} = \overline{j}$. So $t = \lambda^* x . \, e \, (\Gamma_f \, (c \, x))$ has $t \, \overline{n} = e \cdot \{ f(n) \} = \overline{f(n)}$.
:::

So two realizability toposes can have different maps $N \to N$. In $\mathsf{Eff}$ one can prove more: the internal form of Church's thesis holds, and each map $N^N \to N$ is continuous [@hyland1982; @vanoosten2008]. We do not prove these.

## Kleene's rules return

Let $\phi$ be a formula of arithmetic whose atomic formulas are relations $R \subseteq \mathbb{N}^k$. Interpret $R$ as the subobject of $N^k$ with the predicate $E(\vec{n})$ where $R(\vec{n})$ holds and $\varnothing$ elsewhere. For a sentence $\phi$ with parameters from $\mathbb{N}$ define $\rho(\phi) \subseteq \mathbb{A}$ by Kleene's rules: $\rho(R(\vec{n}))$ is $\mathbb{A}$ if $R(\vec{n})$ holds and $\varnothing$ if not, the connectives are those of @sec:eftp-tripos, and
$$ \rho(\exists m \, \phi(m)) = \{ \mathsf{p} \, \overline{m} \, b : b \in \rho(\phi(m)) \} , \qquad \rho(\forall m \, \phi(m)) = \{ c : c \, \overline{m} \in \rho(\phi(m)) \text{ for all } m \} . $$

::: proposition prop:eftp-arithmetic (Arithmetic is realizability) {lean="none: this chapter has no Lean ties"}
For each formula $\phi(\vec{x})$ of arithmetic, its meaning in $N^k$ is the subobject with predicate $\vec{n} \mapsto E(\vec{n}) \wedge \rho(\phi(\vec{n}))$. A sentence $\phi$ is valid in $\mathsf{RT}(\mathbb{A})$ exactly when $\rho(\phi) \ne \varnothing$.
:::

::: proof
By induction on $\phi$, with @lem:eftp-logic for each clause. For atomic formulas, the claim holds by the choice of meaning. For $\wedge$ and $\vee$ the two predicates agree up to the position of the realizer of $E(\vec{n})$. For $\Rightarrow$ the topos gives $E \wedge ((E \wedge \rho\phi) \Rightarrow (E \wedge \rho\psi))$; the realizer of $E(\vec{n})$ in hand moves between this and $E \wedge (\rho\phi \Rightarrow \rho\psi)$. For $\exists m$, $\exists_\pi$ gives the union over $m$ of $E(\vec{n}, m) \wedge \rho(\phi(\vec{n}, m))$, whose elements carry $\overline{m}$ as Kleene's rule asks. For $\forall m$, a realizer of $E(m) \Rightarrow \dots$ receives $\overline{m}$, the only realizer of $E(m)$, as Kleene's rule asks. For a sentence, $E = \mathbb{A}$ on $1$, and $\rho(\phi) \dashv\vdash \mathbb{A}$ exactly when $\rho(\phi)$ has an element $b$, as $\mathsf{k} \, b$ then realizes $\mathbb{A} \vdash \rho(\phi)$.
:::

::: example ex:eftp-parity (Even or odd)
The sentence $\forall n \, \exists m \, (n = 2m \vee n = 2m + 1)$ is valid. A realizer of it is
$$ \mathsf{r} \, (\mathsf{p} \, \overline{0} \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k})) \, \bigl( \lambda^* x \, y . \, \mathsf{p}_0 (\mathsf{p}_1 y) \, (\mathsf{p} \, (\mathsf{p}_0 y) \, (\mathsf{p} \, \mathsf{ff} \, \mathsf{k})) \, (\mathsf{p} \, (\operatorname{succ} (\mathsf{p}_0 y)) \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k})) \bigr) . $$
On $\overline{n}$ it returns $\mathsf{p} \, \overline{m} \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k})$ if $n = 2m$ and $\mathsf{p} \, \overline{m} \, (\mathsf{p} \, \mathsf{ff} \, \mathsf{k})$ if $n = 2m + 1$; here $\mathsf{k}$ realizes the true equation. The step reads the tag of the answer for $n$. Both branches have values, so no case construction is needed. The test `TestParity` runs it for $n < 8$, and @fig:eftp-opening shows the table.
:::

## A decider that does not exist

::: proposition prop:eftp-no-decider (Excluded middle fails) {lean="none: this chapter has no Lean ties"}
Let $D$ be the subobject of $U$ with predicate $D(a) = \{ a \}$ if $a \, a = \mathsf{ff}$ and $D(a) = \varnothing$ if not. Then $\neg \forall a \, (D(a) \vee \neg D(a))$ is valid in $\mathsf{RT}(\mathbb{A})$. So $\mathsf{RT}(\mathbb{A})$ is not Boolean. Yet $D(a) \vee \neg D(a)$ is valid for each single point $a$ of $U$.
:::

::: proof
No element $d$ has $d \, a \in \{ \mathsf{tt}, \mathsf{ff} \}$ for all $a$, with $d \, a = \mathsf{tt}$ exactly when $a \, a = \mathsf{ff}$. At $a = d$ this would give $d \, d = \mathsf{tt}$ exactly when $d \, d = \mathsf{ff}$, against $\mathsf{tt} \ne \mathsf{ff}$.

By @lem:eftp-logic, a realizer of $\forall a \, (D(a) \vee \neg D(a))$ gives an element $c$ such that $c \, b \, a$ realizes $D(a) \vee \neg D(a)$ in $U$, for all $b$ and $a$, since $E_U(a) = \{ a \}$. Its first part is $\mathsf{tt}$ when $D(a) \ne \varnothing$ and $\mathsf{ff}$ when $D(a) = \varnothing$. So $d = \lambda^* a . \, \mathsf{p}_0 (c \, \mathsf{k} \, a)$ would be such a decider. Thus the sentence has no realizer, and its negation has every element as a realizer. For a point $a$, one of $D(a)$ and $\neg D(a)$ is nonempty, and a realizer of it with its tag realizes the disjunction.
:::

@fig:eftp-no-decider shows the argument on a table of values. The function `Refutes` names the reason for which a given element fails as a decider.

::: figure fig:eftp-no-decider {fig=f10-eftp-no-decider width=0.8}
A sample table of values $a \, b$, and the row that a decider $d$ must have. At each column $b$ it must be $\mathsf{tt}$ exactly when the diagonal cell $b \, b$ is $\mathsf{ff}$. At the cell $(d, d)$ no value fits, including no value at all.
:::

```go file=examples/F10/realizers/programs.go region=diagonal
// SelfApply returns d d. If d decided the predicate "a a = ff", then d d
// would be tt exactly when d d is ff; Refutes shows that this fails at d.
func SelfApply(d *Term) (*Term, bool) { return App(d, d) }

// Refutes reports why d is not a decider: d d has no value, or d d is
// neither tt nor ff, or d d is tt (then d d = ff is false), or d d is ff
// (then d d = ff is true but d d is not tt).
func Refutes(d *Term) string {
    v, ok := SelfApply(d)
    tt, _ := Normal(True)
    ff, _ := Normal(False)
    switch {
    case !ok:
        return "d d has no value"
    case Equal(v, tt):
        return "d d = tt, but d d = ff is false"
    case Equal(v, ff):
        return "d d = ff, but d d is not tt"
    }
    return "d d is neither tt nor ff"
}
```

The sentence $\forall a \, \neg\neg (D(a) \vee \neg D(a))$ is valid, as in every topos. So the failure is of uniformity, as @sec:eftp-opening said: each instance holds, and no program decides all of them.

::: check chk:eftp-arithmetic
Find realizers of $\forall n \, \exists m \, (m = n + 1)$ and of $\forall n \, (n = 0 \vee \exists m \, (n = m + 1))$.
:::
