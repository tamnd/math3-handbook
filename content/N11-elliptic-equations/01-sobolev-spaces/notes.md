---
title: Notes
---

## History

Dirichlet's principle needs a function of least energy, and the smooth functions do not always contain one. In the first years of the twentieth century Beppo Levi and later Tonelli worked with larger classes: functions that are absolutely continuous on almost all lines, with a square integrable gradient. @exr:esb-lines shows that this is the space $W^{1,2}$ in other words.

Sobolev defined derivatives by integration by parts, and in 1938 he proved an embedding theorem for functions with such derivatives in $L^p$ [@sobolev1938]. Friedrichs smoothed functions by an average with a small kernel, and in 1944 he used this to show that weak and strong extensions of differential operators agree [@friedrichs1944]. His averages are the mollifiers of N6.

Deny and Lions studied the functions whose gradient is in $L^2$ in 1954, under the name of Beppo Levi. Their paper contains a density theorem for smooth functions on an arbitrary open set, with a partition of unity [@denylions1954]. Ten years later Meyers and Serrin proved the theorem for all $W^{k,p}$ on two pages [@meyersserrin1964]. Before that, books had two families of spaces with two letters, $H$ and $W$. The letter $H$ has survived for $p = 2$.

Gagliardo found the exact traces of the spaces $W^{1,p}$ in 1957 [@gagliardo1957]. For $p = 2$ they are the functions with half a derivative of @prop:esb-half-trace.

## Where it goes

Chapter 2 compares the Sobolev norms with other norms: a function with a gradient in $L^p$ is in a better $L^q$, or is continuous, and bounded sets in $W^{1,p}(U)$ are relatively compact in $L^p(U)$. From Chapter 3 on the space $H_0^1(U)$ is the place where we look for solutions. The cut of @lem:esb-truncation is the main tool of Chapter 5 for weak solutions and of Chapter 9.

## Other books

[@evans2010, Sections 5.1 to 5.5] has the approximation theorems, extensions and traces for boundaries of class $C^1$. [@brezis2011, Chapters 8 and 9] begins with one variable and is close to functional analysis. [@gilbargtrudinger2001, Sections 7.1 to 7.6] is short and has the chain rule in full detail.

Mathlib has the spaces $H^s(\mathbb{R}^n)$ through the Fourier transform, as `TemperedDistribution.MemSobolev`, and Rademacher's theorem as `LipschitzWith.ae_differentiableAt` [@mathlib2026]. Its divergence theorem is for boxes. At the time of writing we found no Sobolev spaces on open sets and no trace theorem there.
