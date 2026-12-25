---
title: A formal proof of the four color theorem
---

The proofs of Section 6 leave a question: how do we know that the programs are correct? In 2005 G. Gonthier, with B. Werner, answered it with a proof that a proof assistant checks from end to end [@gonthier2008]. This section describes the parts of that proof that connect with this chapter.

::: theorem thm:kur-gonthier (The four color theorem, checked by Coq) {lean="none: a statement about a proof in Coq, so it has no mathematical content to state in Lean"}
The four color theorem for maps in the plane with finitely many regions has a proof in the logic of the proof assistant Coq, and Coq checks this proof.
:::

The proof follows the plan of N. Robertson, D. Sanders, P. Seymour and R. Thomas (@thm:kur-rsst).

## Maps without topology

A proof assistant needs definitions, and the topology of the plane is hard to formalize. So the proof works with a combinatorial object, a [hypermap]{.idx}, close to the rotation systems of Section 7. A hypermap is a finite set $D$ of darts with three permutations $\alpha$, $\nu$ and $\varphi$ such that the product $\alpha \circ \nu \circ \varphi$ is the identity. For a rotation system, $\alpha$ reverses a dart, $\nu$ turns a dart backward in the cyclic order at its first vertex, and $\varphi$ is the step to the next dart of a face walk.

The cycles of $\alpha$, $\nu$ and $\varphi$ are the edges, the vertices and the faces. A hypermap is planar if
$$ E + N + F = |D| + 2C , $$
where $E$, $N$, $F$ and $C$ count the cycles of $\alpha$, $\nu$, $\varphi$ and the components. For a rotation system of a connected graph we have $|D| = 2m$, $E = m$ and $C = 1$, and the equation reads $n - m + f = 2$, which is genus 0 in @def:kur-genus. So the formal proof uses Euler's formula as the definition of planarity, and the inequality of @thm:kur-genus-integer becomes a theorem about permutations. Gonthier shows that this definition agrees with a combinatorial form of the Jordan curve theorem, and he derives the statement for maps in the real plane at the end.

## Computation inside the proof

The reducibility of 633 configurations needs long computations. In the formal proof each check is a program written in the language of Coq, together with a proof that the program is correct. Coq runs the program inside its own checker, and the result "true" becomes a proof step. This method is [proof by reflection]{.idx}.

The trust moves from the programs of 1976 and 1997 to the checker of Coq. The checker is a small program, and it is the same for every proof in Coq. To trust the four color theorem, one now trusts this checker, the computer that runs it, and the statement: the definitions of maps, colorings and the plane must say what we mean. The proof itself needs no trust.

## In Lean

As D1 noted, Mathlib has no planar graphs yet, and no proof of the four color theorem. A formal version would need the definitions of this chapter: plane maps, faces, or rotation systems with their genus. Mathlib does have the parts on colorings and on finite graphs. F1 Chapter 12 shows how to read and write proofs in Lean, and F4 shows how such a library grows.

::: check chk:kur-formal-proof
1. For a rotation system of a connected graph with $m$ edges, how many darts does the hypermap have, and how long is each cycle of $\alpha$?
2. What must one trust when one trusts the formal proof of the four color theorem?
:::
