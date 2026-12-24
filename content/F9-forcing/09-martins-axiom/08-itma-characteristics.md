---
title: Other sizes and stronger axioms
---

If CH fails, there are cardinals between $\aleph_0$ and $2^{\aleph_0}$. Many questions about reals ask for the least size of a set of reals with some property. The answer is an uncountable cardinal that is at most $2^{\aleph_0}$. We look at four such numbers and then at two axioms that are stronger than $\mathrm{MA}$.

## Four cardinals

For $f, g \in \omega^\omega$ we write $f \le^* g$ if $f(n) \le g(n)$ for all but finitely many $n$. For $A, B \subseteq \omega$ we write $A \subseteq^* B$ if $A \setminus B$ is finite. Both relations are transitive.

::: definition def:itma-characteristics (Four characteristics)
1. A set $F \subseteq \omega^\omega$ is *bounded* if there is a $g \in \omega^\omega$ with $f \le^* g$ for all $f \in F$. The **bounding number** $\mathfrak{b}$ is the least size of a set $F \subseteq \omega^\omega$ that is not bounded.
2. A set $F \subseteq \omega^\omega$ is *dominating* if for each $g \in \omega^\omega$ there is an $f \in F$ with $g \le^* f$. The **dominating number** $\mathfrak{d}$ is the least size of a dominating set.
3. A family $\mathcal{F}$ of subsets of $\omega$ has the *strong finite intersection property* if each intersection of finitely many of its members is infinite. A *pseudo-intersection* of $\mathcal{F}$ is an infinite set $A \subseteq \omega$ with $A \subseteq^* B$ for each $B \in \mathcal{F}$. The *pseudo-intersection number* $\mathfrak{p}$ is the least size of a family that has the strong finite intersection property and no pseudo-intersection.
4. A *tower* is a sequence $(A_\alpha)_{\alpha < \lambda}$ of infinite subsets of $\omega$ with $A_\beta \subseteq^* A_\alpha$ for $\alpha < \beta < \lambda$ that has no pseudo-intersection. The *tower number* $\mathfrak{t}$ is the least length $\lambda$ of a tower.

A **cardinal characteristic of the continuum** is a cardinal of this kind: the least size of a family of reals, or of sets of reals, with some property that no countable family has.
:::

The last sentence describes a use of words and is not a definition in the strict sense. The least size of a non-meagre set of reals is a further example.

