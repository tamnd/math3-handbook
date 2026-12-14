---
title: Notes
---

## History

Mathematicians used limits for two thousand years before they defined them. Archimedes found the area of a parabolic segment by a sum of areas that shrink by the factor $\tfrac14$. He proved the result by a double reduction to absurdity: the area can be neither more nor less than $\tfrac43$ of the triangle. That argument has the logic of a limit, with no word for it. Newton spoke of ultimate ratios and Leibniz of infinitely small quantities, and their critics, as Berkeley in 1734, asked what such quantities are.

Augustin-Louis Cauchy gave the first working answer in his *Cours d'analyse* of 1821 [@cauchy1821]. He defined a limit in words: the successive values of a variable approach a fixed value as close as one wants. In his proofs he used inequalities with small quantities $\varepsilon$ and $\delta$, the same tools that the eighteenth-century theory of approximations had used to bound errors. Grabiner traces this line in [@grabiner1983]. Cauchy did not always keep the order of the quantifiers straight, and some of his theorems are false as he stated them.

Karl Weierstrass and his students in Berlin, from the 1850s on, wrote the definition with quantifiers in the form of @def:sequence-limit, with no motion and no variable that "approaches". Eduard Heine published the Weierstrass form in 1872. The notation $\lim$ with the arrow $n \to \infty$ below it came into use in the early twentieth century.

## Where it goes

Chapter 3 proves that a sequence converges without knowing its limit: a bounded monotone sequence converges, and so does a Cauchy sequence. It also defines the number $e$ as the limit of $(1 + 1/n)^n$. Chapter 4 treats a series as the sequence of its partial sums, and @prop:geometric-sequence-limit gives the geometric series at once. Chapter 5 defines the limit of a function and links it to limits of sequences, and the $\varepsilon$ and $\delta$ form of continuity follows the same game as @sec:seq-limit-definition. In later volumes the band $\lvert a_n - L \rvert < \varepsilon$ becomes a ball in a metric space, and then a neighbourhood in a topological space; the proofs of this chapter carry over almost word for word.

## Other books

[@abbott2015, Chapter 2] covers the same ground with many good exercises, and starts with a puzzle about rearranged series. [@spivak2008, Chapter 22] treats sequences after the limits of functions, with a long set of problems. [@rudin1976, Chapter 3] states the results for metric spaces, short and complete. [@polya1972, Part One] is a collection of harder problems on sequences, and @exr:seq-sine-iteration is one of them.
