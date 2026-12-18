---
title: Notes
---

## History

Herbrand proposed in 1931, in a letter to Gödel, to define the computable functions by systems of equations, and Gödel made the proposal exact in his Princeton lectures of 1934, with rules for deriving the values of a function from its equations [@godel1934]. Kleene proved in 1936 that these general recursive functions are given by the rules of Chapter 3 together with the least number operator $\mu$. His proof coded the derivations from a system of equations by numbers, as @sec:murec-from-machines codes the runs of a program, and gave the first normal form theorem [@kleene1936]. The partial functions, and with them the form of the theory in this chapter, came two years later, when Kleene let the search run for ever.

Church proposed in 1936 that the functions that can be computed by an effective method are exactly the λ-definable ones, or equivalently the general recursive ones [@church1936a]. Turing, working on his own in Cambridge, gave his machines and his analysis of a person who computes in the same year [@turing1937], and Post described a model close to Turing's [@post1936]. Kleene called the claim *Church's thesis* in 1943, and in his book of 1952 he also wrote of *Turing's thesis*, for the claim that the Turing computable functions are the computable ones [@kleene1952]. The joint name came later.

The register machines of Chapter 1 were defined by Minsky and by Shepherdson and Sturgis, who proved that they compute exactly the partial recursive functions [@minsky1961; @shepherdson1963]. Gandy stated his principles for mechanisms in 1980, to cover machines that work in parallel [@gandy1980]. Rule 110 was conjectured by Wolfram to be able to simulate any Turing machine, and Cook proved it [@cook2004].

Soare argued in 1996 that the subject should be called computability rather than recursion, since its topic is what can be computed, and he told the history of the thesis from that point of view [@soare1996]. This volume follows his usage.

## Where it goes

Chapter 5 adds the λ-calculus to the circle of @fig:murec-opening. Chapter 6 writes out the universal program that the normal form promises, and proves that the halting problem is undecidable. Chapter 7 reduces other problems about programs to it, and proves Rice's theorem. Chapter 8 studies the sets of @exr:murec-graph, the domains of partial recursive functions, as the computably enumerable sets, and proves Kleene's recursion theorem. Chapter 9 defines the graph of every partial recursive function by an arithmetic formula, following the term of the function and using the normal form, proves the representability that F2 stated as @prop:inc-representability, and draws Gödel's theorem from the undecidability of the halting problem. Chapter 14 asks how long a computation takes, and replaces the thesis of this chapter by a thesis about polynomial time.

## Other books

[@cutland1980] proves that its unlimited register machines compute exactly the partial recursive functions, with programs for composition, recursion and minimization in one direction and a coding of runs in the other, as this chapter does, and discusses Church's thesis in its Chapter 3. [@kleene1952] proves the normal form theorem for systems of equations and for Turing machines, and states the two theses. Mathlib defines `Nat.Partrec`, the codes `Nat.Partrec.Code` with the interpreters `eval` and `evaln`, and `Computable` for total functions between types with a coding [@mathlib2026]. The file `Mathlib/Computability/TuringMachine/ToPartrec.lean` compiles partial recursive functions into Turing machines, through a model of its own, and @sec:murec-mathlib reads these definitions.
