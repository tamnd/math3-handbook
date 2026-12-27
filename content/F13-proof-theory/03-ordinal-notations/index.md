---
title: Ordinal notations up to ε₀
---

Put a box with the number 2 on a table. The number is the level of the box. In each move take one box away. If its level was 2 or 1, put three new boxes on the table, each one level lower. If its level was 0, put nothing. @fig:onot-opening shows the first four moves of one game. After some moves the table is empty. How many moves are there?

::: figure fig:onot-opening {fig=f13-onot-opening width=1.0}
The first four moves of a game. A box shows its level, and the box with the thick edge is the one that the next move takes away. Under each state is the ordinal that this chapter gives to it. In each move it becomes smaller.
:::

A number answers this question. In a freer game no number can do it, since the player chooses during the game how many boxes come. That game ends too, and the reason is an ordinal that becomes smaller in each move.

The ordinals of such games have finite names. The names are strings of signs, or finite trees, and a machine can compare them and compute with them. Chapter 4 proves with these names that Peano arithmetic is consistent, and Chapters 5 and 6 measure with them how fast functions can grow. This chapter builds the tools. @sec:onot-codes defines the names, which we call codes. The next three sections add them, count them and walk down from them. In @sec:onot-arithmetic a weak theory learns to use the codes. @sec:onot-pathological shows what can go wrong with a badly chosen order. @sec:onot-multisets comes back to the boxes, with levels from any well-founded order.

## Goals

After this chapter you can:

- write each ordinal below $\varepsilon_0$ as a code, and compare two codes by hand and with a program;
- add codes in two ways, and say what each of the two sums is good for;
- compute the norm of a code, and list all codes of a small norm;
- walk down from a code with a fixed number, and say which codes the walk meets;
- say which facts on codes $\mathsf{PRA}$ proves, and what it means that a theory has transfinite induction up to a code;
- explain why the type of an order says little if one does not say how the order is given;
- prove that a program stops, by an order on finite multisets.

## Prerequisites

From F3 you need well-orders and their types (@def:wo-order-type), well-founded relations (@def:tfr-well-founded), the arithmetic of ordinals (@prop:oar-add-laws and @prop:oar-exp-laws), Cantor normal form (@thm:oar-cantor-normal-form) and the ordinal $\varepsilon_0$ (@prop:oar-epsilon-zero). From F5 you need primitive recursive functions, with the coding of sequences (@prop:prec-coding) and recursion on all smaller values (@prop:prec-course-of-values). From Chapter 1 you need the theory $\mathsf{PRA}$ (@def:hilp-pra) with @lem:hilp-indicator and @lem:hilp-computes. The end of @sec:onot-arithmetic and @sec:onot-pathological also use the sentence $\mathrm{Con}_{\mathsf{PA}}$ (@sec:hilp-arithmetization) and the second incompleteness theorem (@thm:hilp-second). Two of the harder exercises use the halting problem (@thm:halt-halting) and the limit lemma (@thm:ahier-limit). Chapter 2 is not needed.
