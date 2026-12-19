---
title: Formation trees and unique readability
---

Write $p \wedge q \vee r$ without parentheses. It can mean $((p \wedge q) \vee r)$ or $(p \wedge (q \vee r))$, and these two formulas take different values when $p$ is 0 and $r$ is 1: the first is 1 and the second is 0. A language in which one string has two meanings is useless for logic. The parentheses of @def:plf-formula are there to prevent this. This section proves that they do: each formula can be read in exactly one way.

## Formation trees

A reading of a formula is a tree. The root holds the connective applied last, and the subtrees below it are the readings of the parts.

::: definition def:plf-formation-tree (Formation tree)
A **formation tree** is a finite rooted tree in which each node has a label and its children are in order from left to right, as follows. A leaf is labelled by a variable or by $\bot$. A node labelled $\neg$ has one child. A node labelled by a binary connective has two children, a left one and a right one. The *string of a tree* is defined from the bottom up. A leaf gives its label. A node $\neg$ whose child has the string $\psi$ gives $\neg \psi$, and a node $\circ$ whose children have the strings $\psi$ and $\chi$ gives $(\psi \circ \chi)$.
:::

::: lean def:plf-formation-tree
:::

The string of a formation tree is a formula. Each formula is the string of some formation tree: follow a construction sequence, and build a tree for each string from the trees of the earlier strings. @fig:plf-opening shows the tree of $((p \wedge q) \to \neg r)$. The question is whether a formula can be the string of two different trees. Without parentheses, the two readings of $p \wedge q \vee r$ are two such trees. With them, this cannot happen.

## Counting parentheses

For a string $\sigma$, let $c(\sigma)$ be the number of left parentheses in $\sigma$ minus the number of right parentheses. Read a formula from left to right and keep this count. @fig:plf-parenthesis-count shows the count along a formula.

::: figure fig:plf-parenthesis-count {fig=f2-plf-parenthesis-count width=0.95}
The count $c$ of left minus right parentheses along $((p \wedge q) \to \neg (r \vee p))$. The height of the line over each symbol is the count of the initial segment that ends with that symbol. The count stays at 1 or more until the last symbol, where it becomes 0.
:::

::: lemma lem:plf-parenthesis-count (Parenthesis count)
Let $\varphi$ be a formula. Then:

1. $c(\varphi) = 0$;
2. each nonempty proper initial segment $\tau$ of $\varphi$ has $c(\tau) > 0$, or consists only of the symbol $\neg$.
:::

::: proof
We prove both claims for all formulas by strong induction on the length of $\varphi$ (@thm:strong-induction). So let $\varphi$ be a formula, and assume both claims for all shorter formulas. Note that in either case of claim 2, $c(\tau) \geq 0$. By @lem:plf-forms there are three cases.

If $\varphi$ is a variable or $\bot$, then $c(\varphi) = 0$, and $\varphi$ has length 1, so it has no nonempty proper initial segment.

If $\varphi = \neg \psi$, then $c(\varphi) = c(\psi) = 0$. A nonempty proper initial segment of $\varphi$ is $\neg$, or $\neg \tau$ with $\tau$ a nonempty proper initial segment of $\psi$. In the second case, $\tau$ has $c(\tau) > 0$ or consists only of $\neg$, by the hypothesis for $\psi$; so the same holds for $\neg \tau$.

