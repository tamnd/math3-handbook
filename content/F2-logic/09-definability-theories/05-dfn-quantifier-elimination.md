---
title: Quantifier elimination
---

A formula with no quantifiers is easy to understand: its truth depends only on the atomic facts about its free variables. Some theories have the property that each formula is equivalent to one with no quantifiers. This section proves it for $\mathrm{DLO}$, by an algorithm, and draws three consequences.

## The definition

::: definition def:dfn-quantifier-elimination (Quantifier elimination)
A theory $T$ in $\mathcal{L}$ has **quantifier elimination** when for each formula $\varphi(x_1, \dots, x_n)$ there is a formula $\psi(x_1, \dots, x_n)$ with no quantifiers such that
$$
T \models \forall x_1 \, \cdots \, \forall x_n \, (\varphi \leftrightarrow \psi) .
$$
:::

For a sentence $\varphi$ the formula $\psi$ is a sentence with no quantifiers. If $\mathcal{L}$ has no constant symbols, its only atomic sentence is $\bot$, so $\psi$ is equivalent to $\bot$ or to $\neg \bot$. The next lemma reduces quantifier elimination to one quantifier at a time. A *literal* is an atomic formula or the negation of one.

::: lemma lem:dfn-qe-one (One quantifier suffices)
Let $T$ be a theory. Let $\exists y \, \psi$ be any formula in which $\psi$ is a conjunction of literals. Suppose that there is always a formula $\chi$ with no quantifiers and with free variables among those of $\exists y \, \psi$, such that $T \models \exists y \, \psi \leftrightarrow \chi$ for all values of the free variables. Then $T$ has quantifier elimination.
:::

::: proof
By induction on the formula $\varphi$. An atomic formula has no quantifiers. If $\varphi$ and $\varphi'$ are equivalent to $\psi$ and $\psi'$ with no quantifiers, then $\neg \varphi$ and $(\varphi \circ \varphi')$ are equivalent to $\neg \psi$ and $(\psi \circ \psi')$. The formula $\forall y \, \varphi$ is equivalent to $\neg \exists y \, \neg \varphi$, so it remains to treat $\exists y \, \varphi$. By induction $\varphi$ is equivalent to a formula $\psi$ with no quantifiers. Read the atomic formulas of $\psi$ as propositional variables. By @thm:bool-normal-form, $\psi$ is equivalent to a disjunction $\delta_1 \vee \dots \vee \delta_r$ of conjunctions of literals. The quantifier $\exists y$ distributes over $\vee$, so $\exists y \, \varphi$ is equivalent to $\exists y \, \delta_1 \vee \dots \vee \exists y \, \delta_r$, and the hypothesis applies to each $\exists y \, \delta_i$.
:::

## Dense linear orders

::: theorem thm:dfn-dlo-qe (DLO has quantifier elimination)
The theory $\mathrm{DLO}$ has quantifier elimination.
:::

::: proof
We check the hypothesis of @lem:dfn-qe-one. Let $\psi$ be a conjunction of literals in the variables $y, x_1, \dots, x_n$. In a linear order, $\neg (u < v)$ is equivalent to $(v < u \vee u = v)$, and $\neg (u = v)$ to $(u < v \vee v < u)$. After these replacements and the distributive law, $\psi$ is a disjunction of conjunctions of atomic formulas $u < v$ and $u = v$. Again $\exists y$ distributes over $\vee$, so we may take $\psi$ to be a conjunction of atomic formulas. Conjuncts without $y$ can be moved out of the scope of $\exists y$. Then:

- If $y < y$ is a conjunct, then $\exists y \, \psi$ is equivalent to $\bot$. A conjunct $y = y$ can be dropped.
- If $y = x_i$ or $x_i = y$ is a conjunct, then $\exists y \, \psi$ is equivalent to $\psi[x_i / y]$, which has no quantifiers.
- Otherwise $\psi$ is $\bigwedge_{i \in I} x_i < y \wedge \bigwedge_{j \in J} y < x_j$ for two sets $I, J$ of indices.

In the last case we claim that $\exists y \, \psi$ is equivalent in $\mathrm{DLO}$ to $\bigwedge_{i \in I, \, j \in J} x_i < x_j$, which is $\neg \bot$ if $I$ or $J$ is empty. If $y$ exists, then $x_i < y < x_j$ gives $x_i < x_j$ by transitivity. Conversely, let $x_i < x_j$ for all $i \in I$ and $j \in J$. If $I$ and $J$ are both nonempty, let $x_i$ be the largest of the $x_i$ with $i \in I$ and $x_j$ the smallest with $j \in J$. Then $x_i < x_j$, and density gives $y$ between them. If $J$ is empty, there is $y$ above the largest $x_i$, since there is no greatest element. If $I$ is empty, there is $y$ below the smallest $x_j$, since there is no least element. If both are empty, any element will do.
:::