::: theorem thm:itma-inequalities (The order of the four cardinals)
$$ \aleph_1 \le \mathfrak{p} \le \mathfrak{t} \le \mathfrak{b} \le \mathfrak{d} \le 2^{\aleph_0} . $$ {#eq:itma-inequalities}
:::

::: proof
*$\aleph_1 \le \mathfrak{p}$.* Let $B_0, B_1, \dots$ be a sequence of sets with the strong finite intersection property. Choose $k_0 < k_1 < \dots$ with $k_n \in B_0 \cap \dots \cap B_n$. Then $\{k_n : n \in \omega\}$ is a pseudo-intersection, since $k_n \in B_m$ for all $n \ge m$.

*$\mathfrak{p} \le \mathfrak{t}$.* Let $(A_\alpha)_{\alpha < \mathfrak{t}}$ be a tower. Let $\alpha_1 < \dots < \alpha_m$. Then $A_{\alpha_m}$ is infinite, and it is contained in each $A_{\alpha_i}$ up to a finite set. So the intersection of the $A_{\alpha_i}$ is infinite. The family $\{A_\alpha : \alpha < \mathfrak{t}\}$ has the strong finite intersection property and no pseudo-intersection. (By $\mathfrak{p} \le \mathfrak{t}$ we mean that this family has at least $\mathfrak{p}$ members.)

*$\mathfrak{t} \le \mathfrak{b}$.* This part also shows that there is a tower. Let $\{f_\alpha : \alpha < \mathfrak{b}\}$ be a set that is not bounded. We can replace each $f_\alpha$ by a larger function, so we may assume that each $f_\alpha$ is strictly increasing. We try to choose infinite sets $A_\alpha \subseteq \omega$ for $\alpha \le \mathfrak{b}$ by recursion, with $A_\beta \subseteq^* A_\alpha$ for $\alpha < \beta$. Let $A_0 = \omega$. Given $A_\alpha$, choose an infinite $A_{\alpha + 1} \subseteq A_\alpha$ with
$$ f_\alpha(a) < a' \quad \text{for all consecutive elements } a < a' \text{ of } A_{\alpha + 1} . $$ {#eq:itma-gaps}
This is possible: after $a$ take an element of $A_\alpha$ that is larger than $a$ and $f_\alpha(a)$. For a limit $\alpha$ let $A_\alpha$ be a pseudo-intersection of $\{A_\beta : \beta < \alpha\}$, if there is one. If there is none, then $(A_\beta)_{\beta < \alpha}$ is a tower of length $\alpha \le \mathfrak{b}$, and we are done.

Suppose that the recursion never stops. Let $A = A_{\mathfrak{b}}$, and let $g(n)$ be the second element of $A$ that is larger than $n$. Let $\alpha < \mathfrak{b}$. Since $A \subseteq^* A_{\alpha + 1}$, for all large $n$ the elements of $A$ above $n$ are in $A_{\alpha + 1}$. Let $a < g(n)$ be the first two of them, and let $a'$ be the next element of $A_{\alpha + 1}$ after $a$. Then
$$ f_\alpha(n) \le f_\alpha(a) < a' \le g(n) . $$
So $f_\alpha \le^* g$ for all $\alpha < \mathfrak{b}$. But the set of the $f_\alpha$ is not bounded. This is a contradiction.

*$\mathfrak{b} \le \mathfrak{d}$.* A dominating set $F$ is not bounded. For suppose $f \le^* g$ for all $f \in F$. Some $f \in F$ has $g + 1 \le^* f$. So $g(n) + 1 \le f(n) \le g(n)$ for some $n$, which is false.

*$\mathfrak{d} \le 2^{\aleph_0}$.* The set $\omega^\omega$ is dominating.
:::

Under CH all five signs $\le$ are equalities. Under MA they are equalities except the first.

::: proposition prop:itma-ma-characteristics (The four cardinals under MA)
$\mathrm{MA}(\kappa)$ implies $\kappa < \mathfrak{p}$. So under $\mathrm{MA}$ we have $\mathfrak{p} = \mathfrak{t} = \mathfrak{b} = \mathfrak{d} = 2^{\aleph_0}$.
:::

::: proof
Let $\mathcal{F}$ be a family of at most $\kappa$ sets with the strong finite intersection property. A condition is a pair $(s, E)$ of a finite set $s \subseteq \omega$ and a finite $E \subseteq \mathcal{F}$. Let $(s', E') \le (s, E)$ if $s \subseteq s'$, $E \subseteq E'$, and $s' \setminus s \subseteq B$ for each $B \in E$. Conditions with the same $s$ are compatible, so the poset has the ccc. For $B \in \mathcal{F}$ the set of the conditions with $B \in E$ is dense. For $n \in \omega$ the set of the conditions in which $s$ has at least $n$ elements is dense, since the intersection of the members of $E$ is infinite. A filter that meets these sets gives an infinite set $A$, the union of all $s$. If $(s, E)$ is in the filter and $B \in E$, then $A \setminus s \subseteq B$. So $A$ is a pseudo-intersection of $\mathcal{F}$.
:::

::: figure fig:itma-inequalities {fig=f9-itma-inequalities width=0.95}
The order of the cardinals. An arrow goes from the smaller cardinal to the larger one. The first two characteristics are about subsets of $\omega$ and the last two about functions. The mark between $\mathfrak{p}$ and $\mathfrak{t}$ stands for a theorem of Malliaris and Shelah: the two are equal.
:::

## Three models

What do these numbers look like in the models that we know? For the Cohen model we need one more fact.

::: proposition prop:itma-suslin-stays (A Suslin tree that survives)
Let $T \in M$ be a normal Suslin tree in $M$, and let $\mathbb{P} \in M$ have the Knaster property in $M$. If $G$ is generic on $\mathbb{P}$ over $M$, then $T$ is a Suslin tree in $M[G]$.
:::

::: proof
The poset has the ccc, so $\omega_1$ is the same in both models, and $T$ still has height $\omega_1$. By @lem:gchl-chain-antichain it is enough to show that $T$ has no uncountable antichain in $M[G]$. Suppose that it has one. Then there are a name $\tau$ and a $p \in G$ that forces $\tau$ to be a one-to-one function from $\omega_1$ onto an antichain of $T$. In $M$ choose for each $\alpha < \omega_1$ a condition $p_\alpha \le p$ and a node $t_\alpha$ with $p_\alpha \Vdash \tau(\check{\alpha}) = \check{t}_\alpha$. By the Knaster property there is an uncountable $K \subseteq \omega_1$ in $M$ such that the $p_\alpha$ with $\alpha \in K$ are pairwise compatible. For $\alpha \ne \beta$ in $K$ a common extension of $p_\alpha$ and $p_\beta$ forces that $t_\alpha$ and $t_\beta$ are two different nodes of an antichain. So they are incomparable. Hence $\{t_\alpha : \alpha \in K\}$ is an uncountable antichain in $M$. This contradicts the choice of $T$.
:::

::: example ex:itma-models (A table of models)
Let $M$ be a countable transitive model of ZFC and $\mathbf{V} = \mathbf{L}$. The first row of the table is about $M$. The second row is about $M[G]$ for a generic $G$ on $\operatorname{Fn}(\omega_2 \times \omega, 2)^M$. The third row is about the model of @thm:itma-solovay-tennenbaum for $\kappa = \omega_2^M$.

| Model | $2^{\aleph_0}$ | CH | ◊ | SH | $2^{\aleph_1}$ | $\mathfrak{b}$ |
|---|---|---|---|---|---|---|
| $\mathbf{V} = \mathbf{L}$ | $\aleph_1$ | true | true | false | $\aleph_2$ | $\aleph_1$ |
| Cohen model | $\aleph_2$ | false | false | false | $\aleph_2$ | $\aleph_1$ |
| $\mathrm{MA}$ and $2^{\aleph_0} = \aleph_2$ | $\aleph_2$ | false | false | true | $\aleph_2$ | $\aleph_2$ |

*First row.* GCH and ◊ are true (@thm:gchl-gch, @thm:gchl-diamond), and there is a Suslin line (@cor:gchl-suslin-in-l). Under CH we have $\mathfrak{b} = \aleph_1$.

*Second row.* $2^{\aleph_0} = \aleph_2$ by @thm:cnch-continuum. Since ◊ implies CH (@prop:gchl-diamond-ch), ◊ is false. The poset has the Knaster property (@prop:pcar-knaster), and $M$ has a normal Suslin tree. So SH is false by @prop:itma-suslin-stays. By @prop:pcar-power-bound $2^{\aleph_1}$ is at most $\aleph_2^{\aleph_1}$ of $M$, which is $\aleph_2$. For $\mathfrak{b}$ look at the first $\omega_1$ rows $g_\alpha$ of the generic function (@lem:cnch-rows), and let $f_\alpha(n)$ be the place of the $n$-th one in the row $g_\alpha$. We claim that the set of these $f_\alpha$ is not bounded.

Let $h \in \omega^\omega$ be in $M[G]$. A nice name for $h$ as a subset of $\omega \times \omega$ uses countably many conditions. So it speaks about countably many rows, and some $\alpha < \omega_1$ is not among them. By @thm:pcar-product $h$ is in a model $M[G']$ over which $g_\alpha$ is given by a generic filter on $\operatorname{Fn}(\omega, 2)$. For each $m$ it is dense to have an $n \ge m$ with $f_\alpha(n) > h(n)$: extend a condition to a finite sequence with at least $m$ ones, and write more than $h(n)$ zeros before the next one, where $n$ is its number. So $f_\alpha \le^* h$ is false.

*Third row.* SH is true by @thm:itma-suslin, $2^{\aleph_1} = 2^{\aleph_0}$ by @thm:itma-almost-disjoint, and $\mathfrak{b} = 2^{\aleph_0}$ by @prop:itma-ma-characteristics.
:::

## Theorems that we state

How close is $\mathfrak{p}$ to Martin's axiom? A poset is *$\sigma$-centered* if it is a union of countably many sets $S_n$ such that any finitely many conditions of the same $S_n$ have a common extension. The posets of @thm:itma-almost-disjoint and @prop:itma-ma-characteristics are of this kind. Bell proved for each infinite cardinal $\kappa$: $\kappa < \mathfrak{p}$ is equivalent to $\mathrm{MA}(\kappa)$ for $\sigma$-centered posets [@bell1981].

For more than sixty years it was not known whether $\mathfrak{p} < \mathfrak{t}$ is possible. Malliaris and Shelah proved in ZFC that $\mathfrak{p} = \mathfrak{t}$ [@malliarisshelah2016]. The survey [@blass2010] treats many other characteristics.

## Two axioms that decide the continuum

$\mathrm{MA}$ does not decide $2^{\aleph_0}$. If we ask for filters for more posets, but only for $\aleph_1$ dense sets, this changes. Proper posets were defined in @def:pcar-proper. A poset *preserves stationary subsets of $\omega_1$* if each stationary subset of $\omega_1$ is forced to stay stationary. Each poset with the ccc is proper, and proper posets preserve stationary subsets of $\omega_1$ (@thm:pcar-proper).

::: definition def:itma-pfa (Two forcing axioms)
The **proper forcing axiom** (PFA) says: if $\mathbb{P}$ is a proper poset and $\mathcal{D}$ is a set of at most $\aleph_1$ dense subsets of $\mathbb{P}$, then there is a filter on $\mathbb{P}$ that meets each $D \in \mathcal{D}$.

**Martin's maximum** (MM) says the same for all posets that preserve stationary subsets of $\omega_1$.
:::

So MM implies PFA, and PFA implies $\mathrm{MA}(\aleph_1)$. We state without proof:

- If ZFC with "there is a supercompact cardinal" is consistent, then so are ZFC with PFA (Baumgartner, using Shelah's theory of proper forcing) and ZFC with MM [@foremanmagidorshelah1988]. A supercompact cardinal is much larger than the measurable cardinals of Chapter 10.
- MM implies $2^{\aleph_0} = \aleph_2$ [@foremanmagidorshelah1988]. Todorčević and Veličković showed that PFA is enough for this; see the survey [@moore2010].

Therefore both axioms refute CH and fix the value of the continuum. Asperó and Schindler proved that a stronger form of MM, called $\mathrm{MM}^{++}$, implies the axiom $(*)$ of Woodin [@asperoschindler2021]. Both had been proposed as natural axioms with $2^{\aleph_0} = \aleph_2$, and before this theorem it was not known whether they are compatible. Whether one should accept such an axiom is a question that no proof in ZFC can settle.

::: check chk:itma-characteristics
1. Find a pseudo-intersection of the family of the sets $B_m = \{k : 2^m \text{ divides } k\}$, for $m \in \omega$.
2. In the step $\mathfrak{t} \le \mathfrak{b}$, why do we take the second element of $A$ above $n$, and not the first?
3. In a model with $\mathfrak{b} = \aleph_2$, can CH be true? Can there be a Suslin line for the reasons given in this section?
4. Which of the axioms $\mathrm{MA}$, PFA and MM are consistent with CH, if ZFC is consistent?
:::
