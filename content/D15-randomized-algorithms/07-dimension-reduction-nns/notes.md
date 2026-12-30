---
title: Notes
---

## History

Johnson and Lindenstrauss proved the lemma in 1984, as a step in a paper on the extension of Lipschitz maps into a Hilbert space [@johnson1984]. By the account of Dasgupta and Gupta [@dasgupta2003], their proof projects the points onto a random subspace, and Frankl and Maehara simplified it; Frankl and Maehara showed that $9(\varepsilon^2 - 2\varepsilon^3/3)^{-1} \ln n + 1$ dimensions are enough. Dasgupta and Gupta add that the proofs of Indyk and Motwani [@indyk1998] and of Achlioptas [@achlioptas2003] give bounds for $k$ of the same order as theirs. Their own proof, which @sec:dimr-jl follows, needs only the moment generating function of a chi-squared variable.

Indyk and Motwani defined locality-sensitive families in 1998 and built the hash tables of @sec:dimr-lsh [@indyk1998]. Andoni and Indyk credit bit sampling to the same paper [@andoniindyk2008]. The journal version [@harpeledindykmotwani2012] joins this paper with a paper at FOCS 2001, in a special issue of Theory of Computing in honour of Rajeev Motwani. Charikar reports that Broder and his coauthors built MinHash from random orders, to find near copies of documents in the index of AltaVista [@charikar2002]. He adds that MinHash is a locality-sensitive family in the sense of Indyk and Motwani. Charikar himself turned the random hyperplane of Goemans and Williamson, a rounding method for the maximum cut, into SimHash. Datar, Immorlica, Indyk and Mirrokni then hashed points of $\mathbb{R}^d$ by cutting a random line [@dataretal2004].

## The versions we read

For the paper of Indyk and Motwani [@indyk1998] we read the journal version [@harpeledindykmotwani2012]; @thm:dimr-lsh follows its Theorem 3.4 with the constant $4$ in place of $3$. For Larsen and Nelson [@larsen2017] we read the version arXiv:1609.02094, for O'Donnell, Wu and Zhou [@odonnellwuzhou2014] the version arXiv:0912.0250, and for Andoni and Razenshteyn [@andonirazenshteyn2015] the version arXiv:1501.01062v3. We did not have the papers of Johnson and Lindenstrauss and of Broder [@broder1997], nor the papers of Welch, Levenshtein, Alon, Motwani, Naor and Panigrahy, and of Broder, Charikar, Frieze and Mitzenmacher. We state their content as Dasgupta and Gupta, Larsen and Nelson, Charikar, Andoni and Indyk, and O'Donnell, Wu and Zhou report it.

## Where it goes

Chapter 3 hashes with universal families, which spread all keys over the table; a locality-sensitive family does the opposite for near points. The chapter on sketches of data streams uses random signs and hash functions again, to keep a short summary of a long stream. The next chapter finds by an algorithm the objects that the local lemma of D4 Chapter 5 only proves to exist. The volume C5 Data Analysis applies random projections to tables of data, and the volume P8 High-Dimensional Probability puts the lemma in the frame of concentration of measure.

## Other books

The survey of Andoni and Indyk [@andoniindyk2008] treats locality-sensitive hashing for the Hamming distance, for the Euclidean distance and for the Jaccard similarity, with their family of exponent $1/c^2 + o(1)$. The paper of Dasgupta and Gupta [@dasgupta2003] is a short and complete account of @sec:dimr-jl.

Mathlib has the moment generating function, `ProbabilityTheory.mgf`, and the bound of Chernoff in two forms, `ProbabilityTheory.measure_ge_le_exp_mul_mgf` with the moment generating function and `ProbabilityTheory.measure_ge_le_exp_cgf` with its logarithm [@mathlib2026]. The normal law on the real line is `ProbabilityTheory.gaussianReal`, and `ProbabilityTheory.iIndepFun.mgf_sum` gives the moment generating function of a sum of independent variables. The Hamming distance is `hammingDist`, and `norm_add_sq_real` is the expansion of $\lVert x + y \rVert^2$ behind polarization. At the commit that this book uses, Mathlib has no lemma of Johnson and Lindenstrauss and no locality-sensitive hashing. @exr:dimr-lean proves that $D > 0$.
