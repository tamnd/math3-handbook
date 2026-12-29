---
title: Notes
---

## History

Frisch proposed the logarithmic barrier for convex programs in 1955 [@frisch1955], and Fiacco and McCormick treated barrier methods in their book of 1968 [@fiacco1968]. Karmarkar's method of 1984 was an interior point method for linear programs with a polynomial bound [@karmarkar1984]. Renegar gave the first path-following method with a polynomial bound in 1988 [@renegar1988], and Gonzaga gave another in 1989 [@gonzaga1989]. Nesterov and Nemirovski found the class of self-concordant barriers, and with it path-following methods for every convex set with such a barrier [@nesterov1994]. The constants $\beta = 1/9$ and $\gamma = 5/36$ of @sec:pfol-short-step are those of Nesterov's lectures [@nesterov2018, Section 5.3]. Mehrotra's predictor and corrector method of 1992 became the basis of many solvers [@mehrotra1992].

Nesterov and Todd studied self-scaled barriers and the direction that carries their names in 1997 and 1998 [@nesterovtodd1997; @nesterovtodd1998]. Ye, Todd and Mizuno removed the need for a known interior point with the self-dual embedding in 1994 [@yetoddmizuno1994]. Allamigeon, Benchimol, Gaubert and Joswig brought tropical geometry to the question of the central path in 2018 [@allamigeonbenchimolgaubertjoswig2018], and Allamigeon, Gaubert and Vandame extended their bound to all self-concordant barriers in 2022 [@allamigeongaubertvandame2022].

## Where it goes

The methods of this chapter solve the conic programs of Chapters 8 to 10, and the barriers of Chapter 11 give their parameter $\nu$. Practical solvers use long steps, predictor and corrector steps, and the self-dual embedding. The question of a strongly polynomial algorithm for linear programs belongs to complexity theory, and @sec:pfol-limits shows that methods that follow the central path cannot answer it.

## Other books

Renegar's book, *A Mathematical View of Interior-Point Methods in Convex Optimization*, treats general convex programs [@renegar2001]. The survey of Nemirovski and Todd covers the theory of this chapter and of Chapter 11, with self-scaled barriers and their scaling points [@nemirovskitodd2008]. Wright's book is about primal-dual interior point methods for linear programs [@wright1997].
