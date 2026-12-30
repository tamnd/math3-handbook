---
title: Notes
---

## History

The story of the chessboard is old, and it comes in many forms. About the year 1000, the scholar al-Biruni worked out the rice on the board in his book on the calendars of many peoples. He did not double 63 times. He squared: the count on square 2 is 2, its square is the count on square 3, the next square is the count on square 5, and so on to $2^{32} = 4\,294\,967\,296$ on square 33. One more squaring gives $2^{64}$, and the total is one less: $18\,446\,744\,073\,709\,551\,615$ grains [@biruni1879]. His total uses the fact of @fig:dbl-sum, that each square holds one grain more than all the squares before it. @exr:dbl-squaring follows his steps (@fig:dbl-biruni).

::: figure fig:dbl-biruni {fig=s18-dbl-biruni width=0.55}
The squaring chain of al-Biruni. The marked squares 2, 3, 5, 9, 17 and 33 hold 2, 4, 16, 256, $65\,536$ and $2^{32}$ grains. The count on each marked square is the square of the count on the marked square before it.
:::

In 1202 Fibonacci put the doubling of the chessboard into his Liber Abaci, a book that helped to spread the Hindu-Arabic numerals in Europe. The same chapter has his problem of the rabbits [@sigler2002, Chapter 12]. In 1883 Édouard Lucas brought out the puzzle of the towers of Hanoi. Its legend tells of 64 golden discs, which need $2^{64} - 1$ moves, the number of the chessboard again [@lucas1893]. @exr:dbl-hanoi proves this.

The inequality of @prop:dbl-bernoulli carries the name of Jacob Bernoulli of Basel, who used it in his work on infinite series. His book on chance, Ars conjectandi, came out in 1713, after his death [@bernoulli1713]. Bernoulli also studied money that earns interest more and more often. Chapter 6 follows that question to the number $e$.

## Where it goes

All exponents in this chapter are integers. The question at the end of @sec:dbl-back-in-time, the factor for a step of one minute, needs roots, and Chapter 2 defines them and the fractional exponents. Chapter 3 goes on to every real exponent, and Chapter 4 draws $y = a \cdot b^x$ as a function. Chapter 5 applies growth by a factor to money, and Chapter 10 measures growth and decay by the time they take to double or to halve. The question "after how many steps?" of the check questions needs logarithms, the subject of Chapter 7.

The rows $a, ab, ab^2, \dots$ of this chapter are geometric sequences, and the doubling sum is a geometric series. S20 Sequences and Series studies both, and turns the ladder of the proof of @prop:dbl-bernoulli into proof by induction. The race of @sec:dbl-linear returns in N1 Calculus, which proves that $b^x$ grows faster than every power of $x$. Simmons [@simmons1981] and Axler [@axler2012] treat the same material for a precalculus course, and Wu [@wu2020c] explains it for teachers.