@fig:dfn-qe-step shows the last case. The proof is an algorithm, since each step is a finite rewriting of a formula.

::: figure fig:dfn-qe-step {fig=f2-dfn-qe-step width=0.95}
One quantifier removed in a dense order: $\exists y \, (x_1 < y \wedge x_2 < y \wedge y < x_3 \wedge y < x_4)$. The lower bounds $x_1, x_2$ must all lie below the upper bounds $x_3, x_4$, and then density puts a point $y$ in the gap between the largest lower bound and the smallest upper bound. So the formula is equivalent to the four conditions $x_i < x_j$ with $i \in \{1, 2\}$ and $j \in \{3, 4\}$.
:::

::: algorithm alg:dfn-dlo-qe (Quantifier elimination for dense orders)
Input: a formula $\varphi$ of $\{<\}$. Output: a formula with no quantifiers, with free variables among those of $\varphi$, equivalent to $\varphi$ in each model of $\mathrm{DLO}$.

1. if $\varphi$ is atomic or $\bot$, return $\varphi$; if $\varphi$ is $\neg \varphi_1$ or $(\varphi_1 \circ \varphi_2)$, apply the algorithm to the parts
2. if $\varphi$ is $\forall y \, \varphi_1$, apply step 3 to $\exists y \, \neg \varphi_1$ and return the negation of the result
3. if $\varphi$ is $\exists y \, \varphi_1$, apply the algorithm to $\varphi_1$, and write the result as a disjunction of conjunctions of atomic formulas $u < v$ and $u = v$
4. in each conjunction: if $y < y$ occurs, drop the conjunction; drop each $y = y$; if $y = x$ or $x = y$ occurs with $x \neq y$, put $x$ for $y$ everywhere. Otherwise replace the conjuncts that contain $y$ by $u < w$ for each conjunct $u < y$ and each conjunct $y < w$
5. return the disjunction of the conjunctions, or $\bot$ if none is left
:::

The function `Eliminate` of examples/F2/efgame carries out the algorithm. Its step 4 for one conjunction reads:

```go file=examples/F2/efgame/qe.go region=exists
var rest conj
var below, above []string // the y with y < x, and the z with x < z
for _, a := range c {
    switch {
    case a.U == x && a.V == x:
        if a.Less { // x < x is false
            return nil, false
        }
    case !a.Less && (a.U == x || a.V == x): // x = y: put y for x everywhere
        y := a.U
        if y == x {
            y = a.V
        }
        return substitute(c, x, y)
    case a.Less && a.V == x:
        below = append(below, a.U)
    case a.Less && a.U == x:
        above = append(above, a.V)
    default:
        rest = append(rest, a)
    }
}
// some x lies above each y and below each z exactly when each y lies below each z
for _, y := range below {
    for _, z := range above {
        rest = append(rest, atom{true, y, z})
    }
}
return clean(rest)
```

::: example ex:dfn-qe-run (Two eliminations)
For $\exists z \, (x < z \wedge z < y)$ the conjunction has $x$ below $z$ and $y$ above it, so step 4 gives $x < y$. In a dense order, a point between $x$ and $y$ exists exactly when $x < y$.

For $\forall z \, (z < x \to z < y)$, step 2 turns to $\exists z \, \neg (z < x \to z < y)$, that is, $\exists z \, (z < x \wedge \neg (z < y))$. The negated atom becomes $y < z \vee y = z$, so there are two conjunctions. The first, $z < x \wedge y < z$, gives $y < x$. The second, $z < x \wedge y = z$, gives $y < x$ by putting $y$ for $z$. The output is $\neg (y < x)$. In words: each point below $x$ is below $y$ exactly when $x \leq y$.
:::

The tests check the output on sentences and on formulas with up to three free variables. For a sentence the output has no variables, and its truth value is the truth value of the sentence in $(\mathbb{Q}, <)$. For a formula, the output and the input agree in $(\mathbb{Q}, <)$ at each assignment of the values $0, 1, 2, 3$ to the free variables. These assignments give each order of the free variables, and by @thm:dfn-automorphism the truth of a formula in $(\mathbb{Q}, <)$ depends only on that order.

## Three consequences

First, quantifier elimination gives a second proof of @prop:dfn-dlo-complete, with an algorithm. A sentence $\sigma$ of $\{<\}$ is equivalent in $\mathrm{DLO}$ to a sentence with no quantifiers, which is built from $\bot$ by connectives. So it is equivalent to $\bot$ or to $\neg \bot$, and $\mathrm{DLO} \models \sigma$ or $\mathrm{DLO} \models \neg \sigma$. @alg:dfn-dlo-qe computes which.

Second, we find the definable subsets of $\mathbb{Q}$. An *interval* of $\mathbb{Q}$ is a set $\{ x : c < x < d \}$ with $c, d \in \mathbb{Q} \cup \{-\infty, \infty\}$.

