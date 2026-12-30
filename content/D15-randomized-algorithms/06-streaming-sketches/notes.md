---
title: Notes
---

## History

Morris described his approximate counter in 1978 [@morris1978]. Flajolet and Martin estimated the number of distinct items in 1985 [@flajoletmartin1985]. They hashed each item and kept the positions of the lowest one bits of the hash values. Their analysis assumed fully random hashing, and their averaged version has a standard error of about $0.78/\sqrt{\ell}$ for $\ell$ copies [@flajoletmartin1985, equation (40)].

Misra and Gries published their summary in 1982 as an algorithm for the values that occur more than $N/k$ times [@misragries1982]. Its space is proportional to $k$.

Alon, Matias and Szegedy presented their paper at STOC in 1996, and the journal version appeared in 1999 [@alonmatiasszegedy1999]. It gave the sketch of @thm:skch-ams, built the 4-wise independent signs from codes over $\mathbb{F}_{2^u}$, and proved the lower bounds of @sec:skch-known. Their introduction states that the counter of Morris approximates $F_1$ with $O(\log\log N)$ bits.

Charikar, Chen and Farach-Colton introduced Count Sketch at ICALP in 2002, with pairwise independent buckets and signs [@charikarchenfarachcolton2004]. Cormode and Muthukrishnan introduced Count-Min, with $w = \lceil e/\varepsilon \rceil$ and $d = \lceil \ln(1/\delta) \rceil$, at LATIN in 2004 [@cormodemuthukrishnan2005]. Bar-Yossef, Jayram, Kumar, Sivakumar and Trevisan gave three algorithms for $F_0$ without the assumption of fully random hashing [@baryossefetal2002]. In 2010 Kane, Nelson and Woodruff matched the known lower bounds on space for a constant failure probability [@kanenelsonwoodruff2010]. The sampling estimator of Chakraborty, Vinodchandran and Meel appeared at ESA in 2022 [@chakrabortyvinodchandranmeel2022].

## The versions we read

- For [@alonmatiasszegedy1999] we read the version from the web page of an author. Its Theorems 2.2 and 3.2 and Propositions 3.1, 3.7 and 3.8 are the facts that we cite.
- For [@cormodemuthukrishnan2005] we read the LATIN 2004 version. Its Theorem 1 is the bound of @thm:skch-count-min.
- For [@charikarchenfarachcolton2004] we read the ICALP 2002 version. Its Lemma 4 is the sharper bound of @sec:skch-count-min.
- For [@kanenelsonwoodruff2010] and [@flajoletmartin1985] we read the published papers.
- For [@misragries1982] we read a scan of the journal paper.
- For [@chakrabortyvinodchandranmeel2022] we read the arXiv version 2301.10191v2. It fixes an error in the proof of Claim 4 of the ESA version, and @exr:skch-cvm follows it.
- We did not open [@morris1978] or [@baryossefetal2002]. What we say about them comes from [@alonmatiasszegedy1999] and from Figure 1 of [@kanenelsonwoodruff2010].

## Where it goes

The AMS signs are a random projection to one dimension, and the chapter on dimension reduction projects to many dimensions at once. The median trick of D15 Chapter 2 appears in every theorem of this chapter. The equality problem of D15 Chapter 4 gives the lower bound of @exr:skch-equality-reduction.

## Other books

Chapter 1 of [@roughgarden2016] treats the data stream model, the frequency moments and the AMS sketch. It then proves lower bounds for streaming algorithms by communication complexity, as in @sec:skch-known.

Mathlib states Chebyshev's inequality as `ProbabilityTheory.meas_ge_le_variance_div_sq` [@mathlib2026]. Laws on a countable set are `PMF`, and one step of a Markov chain such as the Morris counter is `PMF.bind`. At the pinned version, `PMF.bernoulli` is deprecated in favor of `ProbabilityTheory.bernoulliMeasure`. @exr:skch-lean uses `Finset.sum_add_distrib` and `mul_pow`.
