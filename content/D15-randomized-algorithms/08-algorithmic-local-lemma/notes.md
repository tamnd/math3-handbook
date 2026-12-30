---
title: Notes
---

## History

Moser gave the first algorithm that finds a satisfying assignment fast under a condition of the form of the local lemma, by the recursive procedure Fix [@moser2009]. At STOC 2009 he presented the proof that counts bits, and Fortnow wrote it down in the language of Kolmogorov complexity on the next day's blog post [@fortnow2009kolmogorov]. Tao gave the method its name, entropy compression [@tao2009entropy]. Moser and Tardos then proved the general lemma by an algorithm, with witness trees [@mosertardos2010].

Shearer found the exact condition for a fixed dependency graph in 1985 [@shearer1985]. Kolipaka and Szegedy showed that the algorithm of Moser and Tardos works up to it, with the bound of @thm:alll-kolipaka-szegedy [@kolipakaszegedy2011]. Guo, Jerrum and Liu found partial rejection sampling and its exact cost on extremal instances [@guojerrumliu2019]. They saw that sink popping, due to Cohn, Pemantle and Propp, and Wilson's cycle popping [@wilson1996] are special cases.

Entropy compression soon left the local lemma. Grytczuk, Kozik and Micek used it for words without squares [@grytczukkozikmicek2013], and Esperet and Parreau for acyclic edge colourings [@esperetparreau2013].

## The versions we read

- For [@moser2009] we read the arXiv version 0810.4812, and for [@mosertardos2010] the arXiv version 0903.0544, with the parallel algorithm in its Theorem 1.3.
- For [@guojerrumliu2019] we read the arXiv version 1611.01647. Its Theorems 2, 4, 13, 14, 15 and 16 and its Algorithms 3 and 7 are the ones that we cite.
- For [@moitra2019] we read the arXiv version 1610.04317, with the informal Theorem 1.3.
- For [@grytczukkozikmicek2013] we read the arXiv version 1103.3809, and for [@esperetparreau2013] the arXiv version 1206.1535.
- For [@liuetal2026] and [@achlioptas2026] we read the abstract pages on 29 December 2026.
- For [@fortnow2009kolmogorov] and [@tao2009entropy] we read the blog posts.
- We did not obtain [@shearer1985] and [@kolipakaszegedy2011], or the paper of Cohn, Pemantle and Propp. We cite them for what [@guojerrumliu2019] says about them. The form of Moser's talk comes from [@fortnow2009kolmogorov].

## Where it goes

The next chapter samples by Markov chains, which approach the target law only in the limit. Partial rejection sampling is exact, but it needs the structure of @def:alll-extremal or the larger resampling sets of Guo, Jerrum and Liu. The counting algorithms of @sec:alll-known go the other way: they count first and then sample. Kolmogorov complexity, the theory behind @lem:alll-incompressible, has a volume of its own in this handbook.

## Other books

D4 Chapter 5 of this handbook gives the local lemma and the algorithm of Moser and Tardos with full proofs. For partial rejection sampling the paper [@guojerrumliu2019] is still the main text; its later sections treat more applications, with the general resampling sets of @exr:alll-hard-core.

Mathlib has `Fintype.card_fun`, which counts the maps between two finite types, and the union bound for a finite family of sets, `MeasureTheory.measure_biUnion_finset_le`; we checked both names at the pinned version [@mathlib2026]. We did not find the local lemma in it. @exr:alll-lean counts the strings of $n$ bits with `Fintype.card_fun`.
