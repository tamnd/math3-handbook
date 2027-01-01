---
title: One sequence in place of two
---

The norm from $\mathbb{C}$ to $\mathbb{R}$ is $N(z) = z\bar z = \lvert z \rvert^2$. Its values on $\mathbb{C}^\times$ are exactly the positive real numbers. So the quotient $\mathbb{R}^\times/N(\mathbb{C}^\times)$ has two elements, the classes of $1$ and $-1$. Class field theory says that this group of two elements is the Galois group of $\mathbb{C}/\mathbb{R}$, and that the same is true for every finite abelian extension of a local field. The first step is to see such a quotient as a cohomology group.

Let $G = \{1, \tau\}$ be the Galois group, with $\tau$ the complex conjugation. Then $G$ acts on the module $M = \mathbb{C}^\times$, and the invariants are $M^G = \mathbb{R}^\times$. The norm is $z \mapsto z \cdot \tau(z)$, the product over the group. In the additive notation of modules it is the action of the element
$$ N_G = \sum_{g \in G} g \in \mathbb{Z}[G] . $$ {#eq:tcoh-norm-element}
So the quotient above is $M^G/N_GM$. For a second example, let $G$ be cyclic of order $n$ and let $M = \mathbb{Z}$ with the trivial action. Each $g$ acts as the identity, so $N_G$ is multiplication by $n$. Here $M^G = \mathbb{Z}$, and $M^G/N_GM = \mathbb{Z}/n\mathbb{Z}$.

Where does this quotient belong? It is not $H^0(G, M) = M^G$, and it is not $H_0(G, M) = M_G$. The norm connects the two. For every $G$-module $M$ and every $g \in G$ we have $N_G g = N_G$ and $g N_G = N_G$ in $\mathbb{Z}[G]$. The first identity says that $N_G$ kills each element $gm - m$, so it kills $I_GM$. The second says that $N_Gm$ is fixed by $G$. So $N_G$ gives a map
$$ N_G\colon M_G = M/I_GM \to M^G , \qquad m + I_GM \mapsto N_Gm . $$ {#eq:tcoh-norm-map}
Its cokernel is our quotient $M^G/N_GM$. Its kernel is the group $\ker N_G/I_GM$ of the classes of elements with norm $0$.

Now take a short exact sequence $0 \to A \to B \to C \to 0$ of $G$-modules. By A10 it gives two long exact sequences. The homology sequence ends on the right with $A_G \to B_G \to C_G \to 0$, and the cohomology sequence starts on the left with $0 \to A^G \to B^G \to C^G$. The norm maps @eq:tcoh-norm-map for $A$, $B$ and $C$ go from the end of the first sequence to the start of the second. Can we join the two sequences into one sequence that is infinite in both directions?

::: example ex:tcoh-opening-join (The sign module of a group of order two)
Let $G = \{1, \tau\}$, and let $\mathbb{Z}^-$ be $\mathbb{Z}$ with $\tau$ acting as $-1$. The map $1 \mapsto N_G = 1 + \tau$ gives a short exact sequence
$$ 0 \to \mathbb{Z} \to \mathbb{Z}[G] \to \mathbb{Z}^- \to 0 , $$ {#eq:tcoh-opening-sequence}
since $\tau$ acts on $\mathbb{Z}[G]/\mathbb{Z}N_G$ as $-1$. The coinvariants are $\mathbb{Z}$, $\mathbb{Z}$ and $\mathbb{Z}/2$, and the maps between them are multiplication by $2$ and the projection. The invariants are $\mathbb{Z}$, $\mathbb{Z}N_G$ and $0$. The three norm maps are multiplication by $2$ on $\mathbb{Z}$, the isomorphism $\mathbb{Z} \to \mathbb{Z}N_G$ with $1 \mapsto N_G$, and the zero map from $\mathbb{Z}/2$ to $0$.

So the kernels of the norm maps are $0$, $0$ and $\mathbb{Z}/2$, and the cokernels are $\mathbb{Z}/2$, $0$ and $0$. The kernel of the third map is the group of two elements of $\mathbb{Z}^-$, and the cokernel of the first map is the group of two elements of $\mathbb{Z}$. A sequence that joins the two long sequences must have an isomorphism from the first of these groups to the second. It is a map from a kernel to a cokernel, as in the snake lemma.
:::

The answer is yes, and the next section does it by hand in the degrees $-1$ and $0$. In Section 3 we build complexes that give all degrees at once. The main tool is a resolution of $\mathbb{Z}$ that is infinite in both directions, with the norm in the middle (@fig:tcoh-complete). Then the later sections compute with the new groups. A module $\mathbb{Z}[G] \otimes A$ has no cohomology in any degree. We use this to shift degrees. For a cyclic group the groups repeat with period $2$, and the example above already shows the pattern.

::: check chk:tcoh-opening
1. Let $G$ be cyclic of order $n$. Find the kernel and the cokernel of the norm map @eq:tcoh-norm-map for $M = \mathbb{Z}$ with the trivial action, and for $M = \mathbb{Z}/n$ with the trivial action.
2. In @ex:tcoh-opening-join, show that $\tau$ acts on $\mathbb{Z}[G]/\mathbb{Z}N_G$ as $-1$, and find the norm map of $\mathbb{Z}^-$.
3. Let $G$ act on $M = \mathbb{Z}[G]$ by left multiplication. Show that the norm map @eq:tcoh-norm-map is an isomorphism.
:::
