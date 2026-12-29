---
title: Notes
---

## History

In 1970 Rockafellar proved that the subdifferential of a lower semicontinuous proper convex function on a real Banach space is a maximal monotone operator, and also a maximal cyclically monotone operator [@rockafellar1970b]. He had stated both results in an earlier paper. He writes that H. Brezis found a gap in those proofs, because a functional $x^*$ that depends on $\varepsilon$ could grow without bound as $\varepsilon \downarrow 0$. The paper of 1970 closes the gap by a different method. For functions that are finite and continuous everywhere, Rockafellar uses an earlier result of Minty on the gradient of a convex function. @thm:mxmn-subdifferential is the Hilbert-space case, and @thm:mxmn-rockafellar states the Banach-space results.

Bačák traces the proximal point algorithm to Martinet, to Rockafellar, and to Brezis and Lions [@bacak2013]. He writes that Rockafellar asked in 1976 whether the method always converges in norm [@rockafellar1976], and that Güler answered no [@guler1991, Corollary 5.1]. The classical proofs in a Hilbert space do not use Fejér monotonicity, and Bačák credits Combettes with the remark that the proximal sequence is Fejér monotone. Bačák proves weak convergence of both the proximal sequence and the gradient flow in spaces of nonpositive curvature. He cites Baillon's example as a flow that converges weakly but not in norm [@baillon1978].

Svaiter writes that Douglas and Rachford proposed their method for the discretized Poisson equation, with $A$ and $B$ the discrete forms of $-\partial^2/\partial x^2$ and $-\partial^2/\partial y^2$ [@svaiter2018; @douglasrachford1956]. Lions and Mercier extended it to two maximal monotone operators [@lionsmercier1979]. In the general case they proved weak convergence of an associated sequence, and the solution came from the resolvent of $B$ at its limit. Svaiter notes that a resolvent need not be weakly continuous, so this does not give weak convergence of the shadow sequence. He proved that convergence in 2011, 30 years later [@svaiter2011], and he gave a shorter proof in 2018 [@svaiter2018]. The proof of @thm:mxmn-douglas-rachford follows the shorter proof, with Minty's theorem [@minty1962] and Opial's lemma [@opial1967] as tools.

## Where it goes

Chapter 6 defines subdifferentials for functions that are not convex. In finite dimensions, C4 builds proximal and splitting methods on the maps of this chapter (@def:prox-gradient-method). The Browder-Minty theorem is a standard tool for quasilinear elliptic equations, as in @ex:mxmn-p-laplacian. The flows of @sec:mxmn-flow are the nonlinear form of the semigroups of the Hille-Yosida theorem.

## Other books

Bauschke and Combettes treat monotone operators, resolvents, averaged maps and splitting methods in a real Hilbert space, with many examples [@bauschkecombettes2017]. Brezis treats the linear case, with maximal monotone operators and the Hille-Yosida theorem, in a book on functional analysis and partial differential equations [@brezis2011]. Simons builds monotone operator theory on a Banach space from the Hahn-Banach theorem, with Fitzpatrick functions as a main tool [@simons2008]. Reich and Simons prove the Kirszbraun-Valentine extension theorem with Fitzpatrick functions and Fenchel duality [@reichsimons2005]. Barbu and Precupanu treat convex functions and optimization in Banach spaces [@barbuprecupanu2012].
