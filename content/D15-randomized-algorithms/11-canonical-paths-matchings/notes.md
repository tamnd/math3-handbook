---
title: Notes
---

## History

Broder proposed in 1986 to sample perfect matchings by a Markov chain on the perfect and near-perfect matchings [@broder1986; @jerrum2003, Remarks 5.1]. His proof of fast mixing for dense graphs used a coupling. Mihail found a basic error in it, and Broder withdrew the proof [@jerrumsinclair1989, Section 1]. Jerrum and Sinclair then proved fast mixing for the chain of Broder when the ratio $q$ is polynomial, through the conductance. This gave the first scheme for the permanent of dense $0/1$ matrices [@jerrumsinclair1989, Theorem 3.2]. In the same paper they introduced the chain on all matchings for the monomer-dimer model, and the encoding of a pair of matchings by one matching.

Diaconis and Stroock observed that paths bound the eigenvalues directly, without the conductance, and Sinclair changed their bound so that it takes the length of the paths into account [@sinclair1992]. Sinclair remarks that the route through the conductance can be weak because of the square in the bound of Cheeger type. Jerrum names @thm:canp-canonical-paths after both [@jerrum2003, Theorem 5.2]. We did not obtain the paper of Diaconis and Stroock [@diaconisstroock1991], and we cite it through Sinclair.

## The versions we read

- For [@jerrum2003] we read the PDF of the book of 2003. We cite Remarks 5.1 for the history, Theorem 5.2 for the bound by canonical paths, and Proposition 5.16 for the bound for the chain on all matchings. We cite Exercise 5.17 for a sharper count, Figure 5.4 for the graph $H_k$, and Section 5.4 for the open question of 2003.
- For [@jerrumsinclair1989] we read the journal version in SIAM Journal on Computing. We cite Section 1 for the error in Broder's proof and Section 3 for the chain of Broder. We cite Theorem 3.2 for dense graphs, Theorem 3.6 for the bound through $q$, Theorem 4.2 for the monomer-dimer chain, and Theorem 5.1 for log-concavity.
- Jerrum and Sinclair use a chain with the probabilities of the heat bath, and their Theorem 4.2 bounds its conductance. Our chain is of Metropolis type, and @thm:canp-monomer-dimer bounds its gap directly with the constant $2 m \bar\lambda^2$. Jerrum's Proposition 5.16 has the length inside the congestion.
- For [@sinclair1992] we read the author's version of the paper, which gives the journal pages. We cite Theorem 3 and Corollary 4 for the route through the conductance, Theorem 5 and Corollary 6 for the direct bounds, and Section 4 for flows.
- For [@chenetal2025] and [@anarietal2019; @anarietal2024] we read the abstracts on arXiv only.
- We did not obtain [@broder1986] and [@diaconisstroock1991]. We cite them for what [@jerrum2003], [@jerrumsinclair1989] and [@sinclair1992] say about them.
- For [@openai2026matroids], [@openai2026polymatroid] and [@openai2026switch] we read the abstracts and the first pages of the PDF files in the repository of OpenAI. For [@chenliu2026] we read the abstract of the second version on arXiv.

## Four preprints

As of 2026-12-31, the four preprints of @sec:canp-known are not refereed, and we did not check their proofs.

The preprint of OpenAI on common bases assumes that both matroids are given by oracles that answer whether a set is independent. Its Theorem 1.1 bounds the number of oracle calls and of other bit operations on every run [@openai2026matroids]. The bound is one polynomial in the size $n$ of the ground set, the length of the input, $1/\varepsilon$ and $\ln(1/\delta)$. The preprint of Chen and Liu appeared on 5 October 2026, with a second version on 3 November 2026 [@chenliu2026]. The preprint on polymatroids treats integer vectors instead of sets, and its capacities may be exponential in the length of the input [@openai2026polymatroid].

The preprint on the switch chain also claims an exact sampler for the graphs with a given degree sequence [@openai2026switch]. The states of this chain are the graphs with the given degrees, and a move exchanges the ends of two edges.

## Where it goes

Chapter 12 changes the weights of the near-perfect matchings by their holes, so that the obstacle of @sec:canp-fails disappears, and it approximates the permanent of every matrix with nonnegative entries. P4 Chapter 4 gave the spectral gap, the relaxation time and the conductance that this chapter uses. Chapter 10 reduced counting to sampling, and @sec:canp-count applies its product estimator. D1 Chapter 12 proves Hall's theorem, which @sec:canp-dense uses. D14 Chapter 7 proves that the exact permanent of $0/1$ matrices is #P-complete. The volume P14 treats the spectral tools that give the faster bounds of @sec:canp-known.

## Other books

Chapter 5 of Jerrum's lectures [@jerrum2003] treats the chain on all matchings with canonical paths, and it is the main source of @sec:canp-monomer-dimer and @sec:canp-count. The paper of Jerrum and Sinclair [@jerrumsinclair1989] is the source of @sec:canp-broder and @sec:canp-dense. Sinclair's paper [@sinclair1992] gives the bounds by paths and flows with many examples.

Mathlib has `SimpleGraph.Subgraph.IsMatching` and `SimpleGraph.Subgraph.IsPerfectMatching` for matchings, `Matrix.permanent` for the permanent, and `Finset.all_card_le_biUnion_card_iff_exists_injective` for Hall's theorem. @exr:canp-lean-matching uses `SimpleGraph.sum_degrees_eq_twice_card_edges`. We checked these names at the pinned version [@mathlib2026]. We did not find the Dirichlet form of a Markov chain, canonical paths or the spectral gap of a chain in it.
