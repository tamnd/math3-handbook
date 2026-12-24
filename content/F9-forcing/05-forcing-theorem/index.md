---
title: Names and the forcing theorem
---

A model $M$ of set theory is countable, and outside it there is a generic filter $G$ that $M$ does not contain. We want to add $G$ to $M$ and get a larger model $M[G]$. But who decides which other sets must come with $G$? And how can we find out what is true in $M[G]$, if nobody in $M$ can see $G$? The answer to both questions is one idea. We describe each new set by a list of pairs, an element and a condition. The list is in $M$. The filter decides which entries of the list count.

::: figure fig:fnam-opening {fig=f9-fnam-opening width=0.95}
A name with two entries, for the poset of the three conditions $\mathbb{1}$, $a$ and $b$. If the filter contains $a$, then the first entry counts and the value is $\{0\}$. If it contains $b$, then the second entry counts and the value is $\{1\}$.
:::

@fig:fnam-opening shows such a list, which we call a name. A person in $M$ can read the list and cannot know its value. But this person can say what each condition guarantees. The forcing theorem of this chapter says that this is enough: whatever is true in $M[G]$ is guaranteed by a condition of $G$, and $M$ can tell which condition guarantees what.

Section 5.1 finds all names that have only the empty name in their entries. Section 5.2 defines names and their values, and builds $M[G]$. It has the same ordinals as $M$, and it is the least model of ZF that contains $M$ and $G$. Section 5.3 defines the forcing relation. Section 5.4 defines a second relation that speaks about conditions only, so that $M$ can read it. Section 5.5 proves that the two are the same. Section 5.6 finds a name for each axiom of ZFC, and so $M[G]$ is a model of ZFC. Section 5.7 gives tools for the work with names. Section 5.8 says what a forcing argument proves, and in which theory. Section 5.9 gives the finite case to a program.

## Goals

After this chapter you can:

- find the value of a name for a given filter, and write names for sets that you describe;
- say what the generic extension $M[G]$ is, and why it has the same ordinals as $M$;
- decide what a condition forces about a name, and use the rules for the logical signs;
- explain why the forcing relation can be defined in $M$, and prove the forcing theorem;
- prove each axiom of ZFC in $M[G]$ with a name;
- glue names over an antichain, and replace a name for a set of numbers by a nice name;
- turn a proof about $M[G]$ into a proof that a statement is consistent with ZFC;
- compute the forcing relation for a finite poset.

## Prerequisites

From Chapter 4 you need forcing posets, dense sets and generic filters (@def:fpos-poset, @def:fpos-dense, @def:fpos-generic). You also need the existence of generic filters (@cor:fpos-generic-exists), and the fact that a generic filter meets sets that are dense below one of its members (@prop:fpos-dense-below). Section 5.8 uses the Boolean completion (@thm:fpos-completion). From Chapter 1 you need absolute formulas (@thm:absm-delta-zero), the absoluteness of recursion (@thm:absm-recursion), the tests for the axioms (@prop:absm-axiom-tests) and countable transitive models of finite lists (@thm:absm-ctm). From F3 you need recursion along a well-founded relation (@thm:tfr-recursion-wf) and Zorn's lemma (@thm:cho-zorn). Chapters 2 and 3 are not needed.
