---
title: Notes
---

## History

Maxwell studied the governors of steam engines in 1868 [@maxwell1868]. He reduced their stability to the condition that all real roots, and the real parts of all complex roots, of an equation are negative. On the second page of the paper he writes that he has not been able completely to determine these conditions for equations of a higher degree than the third. Hurwitz answered the question in 1895 for each degree [@hurwitz1895]. On the first page, p. 273, he says that the question came from his colleague Stodola, who used the result for the regulation of the turbines at Davos. The theorem with the determinants that @cor:fbck-hurwitz-minors proves is on p. 274. Nyquist turned to amplifiers with feedback in 1932 [@nyquist1932]. His rule on p. 136 decides stability only from the curve that the complex gain of the open loop draws in the plane, and Chapter 8 proves it.

## Where it goes

Chapter 2 asks which states the control can reach. It uses the endpoint map of @thm:fbck-variational and the solution formula of @prop:fbck-linear. Chapter 4 places the roots of $\det(s I - A - B K)$ where we like, and the test of Hurwitz of @cor:fbck-hurwitz-minors decides whether a given gain works. Chapter 5 uses laws that are only continuous, and it says there what a solution of the closed loop is. Chapters 9 and 10 use @prop:fbck-start for an $f$ that has no derivative in $u$.

## Other books

The book of Sontag [@sontag1998] is the closest to this chapter. Its Chapter 1 compares feedback with control computed in advance. Its Chapter 2 computes the differential of the endpoint map and treats sampling, and its Appendix C proves existence for measurable controls. The book of Åström and Murray [@astrommurray2008] explains feedback for scientists and engineers with many examples in its first three chapters. Chapter 3 of the book of Coron [@coron2007] treats the controllability of nonlinear systems in finite dimension. Chapter 3 of the book of Liberzon [@liberzon2012] sets up control systems and the first variation of a cost. Bechhoefer [@bechhoefer2021] writes for physicists and has a chapter on the limits to control.
