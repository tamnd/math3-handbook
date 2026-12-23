---
title: Notes and history
---

## History

Banach and Tarski published their paradox in 1924 [@banachtarski1924]. Von Neumann's paper of 1929 studies the groups with an invariant mean, and it finds the free group behind the paradox [@vonneumann1929c]. Følner's condition with finite sets is from 1955 [@folner1955]. Day's paper on invariant means has the word "amenable" in its title [@day1957].

Wiener proved a maximal inequality for balls in several dimensions in 1939 and used it for several commuting flows [@wiener1939]. Calderón's note of 1968 treats the step from the group to the system [@calderon1968], which we used in @prop:flr-maximal. Lindenstrauss proved the pointwise theorem for tempered sequences in 2001 [@lindenstrauss2001].

## Where it goes

N51 studies amenable groups further, also groups that are not countable. N43 studies recurrence for larger groups. Einsiedler, Katok and Lindenstrauss proved by a study of invariant measures that the exceptions to Littlewood's conjecture have the Hausdorff dimension $0$ [@einsiedlerkatoklindenstrauss2006].

## Other books

Einsiedler and Ward treat groups that need not be countable [@einsiedler2011, Chapter 8]. The book of Kerr and Li is about actions of countable groups, with entropy and sofic groups [@kerrli2016]. Glasner builds the theory for general groups on joinings [@glasner2003].

Mathlib has Følner sequences as `IsFoelner`, for a group that acts on a measure space, and `IsFoelner.amenable` gives an invariant mean [@mathlib2026]. A definition of amenable groups is still missing there, as the file itself says.
