---
title: Ore's condition and rings of fractions
---

A commutative domain sits inside its field of fractions. A noncommutative domain asks for more. A fraction must have its denominator on one side, and we put it on the left: $s^{-1} r$. To add $s^{-1} r$ and $t^{-1} u$ we need a common left denominator, so $s$ and $t$ must have a common left multiple. This is the condition of Ore. The chapter builds rings of left fractions from it, finds the domains with a division ring of fractions, and shows that the Weyl algebra has one. Then it shows two surprises: a domain can sit in a division ring without being Ore, and some domains sit in no division ring at all.

::: figure fig:oreq-opening {fig=a18-oreq-opening width=0.9}
Left: in the Weyl algebra $A_1(k)$ the elements $x$ and $\partial$ have the common left multiple $x^2 \partial = (x \partial - 1) x$. Right: in the free algebra $k\langle a, b \rangle$ a nonzero left multiple of $a$ has all its words ending in $a$, and one of $b$ has all its words ending in $b$. So no nonzero element is a left multiple of both.
:::

## Goals

After this chapter you can:

- test a multiplicative set for the Ore condition and for reversibility, and build its ring of left fractions with sums and products of classes of pairs;
- compute with left fractions in the division ring $D_1(k)$ of the Weyl algebra, for example $x^{-1} \partial + \partial^{-1} x$;
- decide when a domain has a division ring of fractions, and prove that a left Noetherian domain has one;
- use the dichotomy of Jategaonkar: a domain over a field is Ore, or it contains a free algebra on two letters;
- give a free algebra inside a division ring, and state Malcev's condition, which every domain inside a division ring satisfies.

## Prerequisites

You need the [[ring-of-fractions|rings of fractions]] of commutative domains from A4 (@sec:idom-localization, @thm:idom-universal). You also need [[left-module|left modules]] (@def:lmod-left-module), the [[opposite-ring|opposite ring]] (@def:lmod-opposite-ring), the [[free-algebra|free algebra]] (@def:talg-free-algebra, @thm:talg-universal) and the chain conditions (@thm:noeth-equivalent, @def:flen-left-artinian). From Chapter 1 you need the Weyl algebra $A_n(k)$. Over every field $k$ it has a basis (@prop:weya-basis) and two filtrations (@def:weya-two-filtrations), and it is a Noetherian domain (@thm:weya-noetherian). When $k$ has characteristic $0$, it is also simple (@thm:weya-simple), and its center is $k$ (@prop:weya-centre). @sec:oreq-modules uses [[exact-sequence|exact sequences]] from A2.
