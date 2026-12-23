---
title: Notes
---

## History

Hilbert introduced his symbol in the report of 1897 on number fields [@hilbert1897]. He defined it with norms modulo powers of a prime, and his aim was the law of quadratic reciprocity. The statement that the product of all symbols is $1$ is his form of this law. He did not have the fields $\mathbb{Q}_p$. Hensel created them in the same years.

Hasse was a student of Hensel. He took quadratic forms over $\mathbb{Q}$ and looked at them in all completions, to find the numbers that a form represents [@hasse1923]. The classes of forms were the subject of a second paper in the same year. One year later he worked over all number fields [@hasse1924]. There he needed the symbol over the finite extensions of $\mathbb{Q}_2$, where no short formula exists.

Witt changed the subject in 1937 [@witt1937]. He replaced the matrices by a vector space with a quadratic form, and he proved the cancellation theorem over each field of characteristic not $2$. In his paper the anisotropic parts of all forms over a field make up a ring. The number of its elements for $\mathbb{Q}_p$ is the number of anisotropic classes, with the form of rank $0$. For odd $p$ it is $4 + 6 + 4 + 1 + 1 = 16$, and for $p = 2$ it is $32$.

## Where it goes

Chapter 12 puts the places together. It proves the product formula of Hilbert, and the theorem of Hasse and Minkowski: a quadratic form over $\mathbb{Q}$ has a nontrivial zero if it has one over $\mathbb{R}$ and over each $\mathbb{Q}_p$. The number of variables from which on there is always a zero is $5$ over $\mathbb{Q}_p$. It is $n^2 + 1$ for the degree $n = 2$. For forms of higher degree this question is hard. Chapter 10 returns to it, and shows a form of degree $4$ in $18$ variables that has no nontrivial zero over $\mathbb{Q}_2$.

In T6 the symbol becomes a special case of the reciprocity map: $(a, b)$ tells how the automorphism that belongs to $b$ acts on $\sqrt a$. There is such a symbol for $n$th roots if $K$ contains the $n$th roots of unity. The quaternion algebra $D$ becomes the element $\frac12$ of the Brauer group $\mathbb{Q}/\mathbb{Z}$.

Mathlib has quadratic forms over a ring and proves that each form over a field is equivalent to a diagonal one if $2$ is invertible (`QuadraticForm.equivalent_weightedSumSquares`). It has the law of inertia over $\mathbb{R}$, and quaternion algebras as `QuaternionAlgebra` [@mathlib2026]. We found no Hilbert symbol, no Hasse invariant and no theorem of Witt in it. They are open tasks for the Lean text of this handbook.

## Other books

[@serre1973, Chapters III and IV] is short and complete for $\mathbb{Q}_p$. It proves the formulas from the squares, as @prop:lqfm-direct does, and its proofs for the ranks $2$, $3$ and $4$ are close to the ones here. [@cassels1978, Chapters 1 to 4] has the same theory with many hints for computing, and it goes on to forms over $\mathbb{Z}_p$ and $\mathbb{Z}$. [@lam2005, Chapters I and VI] has the algebraic theory of forms over any field, with the ring of Witt, and then the local fields with their quaternion algebras.
