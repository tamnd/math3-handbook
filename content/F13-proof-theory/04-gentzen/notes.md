---
title: Notes
---

## History

G. Gentzen gave his first consistency proof for arithmetic in 1936 [@gentzen1936], and a second one in 1938 [@gentzen1938]. The second one works with finite derivations in the sequent calculus and changes them step by step (@exr:gent-finite-derivations). In 1943 he showed by the jump that arithmetic proves transfinite induction up to each ordinal below $\varepsilon_0$, and he showed without the second incompleteness theorem that it goes no further [@gentzen1943]. W. Ackermann found another proof of consistency in 1940, by the substitution method of Hilbert [@ackermann1940]. It uses the same ordinals.

K. Schütte put the rule with infinitely many premises in the place of induction and gave ordinals to the infinite derivations [@schutte1950]. The one-sided calculus with finite sets of formulas in Section 4.3 follows W. Tait [@tait1968]. G. Mints described the elimination of cuts in infinite derivations as an operation that writes its result step by step, with a rule that repeats its premise [@mints1978]. W. Buchholz showed that the steps of Gentzen's second proof come out of this operation, if one works with finite names [@buchholz1997]. Section 4.8 follows his paper.

An old objection to Gentzen's proof is that induction up to $\varepsilon_0$ is not provable in $\mathsf{PA}$, so the proof assumes something that $\mathsf{PA}$ does not give. This is right, and the second incompleteness theorem says that it must be so. But the rest of the proof needs much less than $\mathsf{PA}$. Section 4.8 uses $\mathsf{PRA}$, which has induction only for formulas without quantifiers, and one sentence about one computable function.

What an ordinal says about a theory was discussed by G. Kreisel [@kreisel1968] and later by M. Rathjen [@rathjen1999]. A draft by A. Bryce and R. Goré of February 2026 describes a version of Gentzen's proof that a proof assistant has checked [@brycegore2026]. The draft is not refereed, and no proof in this chapter rests on it.

## Where it goes

The walks through names in Section 4.8 end after a finite number of steps. Chapter 5 asks how many steps there are, and it gets a bound for each computable function that $\mathsf{PA}$ can prove to be total. Chapter 6 finds statements about numbers and finite sets that $\mathsf{PA}$ does not prove, because they imply such a descent principle. Chapter 11 does the work of this chapter again for theories of sets of numbers, with the ordinal $\Gamma_0$ in the place of $\varepsilon_0$. There the ranks of formulas are ordinals too. Chapter 12 looks at what lies beyond.

## Other books

The article of Schwichtenberg [@schwichtenberg1977] has the results of Sections 4.3 to 4.7 on a few pages. The book of Pohlers [@pohlers2009] treats infinite derivations and the boundedness theorem at length and goes on to larger ordinals. Chapter 2 of the book of Takeuti [@takeuti1987] has Gentzen's proof of 1938 in all details. The book of Schwichtenberg and Wainer [@schwichtenbergwainer2012] treats arithmetic with ordinals from the side of computable functions.
