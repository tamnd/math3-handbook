---
title: Notes
---

## History

Hilbert had a first version of the program in a lecture at Heidelberg in 1904 [@zach2007]. He came back to it after 1917, with P. Bernays as his closest partner. His lecture of 1925 on the infinite is the best known account, with the comparison of ideal statements and ideal points [@hilbert1926]. W. Ackermann, J. von Neumann and others looked for consistency proofs for parts of arithmetic. The two volumes of Hilbert and Bernays collect the results [@hilbertbernays1968; @hilbertbernays1939].

K. Gödel announced his theorems in 1930 and published them in 1931 [@godel1931]. He wrote that the second theorem does not contradict the view of Hilbert, because there could be finitary proofs that cannot be written in the system. The second volume of Hilbert and Bernays has the first full proof of the second theorem, from conditions on the provability formula. The three conditions in our form come from M. Löb, who used them for his theorem [@lob1955].

T. Skolem had built arithmetic from recursion and without quantifiers before $\mathsf{PRA}$ had a name [@skolem1923]. That this theory is the exact form of finitary reasoning is the thesis of W. W. Tait [@tait1981]. J. B. Rosser changed the notion of proof to improve the first theorem [@rosser1936]. S. Feferman studied how consistency statements depend on the formula for the axioms [@feferman1960], and @exr:hilp-strange-axioms follows his idea. T. Arai found formulas of the kind of Rosser for which the second or the third derivability condition holds [@arai1990].

## Where it goes

Chapter 2 starts with the tool of the book, cut elimination. Chapter 4 proves that $\mathsf{PA}$ is consistent, with $\mathsf{PRA}$ and one more principle, and it uses the coding of @sec:hilp-arithmetization. Chapter 8 finds $\mathsf{PRA}$ inside $\mathsf{PA}$ and proves that small parts of $\mathsf{PA}$ contain it. There the facts of @def:hilp-contains-pra get their proofs. Chapter 10 has conservative extensions with sets, which are the best modern answers to @eq:hilp-remaining-question.

The three derivability conditions can be read as laws for a sign $\Box$, without any arithmetic. With the theorem of Löb as a further law they form a modal logic, the logic of provability. It describes exactly what $\mathsf{PA}$ proves about its own provability formula [@boolos1994]. We do not treat it in this book.

## Other books

The survey of Zach [@zach2007] has the history and the philosophical discussion, with many references. The book of Lindström [@lindstrom2017] goes further in the subjects of @sec:hilp-second, @sec:hilp-relative and @sec:hilp-speedup: consistency statements, interpretations, partial conservativity and the length of proofs. The textbook of Smith [@smith2013] is a slower way through the incompleteness theorems, with the derivability conditions.
