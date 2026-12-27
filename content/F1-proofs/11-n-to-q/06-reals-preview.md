---
title: What the real numbers must do
---

Each step of this chapter added numbers to repair a defect. The integers repaired subtraction, and the rationals repaired division. @prop:rationals-gap shows the defect of $\mathbb{Q}$: some sets that are bounded above have no least upper bound. The real numbers repair this defect. This section lists what they must do. The real numbers have their home in N1, Chapter 1, which takes the list as its axioms and draws the consequences.

## The list

We want a set $\mathbb{R}$ that contains $\mathbb{Q}$, with an addition, a multiplication and an order that agree with those of $\mathbb{Q}$ on the rational numbers, such that:

1. $\mathbb{R}$ is a field: the rules of @prop:rat-pair-field-ops hold;
2. $\mathbb{R}$ is an ordered field: the order is total, and it is compatible with addition and with multiplication by positive numbers;
3. $\mathbb{R}$ is complete: each nonempty subset of $\mathbb{R}$ that is bounded above has a least upper bound in $\mathbb{R}$.

The rational numbers have properties 1 and 2 and fail property 3. In $\mathbb{R}$ the set $A$ of @sec:gaps-in-q has a least upper bound $b$, and N1 proves that $b^2 = 2$. So $\sqrt2$ exists as a real number. N1 also states that the three properties fix $\mathbb{R}$ (@prop:reals-unique-field): two complete ordered fields are the same up to a bijection that keeps the operations and the order.

## Two ways to build ℝ

N1 outlines two ways to build a complete ordered field from $\mathbb{Q}$ (@sec:constructions-of-r), and both use the tools of this volume.

A Dedekind cut (@def:reals-dedekind-cut) is a nonempty set of rationals, not all of $\mathbb{Q}$, that contains each rational below each of its elements and has no greatest element. The set $A$ together with the negative rationals is a cut, and it stands for $\sqrt2$. A real number is a cut, the order is the inclusion of sets, and the least upper bound of a set of cuts is their union. So the real numbers are sets of rationals, and completeness comes from the union of Chapter 4.

A Cauchy sequence of rationals is a sequence whose terms come close to one another, as the two chains of @fig:rationals-gap do. Two such sequences are equivalent when their difference tends to 0, and a real number is an equivalence class. So the real numbers are a quotient set, built by the same method as $\mathbb{Z}$ and $\mathbb{Q}$ in this chapter.

Infinite decimals are a third model, close to school. Long division gives each rational number a decimal expansion, and an infinite decimal names the real number that its first $n$ digits approach. Here, too, an equivalence enters: $0.4999\ldots$ and $0.5000\ldots$ name the same real number, since they differ by less than $10^{-n}$ for each $n$.

## What each step costs

Each new system gains a property and loses one. $\mathbb{Z}$ gains subtraction and loses the well-ordering principle: the set of negative integers has no least element. $\mathbb{Q}$ gains division and loses discreteness: no rational number is the next one after $x$. $\mathbb{R}$ gains completeness and loses countability: by Chapter 10, $\mathbb{N}$, $\mathbb{Z}$ and $\mathbb{Q}$ are countable, and $\mathbb{R}$ is not. One more step, to the complex numbers of S23, gains a square root of $-1$ and loses the order: no total order on $\mathbb{C}$ is compatible with its operations.

::: check chk:nq-reals
1. Which of the three properties of the list fails for $\mathbb{Q}$, and which set shows it?
2. Which Dedekind cut is the rational number $\frac12$?
3. Explain why $0.999\ldots$ and $1$ name the same real number.
:::
