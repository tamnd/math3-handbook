---
title: Notes
---

## History

Post made the recursively enumerable sets an object of study in 1944 [@post1944]. He proved the complement theorem, asked whether every undecidable c.e. set is as hard as $K$, and built simple sets in his attempt to answer. Kleene proved the recursion theorem in 1938, in a paper on notations for ordinals [@kleene1938], and his book made it a standard tool [@kleene1952]. Rice [@rice1956] and Shapiro [@shapiro1956] characterized the c.e. classes of sets and functions in 1956, after Rice's theorem of 1953 [@rice1953]. Hofstadter named quines in 1979 [@hofstadter1979], and Thompson described his compiler in his Turing Award lecture, published in 1984 [@thompson1984]. Soare argued in 1996 for the words "computable" and "computably enumerable" in place of "recursive" and "recursively enumerable" [@soare1996].

## Where it goes

Chapter 9 proves the incompleteness theorems of F2 from the halting problem, with recursively inseparable sets and Tennenbaum's theorem. Chapter 10 classifies sets such as $\mathrm{Tot}$ and $\mathrm{Fin}$ by the number of alternating quantifiers in their definitions. Chapter 11 compares c.e. sets by reductions with an oracle, and answers the question of Post by the priority method. Chapter 13 shows that the c.e. sets are exactly the sets defined by polynomial equations.

## Other books

[@rogers1967] treats c.e. sets, index sets and the recursion theorem with informal algorithms, close to this chapter. [@cutland1980] proves the same results for register programs. [@mathlib2026] has c.e. predicates as `REPred`, the complement theorem as `ComputablePred.computable_iff_re_compl_re`, and the recursion theorem as `Nat.Partrec.Code.fixed_point`.
