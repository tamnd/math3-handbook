---
title: Omitting types and countable models
---

Take all the sentences that are true in the natural numbers with addition and multiplication. Each model of these sentences contains the values of the numerals $0, 1, 2, \dots$, and they form an initial segment. Some models have more: an element above all the numerals. The numbers themselves are a model that has no such element. So a model must contain some elements, and it can leave out others. @fig:omty-opening shows the picture.

::: figure fig:omty-opening {fig=f8-omty-opening width=0.68}
A model of the true sentences of arithmetic. The values of the numerals $0, 1, 2, \dots$ are in each model, and they form an initial segment. The cloud above them holds the nonstandard elements. It is not empty in some models, and it is empty in the standard model.
:::

Chapter 7 described elements by types, and it built models that realize many types. This chapter goes the other way. It asks which types a model can omit, and it uses the answer to study the countable models of a complete theory.

The answer is the omitting types theorem. A type that one formula isolates is realized in each model of a complete theory. In a countable language, a countable model can omit each type that no formula isolates, and countably many such types at one time. From this theorem come the smallest model of a theory, which is the prime model, and the theorem of Ryll-Nardzewski. It says that a complete theory in a countable language has one countable model up to isomorphism exactly when it has finitely many types in each number of variables. We count the countable models. Their number is never 2, and if there are uncountably many types, the number is $2^{\aleph_0}$. Last, we omit types in models of arithmetic and add new elements above all old ones.

Section 8.1 looks at the true sentences of arithmetic. Section 8.2 defines isolated types, and Section 8.3 proves the omitting types theorem. Section 8.4 builds prime models, and Section 8.5 builds countable saturated models. Section 8.6 proves the theorem of Ryll-Nardzewski and counts types with a program. Section 8.7 counts the countable models in examples and proves that the number is never 2. Section 8.8 proves that the number of types is countable or $2^{\aleph_0}$. Section 8.9 builds end extensions of models of arithmetic.

## Goals

After this chapter you can:

1. decide if a type is isolated, and use isolated types in proofs;
2. build a countable model that omits countably many types;
3. find the prime model of a theory, or prove that it has none;
4. decide if a theory has one countable model, and count its types;
5. count the countable models of a theory in examples;
6. build elementary end extensions of models of arithmetic, and models of the negation of the Gödel sentence.

## Prerequisites

From F2 you need the compactness theorem (@thm:lsk-compactness), the test of Tarski and Vaught (@thm:lsk-tarski-vaught), Cantor's theorem (@thm:dfn-cantor), [[peano-arithmetic|Peano arithmetic]] (@def:pa-peano-arithmetic) with its [[nonstandard-model|nonstandard models]] (@prop:pa-standard-initial), and the first incompleteness theorem (@thm:inc-first). From F3 you need the laws of cardinal powers (@prop:crd-power-laws). From Chapter 1 you need new constants (@lem:mstr-new-constants), diagrams (@prop:mstr-diagram), [[partial-elementary-map|partial elementary maps]] (@def:mstr-partial-elementary), [[elementary-chain|elementary chains]] (@thm:mstr-elementary-chain) and Vaught's test (@thm:mstr-vaught). From Chapter 7 you need types, the space of types and saturated models. Section 8.4 uses the prime fields of Chapters 5 and 6, and Section 8.6 uses quantifier elimination from Chapter 4 (@thm:qelm-examples).