::: proposition prop:dfn-dlo-definable (Definable subsets of the rationals)
A subset of $\mathbb{Q}$ is definable in $(\mathbb{Q}, <)$ with parameters if and only if it is a finite union of points and intervals.
:::

::: proof
A point $c$ is defined by $x = c$, and an interval by $c < x \wedge x < d$, without the conjunct for an infinite end. So finite unions of points and intervals are definable. Conversely, let $\varphi(x, y_1, \dots, y_m)$ and parameters $b_1, \dots, b_m$ define $X$. By @thm:dfn-dlo-qe and @prop:dfn-dlo-complete, $\varphi$ is equivalent in $(\mathbb{Q}, <)$ to a formula $\psi$ with no quantifiers. Its atomic formulas compare $x$ with some $b_j$, or two parameters, or $x$ with itself. The parameters, put in order $c_1 < \dots < c_k$, cut $\mathbb{Q}$ into the points $c_i$ and the $k + 1$ intervals between them, as @fig:dfn-intervals shows. On each of these pieces each atomic formula of $\psi$ has a constant truth value, so $\psi$ does too. So $X$ is the union of some of the pieces.
:::

::: figure fig:dfn-intervals {fig=f2-dfn-intervals width=0.95}
The parameters $c_1 < c_2 < c_3$ cut $\mathbb{Q}$ into three points and four intervals. A formula with no quantifiers in $x$ and these parameters has a constant truth value on each piece. The set drawn thick is defined by $((x < c_1 \vee x = c_2) \vee c_3 < x)$: the union of the first interval, the point $c_2$ and the last interval.
:::

Third, the method applies to other theories. Let $\mathcal{L}_P = \{0, S, +, <\} \cup \{ \equiv_m : m \geq 2 \}$, where $x \equiv_m y$ means that $m$ divides the difference of $x$ and $y$. Let $\mathfrak{P}$ be $\mathbb{N}$ with these operations and relations, and let *Presburger arithmetic* be $\operatorname{Th}(\mathfrak{P})$. M. Presburger proved that it has quantifier elimination [@presburger1929]. We state this without proof. The congruences are needed: without them, $\exists y \, (x = y + y)$ has no equivalent with no quantifiers.

A set $X \subseteq \mathbb{N}$ is *periodic from some point on* when there are $N$ and $p \geq 1$ such that for each $x \geq N$, $x \in X$ if and only if $x + p \in X$.

::: proposition prop:dfn-presburger-periodic (Definable sets of Presburger arithmetic)
A set $X \subseteq \mathbb{N}$ is definable in $(\mathbb{N}, +)$ with parameters if and only if it is periodic from some point on.
:::

::: proof
The structure $(\mathbb{N}, +)$ defines $0$ by $x + x = x$, the order by $\exists z \, (\neg (z = 0) \wedge x + z = y)$, the number $1$ as the least element above $0$, and $x \equiv_m y$ by $\exists z \, (x = y + m z \vee y = x + m z)$, where $m z$ is a sum of $m$ terms $z$. So it defines the same sets as $\mathfrak{P}$. By quantifier elimination for $\mathfrak{P}$, a set $X$ defined by $\varphi(x)$ with parameters is defined by a formula with no quantifiers. Its atomic formulas compare two terms $k x + c$ and $k' x + c'$ with $k, k', c, c' \in \mathbb{N}$, by $=$, $<$ or $\equiv_m$. A comparison by $=$ or $<$ has a constant truth value for $x$ larger than $c + c'$, since the side with the larger coefficient of $x$ wins. A comparison by $\equiv_m$ is periodic with period $m$. If two sets are periodic from $N$ and $N'$ with periods $p$ and $p'$, then their intersection, their union and the complements are periodic from $\max(N, N')$ with period $p p'$. So $X$ is periodic from some point on.

Conversely, let $X$ be periodic from $N$ with period $p$. Then $X$ is the union of the finite set $X \cap \{0, \dots, N + p - 1\}$ and the sets $\{ x \geq N : x \equiv_p r \}$ for each $r \in X$ with $N \leq r < N + p$. Each piece is definable, since each number is definable.
:::

::: lean prop:dfn-presburger-periodic
:::

So the set of squares is not definable in $(\mathbb{N}, +)$. Beyond any $N$ the gap between two consecutive squares $n^2$ and $(n + 1)^2$ is $2n + 1$, which grows without bound, so no period $p$ works. Multiplication is not definable from addition. Chapters 10 and 11 show that with multiplication added, the definable sets become much richer.

::: check chk:dfn-qe
1. Remove the quantifier from $\exists y \, (y < x \wedge y < z)$ in $\mathrm{DLO}$.
2. Does $\operatorname{Th}(\mathbb{Z}, <)$ have quantifier elimination in $\{<\}$? Hint: look at $\exists z \, (x < z \wedge z < y)$ at the pairs $(0, 1)$ and $(0, 2)$.
3. Is the set of even numbers definable in $(\mathbb{N}, +)$? Is the set of powers of $2$?
:::
