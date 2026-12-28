---
title: Notes
---

## History

Bachelier modelled the price of a bond on the Paris exchange by a Brownian motion in his thesis of 1900, and priced options with it [@bachelier1900]; his model is @exr:bsm-bachelier. Black and Scholes found in 1973 the equation @eq:bsm-pde from a portfolio of the stock and the option that carries no risk, and solved it [@blackscholes1973]. Merton gave in the same year a proof by continuous trading and many extensions [@merton1973]. Among them are the price of @exr:bsm-forward and the fact of @exr:bsm-american-call that an American call on a stock without dividends is never exercised early. Harrison and Kreps tied the absence of arbitrage to an equivalent martingale measure in 1979 [@harrisonkreps1979]. Harrison and Pliska built in 1981 the theory of strategies as stochastic integrals and of completeness by the representation of martingales [@harrisonpliska1981]. Sections 11.2 to 11.4 follow their plan. Delbaen and Schachermayer proved the general fundamental theorem in 1994 [@delbaenschachermayer1994]. Dupire found the local volatility from call prices in the same year [@dupire1994]. El Karoui, Jeanblanc-Picqué and Shreve computed the error of a hedge with the wrong volatility in 1998 [@elkarouijeanblancshreve1998]; this is @prop:bsm-wrong-volatility. Gatheral, Jaisson and Rosenbaum found that volatility in market data is rough, in a paper circulated in 2014 and published in 2018 [@gatheraljaissonrosenbaum2018].

## Where it goes

Chapter 10 prices American options as problems of optimal stopping. Section 12.4 proves the formula of Feynman and Kac, which links a conditional mean of a diffusion to a parabolic equation, as @thm:bsm-pde does for geometric Brownian motion. Markets with jumps, with more sources of noise than assets, with stochastic volatility and with costs of trading are not complete. Their prices are intervals or depend on a choice of measure. The planned volume C22 Mathematical Finance treats them. Models with rough volatility and with uncertainty about the model itself belong to the planned volume C35 Model Uncertainty and Rough Volatility.

## Other books

Karatzas and Shreve [@karatzasshreve1991, Section 5.8] treat the market of Sections 11.2 to 11.5 with several stocks, and the equation of Black and Scholes. The book of Øksendal [@oksendal2003, Chapter 12] proves the fundamental theorems and completeness for markets of Itô processes, and prices American options. Shreve [@shreve2004, Chapters 4 and 5] derives the formula from the equation and from the martingale measure, with many examples.

Mathlib has the normal law `ProbabilityTheory.gaussianReal`, the Gaussian integral `integral_gaussian` and the Radon-Nikodym derivative `MeasureTheory.Measure.rnDeriv`. It has no stochastic integral, no model of a market, no formula of Black and Scholes and no fundamental theorem of asset pricing at the commit used for this volume [@mathlib2026]. Outside Mathlib, Degenne, Ledvinka, Marion and Pfaffelhuber build Brownian motion in Lean [@degenneledvinkamarionpfaffelhuber2025], and Coelho builds the Itô integral on top of their work [@coelho2026]. Both were preprints, not refereed, on 2026-12-24. @exr:bsm-lean proves the parity of the payoffs.
