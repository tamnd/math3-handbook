---
title: Ordinal arithmetic and the Cantor normal form
---

Start with the number 4 and write it in base 2, as $2^2$. Now change each 2 into a 3, which gives $3^3 = 27$, and subtract 1. You get 26. Write 26 in base 3, change each 3 into a 4, and subtract 1 again. The numbers grow fast: 4, 26, 41, 60, 83, 109, and so on. Yet the sequence reaches 0 in the end. The proof of this fact puts an ordinal next to each number, and the ordinals fall at each step. @fig:oar-opening shows the first terms.

::: figure fig:oar-opening {fig=f3-oar-opening width=0.95}
The Goodstein sequence that starts at 4. The left panel gives the first values, on a log scale; they increase for a long time. The right panel gives the ordinal of each term, read from the same notation with $\omega$ in place of the base. The ordinals go down at each step, and a descending sequence of ordinals is finite.
:::

To make this proof work, you need to add, multiply and raise ordinals to powers. This chapter defines the three operations by transfinite recursion, and shows that each one also has a meaning as an order. A sum puts one well-order after another, and a product puts copies of one well-order in a row. Most of the laws of the natural numbers hold, but not all: $1 + \omega = \omega$, while $\omega + 1$ is larger than $\omega$. Then the chapter writes each ordinal in a normal form, the Cantor normal form, which is a base-$\omega$ notation. The ordinals below $\varepsilon_0$ have normal forms that are finite trees, and a program can compare, add and multiply them. The last sections prove Goodstein's theorem and state the same facts in Lean.

## Goals

After this chapter you can:

- add, multiply and raise ordinals to powers, by the recursion and as order types;
- tell which laws of arithmetic hold for ordinals, and give a counterexample for each law that fails;
- divide an ordinal by a nonzero ordinal with a remainder;
- write an ordinal in Cantor normal form, and compare, add and multiply ordinals in that form, by hand and with @alg:oar-compare, @alg:oar-add and @alg:oar-mul;
- describe $\varepsilon_0$ as the least ordinal $\varepsilon$ with $\omega^\varepsilon = \varepsilon$;
- prove that each Goodstein sequence reaches 0;
- read the Mathlib statements `Ordinal.one_add_omega0`, `Ordinal.div_add_mod` and `Ordinal.CNF`.

## Prerequisites

You need the ordinals of Chapter 3: well-orders and their order types (@def:wo-order-type), the order of ordinals and the supremum of a set of ordinals (@prop:wo-sup), and successor and limit ordinals (@prop:wo-three-kinds). You need transfinite induction and recursion from Chapter 4 (@thm:tfr-induction, @thm:tfr-recursion), with normal functions and their fixed points (@def:tfr-normal, @thm:tfr-fixed-point). Section 5.8 uses the Lean of F1, Chapter 12, and of Section 3.8.
