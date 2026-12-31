---
title: Notes
---

## History

The fixed point theorem carries the name of Brouwer, whose paper of 1911 has the title "Über Abbildung von Mannigfaltigkeiten" [@brouwer1911]. Kuhn cites Sperner's paper of 1928 on the invariance of dimension and of domain for the lemma [@sperner1928a; @kuhn1968]. Knaster, Kuratowski and Mazurkiewicz gave a proof of the fixed point theorem for simplices in 1929, as the title of their paper says [@knaster1929]. We did not open these three papers. Kakutani's theorem for correspondences appeared in 1941 under the title "A generalization of Brouwer's fixed point theorem" [@kakutani1941a]. We could not open that paper. Our proof of @thm:nfix-kakutani by continuous approximation is our own form of a known method. The paper of Cellina has the title "Approximation of set valued functions and fixed point theorems" [@cellina1969].

Nash's note of 1950, communicated by Lefschetz, proves that every finite game has an equilibrium point in mixed strategies with Kakutani's theorem, and Nash thanks Gale for the suggestion to use it [@nash1950]. His paper "Non-cooperative games" of 1951 [@nash1951] is known to us only from its catalog data, so we do not say which proof it gives. The Nash map of @def:nfix-nash-map and the proof of @thm:nfix-nash by Brouwer's theorem are written here in our own form.

In 1952 three papers extended the theorem. Debreu proved the existence of an equilibrium of a social system, in which the actions open to each agent depend on the actions of the others. His result contains Nash's theorem and the zero-sum case [@debreu1952]. His proof uses the fixed point theorem of Eilenberg and Montgomery, and a remark in it proves the continuity of the best value by sequences, as in @prop:nfix-maximum. Its historical note says that Kakutani restated a lemma of von Neumann from economics in the more convenient form of his fixed point theorem. Fan proved a fixed point theorem of Kakutani's kind in locally convex spaces and applied it to minimax theorems [@fan1952]. Glicksberg's paper has the title "A further generalization of the Kakutani fixed point theorem, with application to Nash equilibrium points" [@glicksberg1952]. We could not open it, and we do not say what form of @prop:nfix-glicksberg it proves. @thm:nfix-concave-games is close to Debreu's theorem, and our proof is the short one by @thm:nfix-kakutani.

Kuhn calls an article of Scarf pathbreaking: it gave an algorithm that computes approximate fixed points of continuous maps of a simplex [@kuhn1968]. Scarf's paper of 1967 [@scarf1967] is known to us only from its catalog data. Kuhn connected the algorithm with Sperner's lemma in 1968. His note forms the graph of simplices and doors and proves the parity count of @thm:nfix-sperner on pseudomanifolds. It uses the subdivision by a vertex and a permutation, which we call Kuhn cells, and it adds one layer of vertices with fixed labels to get a unique start. Kuhn's labels on the layer use the largest coordinate; ours in @sec:nfix-complexity use the largest index in the support, which fits our coordinates. The title of the paper of Hirsch, Papadimitriou and Vavasis announces exponential lower bounds [@hirschpapadimitriouvavasis1989], and the bounds of @prop:nfix-hpv are from the abstract of Chen and Teng [@chenteng2007]. Gale's paper on Hex [@gale1979] was not opened, so our proofs in @exr:nfix-hex-no-draw and @exr:nfix-hex-brouwer are our own.

## Where it goes

Chapter 4 computes equilibria of bimatrix games by the algorithm of Lemke and Howson, which follows a path of the same kind as the door walk, and it describes the class PPAD of such searches. Chapter 12 applies @thm:nfix-kakutani to an exchange economy and proves the theorem of Arrow and Debreu. The topology volumes G4, G5 and G27 treat Brouwer's theorem, the simplex, Sperner's lemma and the KKM lemma. The volume D11 studies Hex as a combinatorial game.

## Other books

For this chapter we opened papers and no book. The notes of Kuhn [@kuhn1968], Debreu [@debreu1952] and Fan [@fan1952] are short, and all three can be read free of charge.
