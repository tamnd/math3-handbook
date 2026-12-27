---
title: Summary
---

- An elementary substructure keeps the truth of each formula about its elements. A substructure can be isomorphic to the whole structure and not be elementary (@ex:mstr-even-integers).
- $\mathfrak{M}_A$ is $\mathfrak{M}$ with names for the elements of $A$ (@def:mstr-expansion). What a theory says about a new constant, it says about all elements (@lem:mstr-new-constants).
- A model of the atomic diagram of $\mathfrak{M}$ is an extension of $\mathfrak{M}$, and a model of the elementary diagram is an elementary extension, up to isomorphism (@prop:mstr-diagram).
- A partial elementary map extends to an elementary embedding of the whole structure, if the target may grow (@thm:mstr-extend-map). So equivalent structures have a common elementary extension (@cor:mstr-common-extension).
- The union of an elementary chain is an elementary extension of each member (@thm:mstr-elementary-chain).
- A structure has elementary substructures that contain a given set $X$, of each size from $\lvert X \rvert + \lvert \mathcal{L} \rvert$ up to its own size (@thm:mstr-downward). A theory with an infinite model has a model of each size from $\lvert \mathcal{L} \rvert$ on (@cor:mstr-each-size).
- A theory with models, without finite models, and with one model of one size $\kappa \geq \lvert \mathcal{L} \rvert$ is complete (@thm:mstr-vaught). This covers infinite sets, vector spaces, dense orders and algebraically closed fields (@prop:mstr-spectra).
- $\operatorname{dcl}$ and $\operatorname{acl}$ are closure operators with finite character (@prop:mstr-closure-rules), and they do not change in an elementary extension (@prop:mstr-closure-extension).
- $\mathfrak{M}^{\mathrm{eq}}$ has the classes of definable equivalence relations as elements. A formula about classes is a formula about representatives (@prop:mstr-eq-formulas).
- A code is a real tuple that takes the place of a class. A field has codes for pairs (@ex:mstr-codes-field), and an infinite set has none for the pairs of two different elements (@prop:mstr-pairs).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi(\mathfrak{M})$ | the set of the tuples in $\mathfrak{M}$ that satisfy $\varphi$ | @sec:mstr-opening |
| $\operatorname{Th}(\mathfrak{M})$ | the set of the sentences that are true in $\mathfrak{M}$ | @sec:mstr-opening |
| $\lvert \mathcal{L} \rvert$ | the number of formulas of $\mathcal{L}$, at least $\aleph_0$ | @sec:mstr-opening |
| $\mathcal{L}(A)$ | $\mathcal{L}$ with a constant $c_a$ for each $a \in A$ | @sec:mstr-expansions |
| $\mathfrak{M}_A$ | $\mathfrak{M}$ with the names $c_a$ for $a \in A$ | @sec:mstr-expansions |
| $\operatorname{Diag}(\mathfrak{M})$ | the atomic diagram of $\mathfrak{M}$ | @sec:mstr-diagrams |
| $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ | the elementary diagram of $\mathfrak{M}$ | @sec:mstr-diagrams |
| $I(T, \kappa)$ | the number of models of $T$ of size $\kappa$ up to isomorphism | @sec:mstr-vaught |
| $\operatorname{dcl}(A)$ | the definable closure of $A$ | @sec:mstr-closure |
| $\operatorname{acl}(A)$ | the algebraic closure of $A$ in a structure | @sec:mstr-closure |
| $\mathfrak{M}^{\mathrm{eq}}$ | $\mathfrak{M}$ with its imaginary elements | @sec:mstr-imaginaries |
| $T^{\mathrm{eq}}$ | the theory of the structures $\mathfrak{M}^{\mathrm{eq}}$ | @sec:mstr-imaginaries |
| $\pi_E$ | the map that sends a tuple to its class $a / E$ | @sec:mstr-imaginaries |
