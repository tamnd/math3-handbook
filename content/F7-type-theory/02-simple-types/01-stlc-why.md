---
title: Why types
---

This section says what goes wrong in the untyped calculus when it is read as a logic, and how a type on each term stops it. It ends with the type checker of F4, read as three rules.

## Self-application

In Chapter 1 any term can be applied to any term. A term can be applied to itself, as in $\lambda x.x x$, and this gives the term $\Omega = (\lambda x.x x)(\lambda x.x x)$, which reduces to itself in one step and so has no normal form (@prop:ulc-omega). It also gives the fixed point combinator $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$, with $Y F =_\beta F(Y F)$ for every term $F$. The Link section at the end of Chapter 1 used $Y$ to define functions by recursion, and so the untyped calculus computes every computable function. The price is that some terms have no normal form, and that no algorithm decides which ones.

For a logic the price is higher. Church built his system of 1932 on the λ-calculus [@church1932]: a formula was a term, and the conversion of terms was one of the rules of proof. With $Y$, every term $F$ has a fixed point $X = Y F$ with $X =_\beta F X$. Take for $F$ the term for negation. Then $X$ is a formula that is convertible to its own negation, as the sentence "this sentence is false" is. With the usual rules for negation this gives a contradiction. Church restricted the rules for negation to escape this argument, but Kleene and Rosser derived a contradiction from his system in 1935 with a longer one [@kleenerosser1935]. Curry found a shorter argument in 1942 that needs no negation [@curry1942]. With $F = \lambda x.(x \to A)$ for any formula $A$, the fixed point $X$ is convertible to $X \to A$, and the rules of implication by themselves then give a proof of $A$. In each of these arguments a term is applied to itself, through $Y$.

## The cure

Church's answer of 1940 was his simple theory of types [@church1940]. Each term gets a type, and a term $M$ of type $A \to B$ can be applied only to a term $N$ of type $A$; then $M N$ has type $B$. The term $x x$ is then not allowed. If $x$ has a type $A$, the first $x$ must have a type of the form $A' \to B$ with the second $x$ of type $A'$, so $A = A' \to B$ and $A' = A$, and then $A = A \to B$. A type is a finite tree, and the tree $A \to B$ has the tree $A$ as a proper part, so they are never equal. So $\lambda x.x x$, $\Omega$ and $Y$ have no type, and the proofs of the paradoxes above cannot be written.

The calculus loses its power to compute every computable function, and in return it gains a theorem: every reduction of a typed term stops. This is the strong normalization theorem of @sec:stlc-tait, and it is the reason that typed calculi can serve as logics. Chapter 3 reads a typed term as a proof, and a reduction as the removal of a detour from the proof. Normalization then says that every proof can be put into a direct form, and a false formula has no direct proof.

Curry, who worked with combinators, had given types to his combinators in 1934 [@curry1934]. His types were assigned to untyped terms, and a term could have many of them: the identity $\lambda x.x$ has the type $A \to A$ for every type $A$. Church wrote the type of each bound variable into the term, as in $\lambda x{:}A.x$, and so each of his terms has at most one type. The two styles are the two halves of @sec:stlc-rules.

## Type checking as rules

@alg:typ-type-check of F4 finds the type of a term of Lean, written with `fun (x : A) => b` and with application, in a context that gives the types of the free variables. It has three cases. A variable gets its type from the context. The term `fun (x : A) => b` has the type $A \to B$ if $b$ has the type $B$ when $x : A$ is added to the context. An application $f\,u$ has the type $B$ if $f$ has the type $A \to B$ and $u$ has the type $A$. Each case says when a statement "the term has this type in this context" follows from statements about the parts of the term. Written as rules of inference, with the statements above the line and the conclusion below it, the three cases are a small system of natural deduction, of the kind that F2 uses for formulas. Its derivations are trees, as @fig:stlc-opening shows, and its theorems are proved by induction on these trees. @sec:stlc-rules writes the rules down.
