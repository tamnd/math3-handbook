---
title: Satisfaction
---

A structure gives meaning to the symbols of a language, but not to the variables. The formula $x < y$ is true in $(\mathbb{N}, <)$ for some values of $x$ and $y$ and false for others. So we first fix values for the variables. Then the value of each term and the truth of each formula follow by recursion, as the value $\overline{v}(\varphi)$ of a propositional formula followed from a truth assignment $v$.

## Variable assignments and the values of terms

::: definition def:fol-assignment (Variable assignment)
Let $\mathfrak{A}$ be a structure with universe $A$. A **variable assignment** for $\mathfrak{A}$ is a function $s$ from the set of variables to $A$. For a variable $x$ and an element $a \in A$, the assignment $s(x \mid a)$ is the assignment that agrees with $s$ at each variable other than $x$ and takes the value $a$ at $x$.
:::

::: lean def:fol-assignment
:::

So $s(x \mid a)(x) = a$, and $s(x \mid a)(y) = s(y)$ for $y \neq x$. The assignment $s(x \mid a)(y \mid b)$ first changes $x$ and then $y$. When $x \neq y$, the order of the two changes does not matter, and $s(x \mid a)(y \mid b) = s(y \mid b)(x \mid a)$. When $x = y$, the second change wins: $s(x \mid a)(x \mid b) = s(x \mid b)$.

::: proposition prop:fol-term-value (The value of a term)
Let $\mathfrak{A}$ be a structure and $s$ an assignment for $\mathfrak{A}$. There is exactly one function $t \mapsto t^{\mathfrak{A}}[s]$ from the terms to $A$ with:

1. $x^{\mathfrak{A}}[s] = s(x)$ for each variable $x$;
2. $c^{\mathfrak{A}}[s] = c^{\mathfrak{A}}$ for each constant symbol $c$;
3. $(f t_1 \cdots t_n)^{\mathfrak{A}}[s] = f^{\mathfrak{A}}(t_1^{\mathfrak{A}}[s], \dots, t_n^{\mathfrak{A}}[s])$ for each $n$-ary function symbol $f$ and terms $t_1, \dots, t_n$.
:::

::: proof
The three clauses define the value by recursion on terms. By @thm:fol-unique-readability each term has exactly one of the three forms, and its parts are determined, so the recursion gives exactly one function, as in the proof of @thm:plf-recursion-formulas.
:::

::: lean prop:fol-term-value
:::

The element $t^{\mathfrak{A}}[s]$ is the *value* of $t$ in $\mathfrak{A}$ under $s$. For the term $(x + S(0)) \cdot y$ of @ex:fol-term in $\mathfrak{N}$, with $s(x) = 2$ and $s(y) = 3$, the clauses give $0^{\mathfrak{N}}[s] = 0$, then $S(0)^{\mathfrak{N}}[s] = 1$, then $(x + S(0))^{\mathfrak{N}}[s] = 3$, and the value is $3 \cdot 3 = 9$. The computation follows the formation tree of @fig:fol-term-tree from the leaves to the root. In the structure $\mathfrak{A}$ of @fig:fol-structure-tables the closed term $f(f(c))$ has the value $f^{\mathfrak{A}}(f^{\mathfrak{A}}(0)) = f^{\mathfrak{A}}(1) = 2$ under each assignment.

## Tarski's definition

::: definition def:fol-satisfaction (Satisfaction)
Let $\mathfrak{A}$ be an $\mathcal{L}$-structure. The **satisfaction relation** $\mathfrak{A} \models \varphi[s]$, read "$\mathfrak{A}$ satisfies $\varphi$ under $s$", between formulas $\varphi$ of $\mathcal{L}$ and assignments $s$ for $\mathfrak{A}$, is defined by recursion on $\varphi$:

1. $\mathfrak{A} \models \bot[s]$ holds for no $s$;
2. $\mathfrak{A} \models (t_1 = t_2)[s]$ when $t_1^{\mathfrak{A}}[s] = t_2^{\mathfrak{A}}[s]$;
3. $\mathfrak{A} \models R(t_1, \dots, t_n)[s]$ when $(t_1^{\mathfrak{A}}[s], \dots, t_n^{\mathfrak{A}}[s]) \in R^{\mathfrak{A}}$;
4. $\mathfrak{A} \models \neg \psi[s]$ when not $\mathfrak{A} \models \psi[s]$;
5. $\mathfrak{A} \models (\psi \wedge \chi)[s]$ when $\mathfrak{A} \models \psi[s]$ and $\mathfrak{A} \models \chi[s]$, and the same with the truth tables of $\vee$, $\to$ and $\leftrightarrow$;
6. $\mathfrak{A} \models \forall x \, \psi[s]$ when $\mathfrak{A} \models \psi[s(x \mid a)]$ for each $a \in A$;
7. $\mathfrak{A} \models \exists x \, \psi[s]$ when $\mathfrak{A} \models \psi[s(x \mid a)]$ for some $a \in A$.
:::

::: lean def:fol-satisfaction
:::

