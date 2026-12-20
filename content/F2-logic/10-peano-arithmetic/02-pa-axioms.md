---
title: Robinson arithmetic and Peano arithmetic
---

This section fixes the language and writes down two sets of axioms. The first is a finite list of facts about the successor, the sum and the product. The second adds the induction axiom of @sec:pa-two-kinds for each formula.

## The language and the standard model

::: definition def:pa-language (Language of arithmetic)
The *language of arithmetic* $\mathcal{L}_A$ has a constant symbol $0$, a unary function symbol $S$, two binary function symbols $+$ and $\cdot$, and a binary relation symbol $<$.
:::

::: lean def:pa-language
:::

This is the language $\mathcal{L}_{\mathrm{ar}}$ of Chapter 5 and $\mathcal{L}_A$ of Chapter 8. We write $x + y$, $x \cdot y$ and $x < y$ between the arguments, $x \leq y$ for $x < y \vee x = y$, and $x \neq y$ for $\neg (x = y)$.

::: definition def:pa-standard-model (Standard model)
The **standard model of arithmetic** is the $\mathcal{L}_A$-structure $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ with universe $\mathbb{N}$, in which $0$ is the number $0$, $S(n) = n + 1$, and $+$, $\cdot$ and $<$ have their usual meaning. Its theory $\operatorname{Th}(\mathfrak{N})$ is called *true arithmetic*.
:::

::: lean def:pa-standard-model
:::

::: definition def:pa-numeral (Numeral)
For each $n \in \mathbb{N}$ the **numeral** $\bar{n}$ is the closed term defined by recursion: $\bar{0} = 0$ and $\overline{n + 1} = S(\bar{n})$.
:::

::: lean def:pa-numeral
:::

So $\bar{3}$ is $S(S(S(0)))$. In $\mathfrak{N}$ the value of $\bar{n}$ is $n$, by induction on $n$. In another structure $\mathfrak{M}$ the value $\bar{n}^{\mathfrak{M}}$ is the element reached from $0^{\mathfrak{M}}$ by $n$ steps of $S^{\mathfrak{M}}$.

## Robinson arithmetic

::: definition def:pa-robinson (Robinson arithmetic)
**Robinson arithmetic** $\mathsf{Q}$ is the set of the universal closures of these eight formulas.

| Name | Axiom |
|---|---|
| Q1 | $S(x) \neq 0$ |
| Q2 | $S(x) = S(y) \to x = y$ |
| Q3 | $x \neq 0 \to \exists y \, (x = S(y))$ |
| Q4 | $x + 0 = x$ |
| Q5 | $x + S(y) = S(x + y)$ |
| Q6 | $x \cdot 0 = 0$ |
| Q7 | $x \cdot S(y) = x \cdot y + x$ |
| Q8 | $x < y \leftrightarrow \exists z \, (x + S(z) = y)$ |
:::

::: lean def:pa-robinson
:::

The axioms Q1 to Q7 are the ones of R. M. Robinson. Q8 defines the order from the sum, since our language has the symbol $<$. Each axiom is true in $\mathfrak{N}$. Q4 to Q7 are the recursive definitions of the sum and the product from F1, Chapter 7.

To prove that $\mathsf{Q} \vdash \sigma$ we will show that each model of $\mathsf{Q}$ satisfies $\sigma$. Then $\mathsf{Q} \models \sigma$, and $\mathsf{Q} \vdash \sigma$ by @cor:henk-strong-completeness. In the proofs we name the elements of a model by the terms of the language, and write $0$, $S$, $+$, $\cdot$ and $<$ for their values in the model. We use this method in the whole chapter.

::: proposition prop:pa-numerals (Q computes with numerals)
For all $n, m \in \mathbb{N}$:

1. $\mathsf{Q} \vdash \bar{n} + \bar{m} = \overline{n + m}$ and $\mathsf{Q} \vdash \bar{n} \cdot \bar{m} = \overline{n m}$;
2. if $n \neq m$, then $\mathsf{Q} \vdash \bar{n} \neq \bar{m}$;
3. $\mathsf{Q} \vdash \neg (x < 0)$ and $\mathsf{Q} \vdash x < S(y) \leftrightarrow (x < y \vee x = y)$; so for $n \geq 1$, $\mathsf{Q} \vdash x < \bar{n} \leftrightarrow (x = \bar{0} \vee x = \bar{1} \vee \dots \vee x = \overline{n - 1})$;
4. if $n < m$, then $\mathsf{Q} \vdash \bar{n} < \bar{m}$, and if $n \geq m$, then $\mathsf{Q} \vdash \neg (\bar{n} < \bar{m})$.
:::

