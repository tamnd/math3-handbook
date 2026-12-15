---
title: Notes
---

## History

Questions that lead to exponential equations are old. Maor describes a clay tablet from Mesopotamia, from about 1700 BC and now in the Louvre, which asks how long money takes to double at 20 % interest each year [@maor1994]. In our words, the question is $1.2^x = 2$. Its exact answer is $\log_{1.2} 2 \approx 3.802$ years. The scribes had no logarithms. As Maor explains, they found that the answer is between 3 and 4, since $1.2^3 = 1.728$ and $1.2^4 = 2.0736$. Then they placed it on the straight line between these two points, which gives about $3.787$. This method gives a good value for a question that needed three more millennia for an exact answer.

The exact answer came with the logarithm. Napier published his tables in 1614, and Briggs his tables of common logarithms in 1624. With these tables, the solution $x = \frac{\log 2}{\log 1.2}$ needs two lookups and one division. For more than three centuries, astronomers, bankers and engineers solved exponential equations in this way, until the electronic calculator replaced the tables.

## Where it goes

Chapter 10 uses @thm:xeq-solve for half-lives, doubling times and the decibel and pH scales. Chapter 11 fits exponential models to data, with logarithmic scales.

Equations such as $2^x = x^2$ or $e^x = 3x$ mix a power with a polynomial. No logarithm solves them exactly. We find their solutions by halving an interval, as in Chapter 4, or by the faster method of Newton in N1 Calculus. S20 Sequences and Series uses @thm:xeq-solve to find how many terms of a geometric sequence pass a given bound.

## Other books

Axler [@axler2012] solves exponential and logarithmic equations with full attention to domains. Simmons [@simmons1981] gives a short and clear treatment. Rusczyk and Crawford [@rusczyk2008] have many harder problems, with substitutions such as $u = b^x$.