Clauses 1 to 5 are the propositional rules of @thm:plf-valuation-extension, with atomic formulas in place of variables. Clauses 6 and 7 are new. They change the assignment: to decide $\forall x \, \psi$ under $s$, we decide $\psi$ under many other assignments, one for each element of $A$. So the recursion defines, for each formula $\psi$, the set of all assignments that satisfy $\psi$, and it does so for all assignments at once. The definition is a recursion on formulas in the sense of @thm:plf-recursion-formulas, with values in the sets of assignments, and @prop:fol-formula-readability makes it well defined.

The definition explains the quantifiers by the words "for each" and "for some" of the metalanguage, which F1 used. It does not reduce them to something simpler. Its point is different: it fixes, once for all formulas, what truth in a structure is, so that we can prove theorems about all formulas by induction.

::: example ex:fol-satisfaction (Sentences in two finite structures)
In the structure $\mathfrak{A}$ of @fig:fol-structure-tables:

1. $\mathfrak{A} \models \forall x \, R(x, f(x))$, since the pairs $(a, f^{\mathfrak{A}}(a))$ are $(0, 1)$, $(1, 2)$, $(2, 3)$ and $(3, 1)$, and each is in $R^{\mathfrak{A}}$.
2. $\mathfrak{A} \models \exists x \, \forall y \, \neg R(y, x)$, with the witness $x = 0$: column $0$ of the table of $R^{\mathfrak{A}}$ has no $1$.
3. $\mathfrak{A} \models \forall x \, \neg (f(x) = c)$, since $f^{\mathfrak{A}}$ takes the values $1$, $2$, $3$ and $1$, and never $0$. So $\mathfrak{A} \models \forall x \, \exists y \, (f(y) = x)$ fails at $x = 0$: the function $f^{\mathfrak{A}}$ is not surjective.
4. $\mathfrak{A} \models \forall x \, \forall y \, (R(x, y) \to R(y, x))$ fails at $x = 0$ and $y = 1$.

In the graph $\mathfrak{G}$ of @fig:fol-digraph-structure, each vertex has an outgoing edge, so $\mathfrak{G} \models \forall x \, \exists y \, E(x, y)$. The vertex $d$ has no incoming edge, so $\forall y \, \exists x \, E(x, y)$ fails in $\mathfrak{G}$. The order of the quantifiers matters.
:::

@fig:fol-satisfaction-recursion shows the recursion at work on $\forall x \, \exists y \, (x < y)$ in the order on four elements. Each $\forall$ and each $\exists$ branches over the universe, and the leaves are atomic formulas under complete assignments.

::: figure fig:fol-satisfaction-recursion {fig=f2-fol-satisfaction-recursion width=0.95}
The satisfaction of $\forall x \, \exists y \, (x < y)$ in $(\{0, 1, 2, 3\}, <)$. The root branches on the value $a$ of $x$, and each node $\exists y$ branches on the value $b$ of $y$. A leaf is the atomic formula $x < y$ under $s(x \mid a)(y \mid b)$, true or false. The node $\exists y$ is true when one of its leaves is true. For $a = 3$ no leaf is true, so the root is false.
:::

## Only the free variables matter

The truth of $\exists y \, (x < y)$ under $s$ depends on $s(x)$ and on nothing else: the value $s(y)$ is replaced in clause 7, and the other variables do not occur. This holds in general.

::: theorem thm:fol-coincidence (Coincidence lemma)
Let $\mathfrak{A}$ be a structure, $\varphi$ a formula, and $s_1$ and $s_2$ assignments that agree on $\operatorname{FV}(\varphi)$. Then $\mathfrak{A} \models \varphi[s_1]$ if and only if $\mathfrak{A} \models \varphi[s_2]$.
:::

::: proof
We first need the same fact for terms: if $s_1$ and $s_2$ agree on $\operatorname{var}(t)$, then $t^{\mathfrak{A}}[s_1] = t^{\mathfrak{A}}[s_2]$. It follows by induction on terms (@exr:fol-coincidence-terms). Now we prove the claim by induction on $\varphi$, for all pairs $s_1$, $s_2$ at once.

For an atomic formula $R(t_1, \dots, t_n)$, the set $\operatorname{FV}(\varphi)$ contains $\operatorname{var}(t_i)$ for each $i$ by @lem:fol-free-variables. So $t_i^{\mathfrak{A}}[s_1] = t_i^{\mathfrak{A}}[s_2]$ for each $i$, and the two sides of clause 3 are the same. The formulas $t_1 = t_2$ and $\bot$ are similar. The connectives follow from the induction hypothesis, since $\operatorname{FV}(\psi)$ and $\operatorname{FV}(\chi)$ are subsets of $\operatorname{FV}((\psi \circ \chi))$.

Let $\varphi = \forall x \, \psi$, so that $\operatorname{FV}(\varphi) = \operatorname{FV}(\psi) \setminus \{x\}$. For each $a \in A$, the assignments $s_1(x \mid a)$ and $s_2(x \mid a)$ agree on $\operatorname{FV}(\psi)$: at $x$ both have the value $a$, and at each other variable of $\operatorname{FV}(\psi)$ they agree with $s_1$ and $s_2$, which agree there. By the induction hypothesis $\mathfrak{A} \models \psi[s_1(x \mid a)]$ if and only if $\mathfrak{A} \models \psi[s_2(x \mid a)]$, for each $a$. So the two conditions of clause 6 are the same. The case $\exists x \, \psi$ is the same with clause 7.
:::