If $\varphi = (\psi \circ \chi)$, then $c(\varphi) = 1 + c(\psi) + c(\chi) - 1 = 0$. A nonempty proper initial segment of $\varphi$ is one of
$$ (, \quad (\tau, \quad (\psi, \quad (\psi \circ, \quad (\psi \circ \tau', \quad (\psi \circ \chi , $$
where $\tau$ and $\tau'$ are nonempty proper initial segments of $\psi$ and $\chi$. Their counts are $1$, $1 + c(\tau)$, $1$, $1$, $1 + c(\tau')$ and $1$, and each of these is at least 1, since $c(\tau) \geq 0$ and $c(\tau') \geq 0$.
:::

::: corollary cor:plf-no-prefix (No formula starts another)
No proper initial segment of a formula is a formula.
:::

::: proof
The empty string is not a formula, since a construction sequence has no empty string. A string that consists only of $\neg$ is not a formula. By @lem:plf-forms it would be $\neg \psi$ with $\psi$ a shorter formula of the same kind, and by induction on the length this ends at the empty string. Now let $\tau$ be a nonempty proper initial segment of a formula. By @lem:plf-parenthesis-count, $c(\tau) > 0$ or $\tau$ consists only of $\neg$. In the first case $\tau$ is not a formula, because each formula has count 0. In the second case it is not a formula either.
:::

::: lean cor:plf-no-prefix
:::

## Unique readability

::: theorem thm:plf-unique-readability (Unique readability)
Each formula $\varphi$ is of exactly one of the four forms of @lem:plf-forms. Moreover:

1. if $\varphi = \neg \psi$, then the formula $\psi$ is unique;
2. if $\varphi = (\psi \circ \chi)$, then the formulas $\psi$ and $\chi$ and the binary connective $\circ$ are unique.
:::

::: proof
The first symbol of $\varphi$ decides the form. A formula of the form $\neg \psi$ starts with $\neg$; one of the form $(\psi \circ \chi)$ starts with a left parenthesis; and an atomic formula is a variable or $\bot$. So no formula has two forms.

If $\varphi = \neg \psi$, then $\psi$ is $\varphi$ with its first symbol removed, so it is unique.

Let $\varphi = (\psi \circ \chi) = (\psi' \circ' \chi')$ with formulas $\psi, \chi, \psi', \chi'$ and binary connectives $\circ, \circ'$. Remove the first symbol. Then the formulas $\psi$ and $\psi'$ both start at the second symbol of $\varphi$, so one of them is an initial segment of the other. By @cor:plf-no-prefix, neither is a proper initial segment of the other, so $\psi = \psi'$. The next symbol gives $\circ = \circ'$. What remains is $\chi)$ and $\chi')$, so $\chi = \chi'$.
:::

::: lean thm:plf-unique-readability
:::

The form of a formula that is not atomic gives its *main connective*: $\neg$ for $\neg \psi$, and $\circ$ for $(\psi \circ \chi)$. The theorem says that the main connective and the parts are well defined.

::: corollary cor:plf-unique-tree (One tree for each formula)
Each formula is the string of exactly one formation tree.
:::

::: proof
By strong induction on the length of $\varphi$. If $\varphi$ is atomic, the tree is one leaf with the label $\varphi$. If $\varphi = \neg \psi$, the root of any tree for $\varphi$ has the label $\neg$, and its subtree is a tree for $\psi$; by @thm:plf-unique-readability, $\psi$ is unique, and by the hypothesis it has one tree. The case $(\psi \circ \chi)$ is the same with two subtrees.
:::

::: lean cor:plf-unique-tree
:::

So we may speak of *the* formation tree of a formula. From now on we pass between a formula and its tree without comment. This is the sense in which the property of **unique readability** holds for formulas: each formula has one tree.

## Reading a formula by a program

The proof of @thm:plf-unique-readability is also an algorithm. It reads a formula from left to right, and the next symbol always decides what to do.

::: algorithm alg:plf-parse (Reading a formula)
1. read a formula starting at the next symbol, as follows
2. | if the symbol is a variable or $\bot$: return a leaf with that label
3. | if the symbol is $\neg$: read a formula $\psi$, and return the tree $\neg$ over $\psi$
4. | if the symbol is $($: read a formula $\psi$, a binary connective $\circ$, a formula $\chi$ and the symbol $)$; return the tree $\circ$ over $\psi$ and $\chi$
5. | otherwise: stop and report that the string is not a formula
6. after the outer read, check that no symbols remain
:::

When the string is a formula, the algorithm returns its tree. Each recursive read returns a formula that starts at the given place, and @cor:plf-no-prefix says that no shorter or longer formula starts there, so no choice is ever wrong. Each symbol is read once, so the time is linear in the length of the string. A method that decides what to do from the next symbol, with one recursive call for each part of the grammar, is called recursive descent.

The program examples/F2/formula follows @alg:plf-parse. Here is the body of its method `formula`, which reads one formula; `p.next()` gives the next symbol.

```go file=examples/F2/formula/formula.go region=parse
t, ok := p.next()
if !ok {
    return nil, fmt.Errorf("formula: the string ends inside a formula")
}
switch {
case isVar(t):
    return V(t), nil
case t == "⊥":
    return Falsum(), nil
case t == "¬":
    a, err := p.formula()
    if err != nil {
        return nil, err
    }
    return Neg(a), nil
case t == "(":
    a, err := p.formula()
    if err != nil {
        return nil, err
    }
    c, _ := p.next()
    k, ok := binary[c]
    if !ok {
        return nil, fmt.Errorf("formula: a binary connective is missing at symbol %d", p.pos)
    }
    b, err := p.formula()
    if err != nil {
        return nil, err
    }
    if r, _ := p.next(); r != ")" {
        return nil, fmt.Errorf("formula: ) is missing at symbol %d", p.pos)
    }
    return Binary(k, a, b), nil
}
return nil, fmt.Errorf("formula: no formula starts with %q", t)
```

The package also prints a tree back as a string, and its tests check that reading and printing give back the input, for each formula of a large test set.

## Polish notation

The parentheses are one way to get unique readability. Jan Łukasiewicz found another: write the connective before its parts, and leave out the parentheses. The *Polish form* of a formula is defined from its tree. An atomic formula is its own Polish form. The Polish form of $\neg \psi$ is $\neg$ followed by that of $\psi$, and that of $(\psi \circ \chi)$ is $\circ$ followed by those of $\psi$ and of $\chi$. It lists the labels of the tree in preorder, with each node before its children and the left subtree before the right one.

::: example ex:plf-polish (Polish form)
The Polish form of $((p \to q) \to (\neg p \vee r))$ is $\to \to p q \vee \neg p r$. @fig:plf-polish shows the tree with each node numbered in preorder; the Polish form lists the labels in that order. The Polish forms of the two readings of $p \wedge q \vee r$ are $\vee \wedge p q r$ and $\wedge p \vee q r$, two different strings.
:::

::: figure fig:plf-polish {fig=f2-plf-polish width=0.95}
The tree of $((p \to q) \to (\neg p \vee r))$ with its nodes numbered in preorder. The Polish form $\to \to p q \vee \neg p r$ lists the labels in this order, and needs no parentheses.
:::

Polish notation is uniquely readable too (@exr:plf-polish). To read a Polish string, give each variable and $\bot$ the weight $1$, $\neg$ the weight $0$, and each binary connective the weight $-1$. A string is the Polish form of a formula exactly when its total weight is 1 and each nonempty proper initial segment has weight at most 0. The Go package reads Polish strings by the same recursive descent, with no parentheses to check in step 4.

::: check chk:plf-unique-readability
1. Draw the formation tree of $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$, and give its main connective.
2. Compute $c(\tau)$ for each initial segment $\tau$ of $(\neg (p \to q) \vee p)$.
3. Write $((p \wedge q) \to \neg r)$ in Polish form, and read $\leftrightarrow \neg p \vee q \neg r$ back into ordinary form.
:::
