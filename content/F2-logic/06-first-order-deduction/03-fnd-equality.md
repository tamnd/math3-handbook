---
title: Equality
---

The symbol $=$ belongs to each first-order language, and each structure reads it as identity (@def:fol-satisfaction). So its rules belong to the logic, as the rules for the connectives do. Two rules are enough: each term is equal to itself, and equals may replace equals.

::: definition def:fnd-equality-rules (Rules for equality)
Let $t$ and $u$ be terms, $x$ a variable and $\varphi$ a formula in which $t$ and $u$ are substitutable for $x$.

1. The rule ${=}\mathrm{I}$ has no premises and the conclusion $t = t$.
2. The rule ${=}\mathrm{E}$ infers $\varphi[u/x]$ from $t = u$ and $\varphi[t/x]$.

$$ \dfrac{\phantom{t}}{t = t}\ {=}\mathrm{I} \qquad \dfrac{t = u \quad \varphi[t/x]}{\varphi[u/x]}\ {=}\mathrm{E} $$
These two rules are the **rules for equality**.
:::

::: lean def:fnd-equality-rules
:::

In ${=}\mathrm{E}$ the formula $\varphi$ marks with $x$ the places where $u$ replaces $t$. Other occurrences of $t$ may stay. @fig:fnd-equality shows one step: from $y = z$ and $f(y) \cdot y = e$, with $\varphi$ the formula $f(x) \cdot y = e$, the rule gives $f(z) \cdot y = e$. Only the leaf $y$ below $f$ changes.

::: figure fig:fnd-equality {fig=f2-fnd-equality width=0.95}
The rule ${=}\mathrm{E}$ as a change of one leaf of a term tree. The formula $\varphi$, here $f(x) \cdot y = e$, has $x$ at the leaf to be changed. Its two instances are $\varphi[y/x]$, the premise, and $\varphi[z/x]$, the conclusion. The second leaf $y$ is not marked in $\varphi$, so it stays.
:::

The condition on $\varphi$ excludes capture, as in ${\forall}\mathrm{E}$. From $x = y$ and $\forall y \, P(x)$, the formula $\varphi = \forall y \, P(z)$ with the marker $z$ would give $\forall y \, P(y)$. The term $y$ is not substitutable for $z$ in $\varphi$, so the step is not allowed. This is right: in the structure with $\{0, 1\}$ and $P = \{0\}$, under $x = y = 0$, both premises are true and $\forall y \, P(y)$ is false.

::: proposition prop:fnd-equality-derived (Symmetry, transitivity and congruence)
For all terms $t$, $u$, $v$, $t_1, \dots, t_n$ and $u_1, \dots, u_n$, each function symbol $f$ and each relation symbol $R$ of arity $n$:

1. $t = u \vdash u = t$;
2. $t = u, u = v \vdash t = v$;
3. $t_1 = u_1, \dots, t_n = u_n \vdash f(t_1, \dots, t_n) = f(u_1, \dots, u_n)$;
4. $t_1 = u_1, \dots, t_n = u_n, R(t_1, \dots, t_n) \vdash R(u_1, \dots, u_n)$.
:::

::: proof
Let $x$ be a variable that does not occur in the terms. For part 1, let $\varphi$ be $x = t$. Then $\varphi[t/x]$ is $t = t$, which ${=}\mathrm{I}$ gives, and $\varphi[u/x]$ is $u = t$:
$$ \dfrac{t = u \qquad \dfrac{\phantom{t}}{t = t}\ {=}\mathrm{I}}{u = t}\ {=}\mathrm{E} $$
For part 2, let $\varphi$ be $t = x$. From $u = v$ and $\varphi[u/x]$, which is $t = u$, the rule gives $\varphi[v/x]$, which is $t = v$. For part 3, start with $f(t_1, \dots, t_n) = f(t_1, \dots, t_n)$ by ${=}\mathrm{I}$ and replace one argument on the right in each step. Step $i$ uses $t_i = u_i$ and the formula $f(t_1, \dots, t_n) = f(u_1, \dots, u_{i-1}, x, t_{i+1}, \dots, t_n)$. After $n$ steps the right side is $f(u_1, \dots, u_n)$. Part 4 is the same with $R(u_1, \dots, u_{i-1}, x, t_{i+1}, \dots, t_n)$ and the premise $R(t_1, \dots, t_n)$. No formula here has a quantifier, so each term is substitutable.
:::

::: lean prop:fnd-equality-derived
:::

So $=$ is an equivalence relation that the function and relation symbols respect, and this is all that the rules can say about it. Chapter 7 uses this: it builds structures in which $=$ is first read as an equivalence relation of this kind and then made into identity.

## First-order derivations

We can now collect the rules.

::: definition def:fnd-derivable (First-order derivation)
Let $\mathcal{L}$ be a first-order language. A **first-order derivation** is a derivation of @def:pnd-derivation whose formulas are formulas of $\mathcal{L}$ and whose steps are instances of the rules of @fig:pnd-rule-chart, of @def:fnd-forall-rules, of @def:fnd-exists-rules or of @def:fnd-equality-rules, with their conditions. Its open assumptions are those of @def:pnd-open-assumption. For a set $\Gamma$ of formulas and a formula $\varphi$ of $\mathcal{L}$, $\Gamma \vdash \varphi$ means that a first-order derivation has the conclusion $\varphi$ and all its open assumptions in $\Gamma$.
:::

::: lean def:fnd-derivable
:::

@fig:fnd-quantifier-rules shows the six new rules. Induction on derivations (@lem:pnd-induction-derivations) works for first-order derivations, with one more case for each new rule. Weakening (@prop:pnd-weakening) holds with the same proof, since a derivation from $\Gamma$ is a derivation from each larger set. The proof of @prop:pnd-move-assumption uses only ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$, which have no conditions, so $\Gamma \cup \{\varphi\} \vdash \psi$ if and only if $\Gamma \vdash \varphi \to \psi$. Cut follows: from $\Gamma \vdash \varphi$ and $\Delta \cup \{\varphi\} \vdash \psi$ we get $\Delta \vdash \varphi \to \psi$, and ${\to}\mathrm{E}$ gives $\Gamma \cup \Delta \vdash \psi$. Grafting the derivation of $\varphi$ onto the leaves $\varphi$ would also work, but it can break a condition above those leaves, and this route avoids the problem. The derived rules of Chapter 3, such as excluded middle (@prop:pnd-excluded-middle), hold for all first-order formulas.

::: figure fig:fnd-quantifier-rules {fig=f2-fnd-quantifier-rules width=0.95}
The rules for $\forall$, $\exists$ and $=$, in the layout of @fig:pnd-rule-chart, with the condition of each rule below it. The two eigenvariable conditions are in colour.
:::

::: check chk:fnd-equality
1. Derive $x = y \vdash f(f(x)) = f(f(y))$ and $t = u, u = v \vdash v = t$.
2. Which formulas $\varphi$ give the step from $x = y$ and $R(x, x)$ to $R(x, y)$, and which give $R(y, y)$?
3. Derive $\vdash \forall x \, \exists y \, (x = y)$.
:::