::: lean thm:fol-coincidence
:::

For a sentence $\sigma$ the set $\operatorname{FV}(\sigma)$ is empty, so all assignments agree on it. Then either each assignment satisfies $\sigma$ or none does. We write $\mathfrak{A} \models \sigma$, and say that $\sigma$ is *true* in $\mathfrak{A}$, when each assignment satisfies $\sigma$, and that $\sigma$ is false in $\mathfrak{A}$ otherwise. So a sentence is true or false in a structure, as a statement of F1 is true or false.

For a formula $\varphi(x_1, \dots, x_n)$ and elements $a_1, \dots, a_n \in A$, we write $\mathfrak{A} \models \varphi[a_1, \dots, a_n]$ when $\mathfrak{A} \models \varphi[s]$ for an assignment $s$ with $s(x_i) = a_i$ for each $i$. By @thm:fol-coincidence the choice of $s$ at the other variables does not matter. For example, $\mathfrak{N} \models \exists z \, (x + S(z) = y)[2, 5]$ with the witness $z = 2$, and in general $\mathfrak{N} \models \exists z \, (x + S(z) = y)[a, b]$ exactly when $a < b$. The formula defines the order with $+$ and $S$ only. Chapter 9 studies the sets that formulas define in this way.

## Satisfaction by program

For a finite structure the definition is an algorithm. Each clause asks finitely many questions about smaller formulas, and clauses 6 and 7 try each element in turn.

::: algorithm alg:fol-eval (Satisfaction in a finite structure)
Input: a finite structure $\mathfrak{A}$ with universe $\{0, 1, \dots, n - 1\}$, a formula $\varphi$, and an assignment $s$ on the variables of $\varphi$. Output: whether $\mathfrak{A} \models \varphi[s]$.

1. if $\varphi$ is atomic, compute the values of its terms by @prop:fol-term-value and test clause 2 or 3; $\bot$ gives false
2. if $\varphi$ is $\neg \psi$ or $(\psi \circ \chi)$, evaluate $\psi$ and $\chi$ under $s$ and apply the truth table of the connective
3. if $\varphi$ is $\exists x \, \psi$: for $a = 0, 1, \dots, n - 1$, evaluate $\psi$ under $s(x \mid a)$, and return true at the first $a$ that gives true; return false if none does
4. if $\varphi$ is $\forall x \, \psi$: for $a = 0, 1, \dots, n - 1$, evaluate $\psi$ under $s(x \mid a)$, and return false at the first $a$ that gives false; return true if none does
:::

A subformula of $\varphi$ that is under $k$ quantifiers is evaluated at most $n^k$ times, once for each choice of values of those $k$ variables. So the algorithm evaluates at most $|\varphi| \cdot n^{\operatorname{qd}(\varphi)}$ subformulas, where $|\varphi|$ is the length of $\varphi$. The cost grows fast with the quantifier depth: a sentence with four nested quantifiers on a structure with $100$ elements needs up to $10^8$ steps. The function `Sat` of examples/F2/fol carries out the algorithm. Its part for the quantifiers changes the map `s` in place, and it restores the old value at the end:

```go file=examples/F2/fol/eval.go region=eval
want := f.Kind == Ex // ∃ looks for an element that satisfies the body, ∀ for one that does not
old, had := s[f.Var]
found := false
for a := 0; a < m.N && !found; a++ {
    s[f.Var] = a // the assignment s(x | a)
    found = m.Sat(f.A, s) == want
}
if had {
    s[f.Var] = old
} else {
    delete(s, f.Var)
}
return found == want
```

The tests check the sentences of @ex:fol-satisfaction. In $\mathbb{Z}_5$ they confirm that $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$ and $\forall x \, \forall y \, (x \cdot y = 0 \to (x = 0 \vee y = 0))$ are true, and that $\forall x \, \exists y \, (y \cdot y = x)$ is false, since $2$ is not a square modulo $5$.

For an infinite structure, clauses 6 and 7 range over infinitely many elements, and the definition gives no algorithm. This is not a defect of the definition. Chapter 11 shows that the set of sentences true in $\mathfrak{N}$ cannot even be defined by a formula of arithmetic.

::: check chk:fol-satisfaction
1. In $\mathfrak{A}$, decide $\exists x \, R(x, x)$ and $\forall x \, (\neg (x = c) \to \exists y \, R(y, x))$.
2. In $\mathfrak{G}$, decide $\forall x \, \forall y \, (E(x, y) \to \neg E(y, x))$ and $\exists x \, \forall y \, \neg E(y, x)$.
3. Let $s(x) = 1$ and $s(y) = 0$ in $(\{0, 1, 2, 3\}, <)$. Decide $\exists y \, (x < y)[s]$ and $(x < y)[s]$, and explain why the two answers differ in their use of $s(y)$.
:::
