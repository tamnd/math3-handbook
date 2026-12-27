---
title: How fast can a sure thing grow?
---

Here are four functions from $\mathbb{N}$ to $\mathbb{N}$, each with a program.

- The *double* $d(x) = 2x$. The program begins with 0 and adds 2, and it does this $x$ times.
- The *power* $p(x) = 2^x$. The program begins with 1 and calls the program for $d$, and it does this $x$ times.
- The *tower* $t(x)$, with $t(0) = 1$ and $t(x + 1) = 2^{t(x)}$. The program begins with 1 and calls the program for $p$, and it does this $x$ times.
- The *Ackermann function* on the diagonal, $a(x) = A(x, x)$. Its program works with a stack, by the equations of @def:prec-ackermann.

The values are small only at the beginning. The first five values of $t$ are $1, 2, 4, 16, 65\,536$, and $t(5) = 2^{65\,536}$ has 19 729 digits. The first four values of $a$ are $1, 3, 7, 61$. The next one is $a(4) = A(4, 4) = t(7) - 3$, and nobody can write it down (@fig:ptot-opening).

## Four reasons to stop

Why does each program stop for each input? For $d$ one induction on $x$ is enough: if the loop has done $x$ rounds, it can do one more. For $p$ the same induction works, but each round now calls another program. So we need the sentence "the program for $d$ stops for each input" before we begin. For $t$ we need the same sentence about $p$, and it was proved with the sentence about $d$. The proofs stand on each other's shoulders.

Where does this lead? Let $f$ be a function whose program stops for each input. Then "do $f$ again and again, $x$ times" also stops for each input. One loop leads from $f$ to a new function, and one induction leads from the sentence about $f$ to the sentence about the new function. With $k$ loops inside each other we get $k$ inductions, one after another.

For $a$ this is not enough. To compute $A(m, m)$ we need about $m$ loops inside each other, and $m$ is the input. So we have to prove the sentence
$$ \text{for each } n \text{ the computation of } A(m, n) \text{ stops} $$
by an induction on $m$. This sentence begins with "for each $n$", and the induction step uses it for one value of $n$ after another. The induction formula itself speaks about all inputs. That is a stronger use of induction than before.

The stronger the reason, the faster the function. This is the subject of the chapter, and it holds in both directions. A function that grows fast enough needs a strong principle to prove that its program stops. And if a theory has only weak principles, the functions that it can handle grow slowly.

## A row of functions

To measure growth we use one simple row of functions in the place of $d$, $p$ and $t$. The first one adds 1. Each function repeats the one before, and the number of repetitions depends on the input:
$$ F_0(n) = n + 1 , \qquad F_{k + 1}(n) = \underbrace{F_k(F_k( \cdots F_k}_{n + 1 \text{ times}}(n) \cdots )) . $$
We compute $F_1(n)$: begin with $n$ and add 1, and do this $n + 1$ times. So $F_1(n) = 2n + 1$. For $F_2(1)$ apply $F_1$ twice, beginning with 1: this gives $3$ and then $7$. For $F_3(1)$ apply $F_2$ twice, beginning with 1. This gives $7$ and then
$$ F_3(1) = F_2(7) = 2047 . $$
You find a formula for $F_2$ in @exr:ptot-formulas. The next value $F_3(2)$ applies $F_2$ three times, to $2$, to $23$ and to $402\,653\,183$. The result has $121\,210\,695$ digits. In a book like this one it would fill tens of thousands of pages.

The row has one function for each natural number. None of them grows as fast as $a(x) = A(x, x)$ from some argument on, as we will see in @sec:ptot-fast. But one can go on. The function
$$ F_\omega(n) = F_{n + 1}(n) $$
runs along the row, and it grows faster than each $F_k$. We can repeat it to get $F_{\omega + 1}$, and repeat this one. In Chapter 3 we built names for all ordinals below $\varepsilon_0$ and gave each limit a fundamental sequence. So the row of functions can be continued up to $\varepsilon_0$, and even one step more.

Three questions are left.

- What exactly does it mean that $\mathsf{PA}$ proves that a function is total? A theory speaks about programs and not about functions. This is the subject of the next section.
- For which $\alpha$ does $\mathsf{PA}$ prove that $F_\alpha$ is total? Section 5.5 shows that this holds for all $\alpha < \varepsilon_0$.
- Are there other functions, perhaps slow or strange ones, that $\mathsf{PA}$ proves total by some trick? Section 5.7 says that each of them has a program whose running time is below some $F_\alpha$ with $\alpha < \varepsilon_0$.

::: check chk:ptot-opening

1. Which sentence about $p$ does the proof use that the program for the tower $t$ stops?
2. Compute $F_1(3)$ and $F_2(2)$ from the definition, with all steps.
3. Why can one not write a program for $a(x) = A(x, x)$ with a fixed number of loops whose numbers of rounds are fixed before each loop begins?
:::
