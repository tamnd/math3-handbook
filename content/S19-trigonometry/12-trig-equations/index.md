---
title: Solving trigonometric equations
---

In Chapter 7 we found a model for the depth of the water in a harbour, in metres, $t$ hours after midnight:
$$ d(t) = 2.7 + 1.9\cos\frac{2\pi(t - 3)}{12.4} . $$
A boat needs a depth of 2 m. At what times can it enter the harbour? @fig:teq-tide shows the answer on the graph: the boat can enter while the wave lies above the line $d = 2$. To find the exact times we must solve the equation $d(t) = 2$, which is
$$ \cos\frac{2\pi(t - 3)}{12.4} = -\frac{0.7}{1.9} . $$

::: figure fig:teq-tide {fig=s19-teq-tide width=0.9}
The depth $d(t)$ of the water over one day and the line $d = 2$. They meet four times. Between the first two times and between the last two, the depth is less than 2 m.
:::

The arccosine of Chapter 11 gives one solution of this equation. But the graph meets the line four times in one day, and infinitely often if we continue the graph. In this chapter we learn to find all the solutions from one of them.

::: note {for=teachers}
Section 1 finds all the solutions of $\sin x = a$, $\cos x = a$ and $\tan x = a$ from the principal values of Chapter 11. Section 2 selects the solutions in an interval and solves the tide problem. Section 3 turns harder equations into basic ones with algebra and identities, and warns against division by an expression that can be 0. Section 4 solves $a\sin x + b\cos x = c$ in two ways. Ask students to sketch the graph and the line before they compute, as the front matter suggests. The sketch tells them how many solutions to expect in each period.
:::

## Goals

After this chapter you can:

1. find all the solutions of $\sin x = a$, $\cos x = a$ and $\tan x = a$, and write them with a whole number $k$;
2. find the solutions of an equation in a given interval, and check their number with a sketch of the graph;
3. solve equations that become basic ones after a substitution, a factorisation or an identity, without the loss of a solution;
4. solve $a\sin x + b\cos x = c$, and use trigonometric equations in models of waves.

## What you need

From Chapter 7 you need the period $2\pi$ of the sine and the cosine (@thm:wav-period), the period $\pi$ of the tangent (@prop:wav-tan-period) and the zeros of the three functions (@prop:wav-zeros). From Chapter 8 you need the rule $\sin^2 x + \cos^2 x = 1$ (@thm:idn-pythagorean). From Chapters 9 and 10 you need the addition and the double angle formulas, the form $R\sin(x + \varphi)$ (@thm:afm-harmonic) and the substitution $t = \tan\frac{x}{2}$ (@thm:dha-t). From Chapter 11 you need $\arcsin$, $\arccos$ and $\arctan$. From S15 you need the solution of a quadratic equation.
