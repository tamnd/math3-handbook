---
title: Notes
---

## History

J. Lagrange introduced the multipliers for constraints that are equations in his mechanics [@lagrange1788]. W. Karush proved the conditions for inequality constraints in a master's thesis of 1939 that was never published [@karush1939]. F. John gave the conditions with a multiplier for the objective and without a qualification [@john1948]. H. Kuhn and A. Tucker found the conditions again, with a constraint qualification and the saddle point form, and their paper made them widely known [@kuhn1951]. M. Slater gave the condition of a strictly feasible point in a report of the Cowles Commission [@slater1950]. O. Mangasarian and S. Fromovitz introduced their weaker qualification [@mangasarian1967]. H. Markowitz posed the portfolio problem in 1952 [@markowitz1952]. Kuhn later told the story of the theorem and gave Karush the credit [@kuhn1976], and since then the conditions carry three names.

## Where it goes

Chapter 4 reads @thm:kkt-convex-slater as strong duality, with the multipliers as the unknowns of the dual problem. Chapter 5 shows that for a linear program complementary slackness ties a vertex to a dual solution. Chapter 6 runs the fixed-point form @eq:kkt-fixed-point as the projected gradient method. Chapter 9 solves the KKT conditions with complementary slackness relaxed to $\lambda_i g_i(x) = -t$, and lets $t$ go to $0$. Chapter 12 uses the conditions of the second order for problems that are not convex.

## Other books

J. Nocedal and S. Wright [@nocedal2006, Chapter 12] prove the KKT theorem and the conditions of the second order with the tangent and the linearized cones. S. Boyd and L. Vandenberghe [@boyd2004, Chapters 4 and 5] treat convex problems, Slater's condition and many applications, water-filling among them.
