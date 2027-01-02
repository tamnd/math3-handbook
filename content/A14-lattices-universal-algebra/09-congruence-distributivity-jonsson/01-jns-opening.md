---
title: The covers of distributive lattices
---

The lattices form a variety, and so do the distributive lattices. Many other varieties lie between them, such as the modular lattices. Order the varieties of lattices by inclusion. The intersection of any set of varieties is again a variety. Indeed, let each class $\mathcal{K}_j$ be closed under an operator $\mathsf{O}$. Then $\mathsf{O}(\bigcap_j \mathcal{K}_j) \subseteq \mathsf{O}(\mathcal{K}_j) \subseteq \mathcal{K}_j$ for each $j$, so $\bigcap_j \mathcal{K}_j$ is closed under $\mathsf{O}$. The join of two varieties $\mathcal{V}_1$ and $\mathcal{V}_2$ is $\mathsf{V}(\mathcal{V}_1 \cup \mathcal{V}_2)$, by @thm:hsp-tarski. This chapter finds the bottom of this order.

The least variety of lattices is the *trivial variety*, the class of the lattices with one element. It is closed under $\mathsf{H}$, $\mathsf{S}$ and $\mathsf{P}$, and the one-element lattice lies in every variety, as the empty product. Let $\mathcal{W}$ be a variety of lattices with a member $L$ of more than one element. Take $u \ne v$ in $L$. Then $u \wedge v \ne u \vee v$, since $u \wedge v = u \vee v$ forces $u = v$. So $\{u \wedge v, u \vee v\}$ is a sublattice of $L$ isomorphic to the chain $\mathbf{2}$. Hence $\mathbf{2} \in \mathsf{S}(\mathcal{W}) = \mathcal{W}$, and $\mathsf{V}(\mathbf{2}) \subseteq \mathcal{W}$.

So each variety of lattices is trivial or contains $\mathsf{V}(\mathbf{2})$. In other words, $\mathsf{V}(\mathbf{2})$ *covers* the trivial variety: it lies above it, and no variety lies strictly between them. @sec:jns-lattice-varieties shows that $\mathsf{V}(\mathbf{2})$ is the variety of the distributive lattices.

What lies directly above $\mathsf{V}(\mathbf{2})$? Let $\mathcal{W}$ be a variety of lattices with a member $L$ that is not distributive. By Birkhoff's criterion (@thm:mdi-birkhoff-criterion), $L$ has a sublattice isomorphic to $M_3$ or to $N_5$. So $\mathcal{W}$ contains $\mathsf{V}(M_3)$ or $\mathsf{V}(N_5)$. These two varieties are the candidates for the covers of $\mathsf{V}(\mathbf{2})$.

To prove that $\mathsf{V}(N_5)$ covers $\mathsf{V}(\mathbf{2})$, we must know every member of $\mathsf{V}(N_5)$, and this class contains huge lattices. Chapter 6 reduces the task. By @thm:alc-birkhoff-subdirect, each algebra is a subdirect product of subdirectly irreducible algebras. These factors are quotients of the algebra, so they stay in each variety that contains it. So the subdirectly irreducible members of a variety determine it, and the question becomes: which subdirectly irreducible lattices lie in $\mathsf{V}(N_5)$?

The candidates in $\mathsf{HS}(N_5)$ are easy to list. A homomorphic image of a sublattice of $N_5$ has at most five elements. The hard part is to show that $\mathsf{V}(N_5) = \mathsf{HSP}(N_5)$ has no other subdirectly irreducible members. The operator $\mathsf{P}$ is the source of the difficulty. Jónsson's lemma, the main theorem of this chapter, removes it. It needs one property of lattices: the congruence lattice of every lattice is distributive.

The plan of the chapter is as follows. @sec:jns-cd-varieties proves Jónsson's characterization of the congruence distributive varieties by terms, and shows that lattices form such a variety. @sec:jns-ultraproducts builds ultraproducts of algebras, and @sec:jns-jonsson-lemma proves Jónsson's lemma with them. @sec:jns-lattice-varieties finds the covers of $\mathsf{V}(\mathbf{2})$. The last sections add permutable congruences (@sec:jns-arithmetical) and study the term operations of finite algebras (@sec:jns-baker-pixley, @sec:jns-primal).

::: check chk:jns-opening

1. Show that $\{0, a, c, 1\}$ is a sublattice of $N_5$, and that it is isomorphic to $\mathbf{2} \times \mathbf{2}$.
2. Let $\mathcal{V}_1$ and $\mathcal{V}_2$ be varieties. Is $\mathcal{V}_1 \cup \mathcal{V}_2$ always a variety?
:::
