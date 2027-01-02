---
title: Notes
---

## History

Bacaër tells the story of most results of this chapter. In 1760 Euler presented to the Berlin Academy a memoir on mortality and the multiplication of the human race. He assumed that a population and its births grow by a fixed factor each year [@bacaer2008, Chapter 4, page 19]. This gives the discrete form of the Euler-Lotka equation.

In 1911 Lotka took up the same problem with a continuous time, apparently without knowledge of Euler [@bacaer2008, Chapter 24, page 149; @sharpe1911]. He wrote the renewal equation for the births and the equation $\psi(r) = 1$. He noted that $\psi$ decreases from $+\infty$ to $0$, so that the root exists and is unique [@bacaer2008, Chapter 24, page 150]. @ex:popm-no-root shows that the first limit can fail when $k$ has a long tail. Lotka suggested that from every start the births behave like $b e^{rt}$, and that the age structure tends to the shape $e^{-ra} \ell(a)$ [@bacaer2008, Chapter 24, pages 150 to 151]. In two footnotes Bacaër adds that Fisher found the same equation independently in 1927, and that Feller proved the claim in 1941. In 1926 McKendrick wrote the partial differential equation for the density $n(t, a)$ [@bacaer2008, Chapter 18, pages 115 to 116; @mckendrick1926].

In 1945 Leslie published in Biometrika the matrix that has his name, for the females of a population of rats [@bacaer2008, Chapter 25, pages 153 to 154; @leslie1945]. He guessed that under some conditions the positive root is larger in modulus than all the other roots [@bacaer2008, Chapter 25, page 156]. @prop:popm-primitive gives the exact condition. A footnote of Li and Schneider tells of the earlier work of Bernardelli and of Lewis [@lischneider2002]. The beetle of @sec:popm-opening is Bernardelli's, in the form of Boardman and his coauthors [@boardman2007, page 6].

Cushing and Zhou related the growth rate of a matrix model to the net reproductive value; we read only their abstract [@cushingzhou1994]. The loggerhead turtles of @sec:popm-sensitivity come from Crouse, Crowder and Caswell [@crousecrowdercaswell1987]. The reading of @thm:popm-hamilton as a force of selection follows Baudisch [@baudisch2005]. Lewontin and Cohen [@lewontincohen1969] and Childs, Metcalf and Rees [@childsmetcalfrees2010] are the sources of @sec:popm-random-environment.

## What the model leaves out

All models of this chapter are linear. A real population does not grow by the factor $1.225$ for a hundred years. In @ex:popm-good-bad the mean after 100 years is $1.225^{100} = 6.5 \times 10^8$ times the start, and no habitat holds that. The matrix entries are means, so a small population also has the random effects of single births and deaths. The models count only females, and they assume that the entries do not change with time, except in @sec:popm-random-environment. The turtle matrix of @eq:popm-turtle has seven stages, but each entry comes from field data with its own error.

## Where it goes

Chapter 4 begins the part on epidemics. It computes $R_0$ with a next-generation matrix for several groups of hosts, with the Perron root of @sec:popm-r0, and it relates $R_0$ to the growth rate of an epidemic. Chapter 7 follows genes in a population, and Chapter 9 lets populations move in space.

## Further reading

By its title, the book of Caswell [@caswell2001] treats matrix models of populations; we did not open it. Bacaër [@bacaer2008] gives the history in short chapters, in French. By its title, the paper of Michel, Mischler and Perthame [@michelmischlerperthame2005] shows a general relative entropy inequality on models of growth; we did not open it.

## Lean

@exr:popm-lean asks for $L^3 = I$ for the beetle, a computation with a $3 \times 3$ matrix over $\mathbb{Q}$ in Mathlib [@mathlib2026]. Mathlib has `Matrix.IsIrreducible` and `Matrix.IsPrimitive` for the definitions of A2, and `Matrix.mulVec` for the step $n \mapsto A n$. Jensen's inequality for finite sums, which drives @thm:popm-relative-entropy, is `ConvexOn.map_sum_le`. We know of no Leslie matrix, no theorem of Perron and Frobenius and no renewal theorem in Mathlib.
