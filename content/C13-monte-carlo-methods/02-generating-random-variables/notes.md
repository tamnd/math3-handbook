---
title: Notes
---

## History

In a talk printed in 1951, von Neumann described the middle-square generator and the rejection method: accept $X$ when a second uniform number lies below $a f(X)$. In the same text he wrote that anyone who considers arithmetical methods of producing random digits is "in a state of sin" [@vonneumann1951]. Durstenfeld published the shuffle of @sec:rvgn-combinatorial in 1964 [@durstenfeld1964]. Marsaglia proved in 1968 that the tuples of a multiplicative generator lie on few hyperplanes [@marsaglia1968].

Kinderman and Monahan introduced the ratio of uniforms in 1977 [@kinderman1977], and Vitter analysed reservoir sampling in 1985 [@vitter1985]. Devroye collected the methods of the time in his book of 1986 [@devroye1986]. Matsumoto and Nishimura published the Mersenne Twister in 1998 [@matsumoto1998]. In 2000 Marsaglia and Tsang published both the ziggurat [@marsaglia2000] and their gamma method [@marsaglia2000a]. L'Ecuyer and Simard released TestU01 in 2007 [@lecuyer2007]. Salmon, Moraes, Dror and Shaw proposed counter-based generators in 2011 [@salmon2011], and Steele, Lea and Flood gave SplitMix in 2014 [@steele2014].

## Where it goes

Chapter 3 uses the samplers of this chapter and makes the estimates more precise for the same cost. Chapter 4 changes the law that we sample, so that rare events become frequent. Chapter 5 replaces the random points by points of low discrepancy. From Chapter 6 on, the targets have no exact sampler, and a Markov chain replaces the independent samples.

## Other books

Devroye's book [@devroye1986] is the standard work on sampling from a given law. The article on TestU01 [@lecuyer2007] surveys and classifies the statistical tests for generators.