::: proof
Let $\mathfrak{M}$ be a model of $\mathsf{Q}$. Each induction below is on a number $m$ or $n$ of $\mathbb{N}$, outside the theory. The theory $\mathsf{Q}$ has no induction axioms.

1. For $m = 0$, $\bar{n} + \bar{0} = \bar{n}$ by Q4. For the step, $\bar{n} + \overline{m + 1} = \bar{n} + S(\bar{m}) = S(\bar{n} + \bar{m}) = S(\overline{n + m}) = \overline{n + m + 1}$ by Q5 and the induction hypothesis. For the product, $\bar{n} \cdot \bar{0} = 0$ by Q6, and $\bar{n} \cdot S(\bar{m}) = \bar{n} \cdot \bar{m} + \bar{n} = \overline{n m} + \bar{n} = \overline{n m + n}$ by Q7, the hypothesis and the part for the sum.
2. Let $n < m$, and use induction on $n$. If $n = 0$, then $\bar{m} = S(\overline{m - 1}) \neq 0$ by Q1. If $n \geq 1$ and $\bar{n} = \bar{m}$, then $S(\overline{n - 1}) = S(\overline{m - 1})$, so $\overline{n - 1} = \overline{m - 1}$ by Q2, against the hypothesis.
3. By Q8, $x < 0$ means $x + S(z) = 0$ for some $z$. But $x + S(z) = S(x + z) \neq 0$ by Q5 and Q1. Next, $x < S(y)$ means $x + S(z) = S(y)$ for some $z$, that is $S(x + z) = S(y)$, that is $x + z = y$ by Q2. By Q3, $z = 0$ or $z = S(w)$. If $z = 0$, then $x = y$ by Q4. If $z = S(w)$, then $x + S(w) = y$, so $x < y$. The converse runs the same steps backwards. The last claim follows by induction on $n$.
4. If $n < m$, then $\bar{n}$ is one of the terms in the list of part 3 for $\bar{m}$. If $n \geq m$ and $\bar{n} < \bar{m}$, then $\bar{n} = \bar{k}$ for some $k < m \leq n$ by part 3, against part 2.
:::

So $\mathsf{Q}$ decides each sentence with no variables. Such a sentence compares closed terms. By part 1 each closed term equals a numeral in $\mathsf{Q}$, and parts 2 and 4 decide the comparison. @sec:pa-proves extends this to sentences with bounded quantifiers.

## What Q does not prove

$\mathsf{Q}$ proves facts about particular numbers. It does not prove general laws such as $x + y = y + x$. To see this we build a model in which the law fails.

::: proposition prop:pa-q-not-commutative (A model of Q where addition is not commutative)
$\mathsf{Q} \nvdash \forall x \, \forall y \, (x + y = y + x)$.
:::

::: proof
Let $M = \mathbb{N} \cup \{a, b\}$ with two new elements $a$ and $b$. Call $a$ and $b$ *new*. Define the operations of $\mathfrak{M}$ as follows. On $\mathbb{N}$ they are the usual ones. Let $S(a) = a$ and $S(b) = b$. For the sum, $x + y = y$ when $y$ is new, and $x + n = x$ when $x$ is new and $n \in \mathbb{N}$. For the product, $x \cdot 0 = 0$, $x \cdot n = x$ when $x$ is new and $n \geq 1$, $0 \cdot y = 0$ and $n \cdot y = y$ when $y$ is new and $n \geq 1$, and $x \cdot y = x$ when $x$ and $y$ are new. Define $<$ by Q8.

