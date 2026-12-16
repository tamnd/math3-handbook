---
title: Notes
---

## History

Andrey Tychonoff proved in 1930 that a product of any number of copies of the interval $[0, 1]$ is compact, and used it to embed the completely regular spaces in compact spaces [@tychonoff1930]. In a short paper of 1935 on a space of functions he stated the theorem for products of arbitrary compact spaces, with the remark that the proof of 1930 works without change [@tychonoff1935]. Eduard Čech gave the first detailed proof of the general theorem in 1937, in the paper that also built the compactification $\beta X$ as a closure in a cube [@cech1937]. Marshall Stone found the same space in the same year by Boolean algebras, and for a discrete space it is the space of ultrafilters of @thm:tych-beta-n [@stone1937].

The proof of Section 2, with ultrafilters, goes back to the notes of Henri Cartan on filters of 1937 [@cartan1937], and Bourbaki made it the standard proof. James Alexander published his subbase lemma in 1939 [@alexander1939]. John Kelley proved in 1950 that Tychonoff's theorem implies the axiom of choice [@kelley1950], in the same year as his paper on nets [@kelley1950conv]. N. G. de Bruijn and Paul Erdős proved their theorem on colourings in 1951, and the compactness of products is one of the ways to prove it [@debruijn1951].

## Where it goes

Chapter 10 uses the compact Hilbert cube $[0, 1]^{\mathbb{N}}$ to prove the Urysohn metrization theorem. Chapter 12 shows that the topology of pointwise convergence on a space of functions is a product topology, so Tychonoff's theorem applies there. In N7, the Banach-Alaoglu theorem places the unit ball of a dual space in a product of intervals and gets its weak-$*$ compactness from @thm:tych-tychonoff. The space $\beta \mathbb{N}$ carries limits along ultrafilters, which give a limit to each bounded sequence and a short proof of Hindman's theorem in combinatorics. The Cantor cubes $\{ 0, 1 \}^J$ are the Stone spaces of free Boolean algebras, so F2's Stone duality meets this chapter there.

## Other books

[@munkres2000, Chapter 5] proves Tychonoff's theorem with a maximal family with the finite intersection property, and builds the Stone-Čech compactification. [@engelking1989, Sections 3.2 and 3.6] proves the theorem and treats $\beta X$ and $\beta \mathbb{N}$ in full, with the proof that $\beta \mathbb{N}$ has $2^{\mathfrak{c}}$ points. In Mathlib, Tychonoff's theorem is `isCompact_univ_pi` for products of compact sets, and the instance `Pi.compactSpace` for products of compact spaces [@mathlib2026]. The proof there uses ultrafilters, as in Section 2. Convergence in a product is `tendsto_pi_nhds`, the Stone-Čech compactification is `StoneCech` with the map `stoneCechUnit` and the extension `stoneCechExtend`, and the Alexander subbase lemma is `isCompact_generateFrom`.
