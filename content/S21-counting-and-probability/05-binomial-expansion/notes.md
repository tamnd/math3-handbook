---
title: Notes
---

## History

The expansions of $(a + b)^n$ for small $n$ are old. Al-Karaji, who worked in Baghdad around the year 1000, computed $(a + b)^3$ and $(a + b)^4$, and he built a table of the coefficients that looks like Pascal's triangle on its side [@oconnor1999ka]. We know this work from the later writings of al-Samaw'al, who describes how al-Karaji filled the table, starting from ones. Al-Karaji argued from $n = 1$ to $n = 2$, and so on up to about $n = 5$, and then said that the process can go on without end. This is not yet a proof by induction, but it is a step towards it [@oconnor1999ka].

Blaise Pascal wrote his treatise on the arithmetical triangle in 1654. He proved some properties of its numbers by an argument that we now call induction [@edwards2002]. The book by Edwards tells the history of the triangle before and after Pascal.

Isaac Newton went further. In June 1676 he wrote a letter to Henry Oldenburg and described the general binomial theorem, which he had found twelve years before. In this letter he wrote fractional and negative exponents in the modern notation [@miller2026o]. His work on the binomial theorem used the methods of interpolation that John Wallis had published in his *Arithmetica infinitorum* of 1656 [@oconnor2002w; @wallis1656].

## Where it goes

Chapter 12 uses the binomial theorem with $a = 1 - p$ and $b = p$: the probabilities of 0, 1, ..., $n$ successes in $n$ trials are the terms of $\left((1 - p) + p\right)^n = 1$, so they add up to 1. The sum of @prop:bnt-chair gives the mean number of successes. In S24, the slope of the curve $y = x^n$ needs $(x + h)^n = x^n + n x^{n-1} h + \dots$, the first two terms of the theorem. N1 Calculus extends the theorem to $(1 + x)^r$ for every real $r$, as an infinite sum when $|x| < 1$. This is the general theorem that Newton found. D1 Discrete Mathematics uses $(1 + x)^n$ as the first example of a generating function, a polynomial that keeps a whole row of counts.

## Other books

Patrick [@patrick2007] gives the binomial theorem with many short problems from competitions, in the order of this chapter. Graham, Knuth and Patashnik [@graham1994, Chapter 5] collect a great number of identities of the binomial coefficients and prove them by algebra. Benjamin and Quinn [@benjamin2003] prove such identities by counting, as @prop:bnt-chair does, and give many more proofs of this kind.