Q1, Q2 and Q3 hold: $S$ is injective, $0$ is not a value of $S$, and $a = S(a)$, $b = S(b)$. Q4 holds for each $x$. For Q5, if $y$ is new, both sides equal $y$, because $S(y) = y$. If $y \in \mathbb{N}$ and $x$ is new, both sides equal $x$. On $\mathbb{N}$, Q5 is the usual law. The checks of Q6 and Q7 are similar. For instance, for new $x$ and $y$, $x \cdot S(y) = x \cdot y = x$ and $x \cdot y + x = x + x = x$. So $\mathfrak{M} \models \mathsf{Q}$. But $a + b = b$ and $b + a = a$. So $\mathfrak{M}$ does not satisfy $\forall x \, \forall y \, (x + y = y + x)$, and by soundness (@thm:fnd-soundness), $\mathsf{Q}$ does not prove it.
:::

@fig:pa-q-countermodel shows this structure. The same model shows that $\mathsf{Q}$ does not prove $S(x) \neq x$, nor $\neg (x < x)$, since $a + S(a) = a$.

::: figure fig:pa-q-countermodel {fig=f2-pa-q-countermodel width=0.95}
The model of $\mathsf{Q}$ in @prop:pa-q-not-commutative. The numbers $0, 1, 2, \dots$ with their successor arrows, and two new points $a$ and $b$, each its own successor. The table gives $x + y$ for the new points: a new element on the right wins, and a number added to a new element leaves it unchanged. So $a + b = b$ while $b + a = a$.
:::

## Peano arithmetic

::: definition def:pa-induction-schema (Induction schema)
Let $\varphi(x, y_1, \dots, y_m)$ be a formula of $\mathcal{L}_A$. Its *induction axiom* $\mathrm{I}_\varphi$ is the sentence
$$ \forall y_1 \cdots \forall y_m \, \Bigl( \bigl( \varphi(0, \bar{y}) \wedge \forall x \, (\varphi(x, \bar{y}) \to \varphi(S(x), \bar{y})) \bigr) \to \forall x \, \varphi(x, \bar{y}) \Bigr) , $$
where $\bar{y}$ stands for $y_1, \dots, y_m$. The **induction schema** is the set of the sentences $\mathrm{I}_\varphi$ for all formulas $\varphi$.
:::

::: lean def:pa-induction-schema
:::

A set of axioms of one shape, with one axiom for each formula, is an **axiom schema**. The induction schema is infinite, but a program can list its members, and can decide whether a given sentence is one of them. @fig:pa-induction-schema lists the first members. The variables $y_j$ are the parameters. In a model $\mathfrak{M}$, the axiom $\mathrm{I}_\varphi$ says that each set defined by $\varphi$ with parameters from $M$ is all of $M$, if it contains $0$ and is closed under $S$.

::: figure fig:pa-induction-schema {fig=f2-pa-induction-schema width=0.95}
The induction schema as a column of axioms, one for each formula $\varphi$. Each axiom covers the set that its formula defines. The column goes on forever, but it reaches only the definable sets, drawn as dots among the subsets of the model.
:::

::: definition def:pa-peano-arithmetic (Peano arithmetic)
**Peano arithmetic** $\mathsf{PA}$ is the set of sentences that consists of the axioms of $\mathsf{Q}$ and the induction schema.
:::

::: lean def:pa-peano-arithmetic
:::

Each axiom of $\mathsf{PA}$ is true in $\mathfrak{N}$: each $\mathrm{I}_\varphi$ holds because $\mathbb{N}$ satisfies induction for all subsets. So $\mathfrak{N} \models \mathsf{PA}$, and $\mathsf{PA}$ is consistent (@cor:fnd-consistent-if-model). As in Chapter 9, $\operatorname{Cn}(\mathsf{PA})$ is the set of sentences that $\mathsf{PA}$ derives. It is contained in $\operatorname{Th}(\mathfrak{N})$. Chapter 11 shows that the two sets differ.

::: check chk:pa-axioms
1. Use the axioms of $\mathsf{Q}$ to derive $\bar{1} + \bar{1} = \bar{2}$, naming the axiom at each step.
2. Which axiom of $\mathsf{Q}$ fails in $(\mathbb{Z}, 0, x \mapsto x + 1, +, \cdot, <)$? Is the order still given by Q8?
3. Write the induction axiom $\mathrm{I}_\varphi$ for $\varphi(x, y)$ equal to $y + x = x + y$. Which set does it speak about in a model?
:::
