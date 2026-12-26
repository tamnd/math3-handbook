---
title: Beyond the exponent
---

In its exponent an algebraic irrational number is like almost every real number. Finer questions ask if this holds for the smaller terms too. Almost nothing is known.

## Lang's question

For almost every real $\alpha$ the inequality $\lvert\alpha - p/q\rvert < 1/(q^2\log q)$ has infinitely many solutions, and $\lvert\alpha - p/q\rvert < 1/(q^2(\log q)^{1+\varepsilon})$ has only finitely many (@exr:drot-almost-all and Chapter 11). Lang asked if the second statement holds for every algebraic irrational $\alpha$ and every $\varepsilon > 0$ [@lang1991].

::: remark rem:drot-lang-open (An open question)
On 2026-12-24 Lang's question is open for every algebraic number of degree at least $3$, as far as we know. For quadratic numbers the answer is yes, since their partial quotients are bounded (@exr:drot-quadratic).
:::

## The continued fraction of the cube root of 2

In partial quotients Roth's theorem says that $\log a_{n+1}/\log q_n \to 0$, and Lang's question asks if $a_{n+1} \leq (\log q_n)^{1+\varepsilon}$ for every $\varepsilon > 0$ and all large $n$.

The program `examples/T8/roth/drot_cfrac.go` computes the first hundred partial quotients of $\sqrt[3]2$ with integers: from the polynomial $f = x^3 - 2$ it takes the integer part $a$ of the real root, and it goes on with $x^3f(a + 1/x)$. The largest of them is $a_{35} = 534$. Among the hundred, $39$ are equal to $1$, against the share $\log_2\frac43 \approx 41.5\%$ that the law of Gauss and Kuzmin (@prop:cfr-gauss-kuzmin) predicts for almost every number. @fig:drot-cube-root compares the frequencies.

::: figure fig:drot-cube-root {fig=t8-drot-cube-root width=0.85}
The frequencies of the values $1, 2, \dots, 9$ and of the values $10$ and more among the first hundred partial quotients of $\sqrt[3]2$ (bars), with the probabilities $\log_2(1 + 1/(k(k + 2)))$ of the law of Gauss and Kuzmin (points).
:::

It is not known if the partial quotients of $\sqrt[3]2$ are bounded (@rem:drot-bounded).

::: example ex:drot-exponent-tenth (A number with exponent 2.1)
The construction of Chapter 2 with $\mu = 2.1$ takes $a_0 = 0$, $a_1 = 2$ and $a_{n+1} = \lfloor q_n^{1/10}\rfloor$. It gives
$$ \xi = [0; 2, 1, \dots, 1, 2, 2, 2, 2, 2, 3, 3, 4, 4, 5, 6, 7, 9, 11, 15, 19, 26, 37, \dots] , $$
with fourteen ones, since $q_{14} < 2^{10} \leq q_{15}$. By @thm:dcfr-exponent its exponent is $2.1$. By Roth's theorem it is not algebraic: an algebraic number of degree $1$ has exponent $1$, and an irrational one has exponent $2$. Liouville's theorem cannot show this, since it allows the exponent $n$ for degree $n$.
:::

## Vojta's conjecture

Vojta found a dictionary between Diophantine approximation and the theory of values of meromorphic functions. His conjecture extends Roth's theorem from the line to all smooth projective varieties [@vojta1987].

On 2026-12-24 a preprint of December 11, 2026 [@openai2026al], which is not refereed, claims an effective form of Vojta's truncated height conjecture over number fields. @rem:drot-ineffective says what this would give for Roth's theorem. The claim does not touch bounded partial quotients or Lang's question. No proof in this book rests on it.

Chapter 9 takes the method to several numbers at once. Another theorem of Roth, on arithmetic progressions of length three in dense sets of integers, is in N16 Chapter 11 and D7 Chapter 5.

::: check chk:drot-beyond
1. Which partial quotient of $\sqrt[3]2$ gives the convergent $p_{34}/q_{34}$ its exponent $2.16$, by @thm:dcfr-exponent?
2. If $a_{n+1} \leq (\log q_n)^3$ for all large $n$, which exponent of $\log q$ does that give in $\lvert\alpha - p_n/q_n\rvert > 1/(q_n^2(\log q_n)^k)$?
3. Why is the number $\xi$ of @ex:drot-exponent-tenth irrational?
:::
