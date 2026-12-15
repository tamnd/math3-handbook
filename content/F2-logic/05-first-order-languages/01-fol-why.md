---
title: Beyond propositional logic
---

Chapters 1 to 4 built propositional logic in full: formulas, truth assignments, a proof system, and the theorem that the proof system derives exactly the tautological consequences. This section shows what propositional logic cannot express, and it lists the new parts that a logic for mathematics needs.

## An argument that propositional logic misses

Take the old argument "All humans are mortal. Socrates is a human. So Socrates is mortal." Each of the three statements has no connective, so in propositional logic each one is a variable: $p$, $q$ and $r$. The consequence $\{p, q\} \models r$ is false, because the assignment with $v(p) = v(q) = 1$ and $v(r) = 0$ is a countermodel. Yet the argument is correct, and its correctness depends on the inner form of the statements. The first statement says something about all objects, and the other two speak about one object, Socrates, and two properties of objects.

With predicates $H(x)$ for "$x$ is a human" and $M(x)$ for "$x$ is mortal" and a name $s$ for Socrates, the argument is

$$
\forall x \, (H(x) \to M(x)), \quad H(s) \quad \text{so} \quad M(s).
$$

The conclusion follows because the first statement holds for each object, in particular for $s$. To see this, the logic must look inside a statement. It must have names for objects such as $s$, variables such as $x$ that range over objects, symbols for properties such as $H$ and $M$, and the two quantifiers $\forall$ and $\exists$.

## What mathematics needs

A statement of algebra or analysis uses more than properties. It uses operations, which build new objects from old ones, and relations between two or more objects. Here are three statements, written with quantifiers.

1. Each integer $x$ has an additive inverse: $\forall x \, \exists y \, (x + y = 0)$.
2. The order of the rational numbers is dense: $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$.
3. Each nonzero element of $\mathbb{Z}_5$ has a multiplicative inverse: $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$.

Each statement uses a name of an object ($0$ or $1$), symbols for operations ($+$ and $\cdot$), a symbol for a relation ($<$), the equality symbol, connectives, quantifiers and variables. The first statement is true for the integers and false for the natural numbers. The second is true for the rational numbers and false for the integers. The third is true in $\mathbb{Z}_5$ and false in $\mathbb{Z}_6$, where $2 \cdot y$ is never $1$. So a statement has no truth value of its own. It gets one when we fix the set of objects and the meaning of the symbols $0$, $1$, $+$, $\cdot$ and $<$ in that set.

So the chapter defines the strings first and their meaning second, as Chapter 1 did. The definition of truth is a recursion on formulas, as the extension $\overline{v}$ of a truth assignment was in @thm:plf-valuation-extension. The new case is the quantifier, and it needs a new tool: an assignment of objects to the variables.

## The word "first-order"

In this logic the variables range over the objects of the structure, and only over them. A formula can say "for each element $x$", but it cannot say "for each subset $X$ of the universe" or "for each function on the universe". This is the meaning of "first-order". A logic with variables for sets of elements is second-order. The induction principle of the natural numbers speaks about all sets of numbers: each set that contains $0$, and contains $n + 1$ whenever it contains $n$, contains all numbers. So it is not a first-order sentence. Chapter 10 replaces it with an infinite list of first-order sentences, one for each formula.

The restriction has a cost and a gain. The cost is expressive power. Chapter 8 shows that no set of first-order sentences says "the universe is finite", and that no such set has the natural numbers as its only model up to isomorphism. The gain is a complete proof system. Chapter 6 gives rules of proof for the quantifiers, and Chapter 7 proves that the rules derive each consequence. Second-order logic, read with all subsets of the universe, has no proof system with this property.

## The same sentence in many structures

In @fig:fol-opening the symbol $<$ means the usual order of each set, but other meanings are allowed. If $<$ means "divides" on the set $\{1, 2, 3, 4, 5, 6\}$, then the sentence is true, since each $x$ divides itself. If $<$ means the relation $x = y + 1$ on $\mathbb{N}$, then the sentence is false at $x = 0$. A formula fixes only the form of a statement. The structure fixes the meaning.

This point of view changes the questions that we ask. For a sentence $\sigma$ we ask: in which structures is $\sigma$ true? Is $\sigma$ true in each structure? Does $\sigma$ follow from a set of axioms, that is, is it true in each structure where the axioms are true? @sec:fol-models makes these questions exact, with the axioms of orders, equivalence relations and groups as examples.
