---
title: Models of ZFC and absoluteness
---

The stage $V_4$ of the cumulative hierarchy has 16 elements. If these 16 sets were the whole world, which axioms of set theory would be true? @fig:absm-opening shows an answer for one axiom. The sets $a$ and $b$ are in $V_4$, and no element of $V_4$ contains both of them.

::: figure fig:absm-opening {fig=f9-absm-opening width=0.95}
The stages $V_0$ to $V_4$ as rows of dots. Each row contains the row below it, and the new sets of a stage are filled. The rings mark the two elements $a = V_3$ and $b = \{V_2\}$ of $V_4$. The pair $\{a, b\}$ is the hollow square above. It has the rank 4, so it lies outside $V_4$.
:::

A larger set $M$ can satisfy all the axioms that a proof uses, and it can still be countable. Then $M$ says that the real line is uncountable, and we see from outside that $M$ has only countably many reals. What does $M$ know, and what does it not know? Forcing starts from this question.

Section 1.1 asks it for $V_4$. Section 1.2 says what "true in $M$" means, and how a class turns into a proof of consistency. Section 1.3 finds out when each axiom is true in a transitive class. Sections 1.4 and 1.5 find the notions that keep their meaning in a transitive model. Section 1.6 uses all this for the axiom of foundation. Sections 1.7 and 1.8 build countable transitive models, and Section 1.9 gives the finite case to a program.

## Goals

After this chapter you can:

- relativize a formula to a class, and tell a schema of theorems from one theorem;
- turn a class model into a proof of relative consistency;
- test each axiom of ZFC in a transitive class, and in $H(\kappa)$;
- show that a notion is absolute with a $\Delta_0$ formula or with a recursion, and give notions that are not absolute;
- prove that foundation is consistent relative to the other axioms;
- build a countable transitive model of a finite list of axioms, and say what "let $M$ be a countable transitive model of ZFC" means;
- use a countable elementary submodel of $H(\theta)$ and its collapse;
- evaluate a formula in a finite transitive set with a program.

## Prerequisites

You need the axioms of ZFC, ordinals, cardinals and recursion from F3. From its Chapter 10 you need the stages (@def:cum-stage), the rank (@def:cum-rank) and the [[zf-reflection-principle|reflection principle]] (@thm:cum-reflection). The [[mostowski-collapse|collapse]] is @thm:tfr-mostowski. From F2 you need derivations, [[elementary-substructure|elementary substructures]], the downward theorem of Löwenheim and Skolem (@thm:lsk-downward), and Gödel's second theorem (@thm:inc-second).
