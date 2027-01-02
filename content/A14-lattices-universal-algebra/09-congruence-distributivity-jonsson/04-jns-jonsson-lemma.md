---
title: "Jónsson's lemma"
---

Let $\mathcal{K}$ be a class of algebras, and let $A$ be a subdirectly irreducible member of $\mathsf{V}(\mathcal{K})$. Then $A$ is a quotient $B/\psi$ of a subalgebra $B$ of a product $\prod_{i \in I} A_i$ with all $A_i \in \mathcal{K}$. **Jónsson's lemma** says that, under distributivity, we may replace the product by an ultraproduct. For a subalgebra $B$ of the product and $J \subseteq I$, write
$$ \theta_J^B = \theta_J \cap B^2 . $$
This is a congruence of $B$, the kernel of the restriction to $B$ of the homomorphism of @lem:jns-theta-j (1). By that lemma, $\theta_I^B = \Delta_B$, $\theta_\varnothing^B = \nabla_B$, $J \subseteq K$ gives $\theta_K^B \subseteq \theta_J^B$, and $\theta_{J \cup K}^B = \theta_J^B \cap \theta_K^B$.

The plan of the proof has four steps. Write $A \cong B/\psi$ as above. Subdirect irreducibility makes $\psi$ meet-irreducible in $\operatorname{Con} B$. Distributivity then makes the family $W$ of the sets $J$ with $\theta_J^B \subseteq \psi$ satisfy the hypotheses of @lem:jns-ultrafilter-inside. An ultrafilter $\mathcal{U}$ inside $W$ gives $\theta_{\mathcal{U}} \cap B^2 \subseteq \psi$, and so $A$ is a quotient of the image of $B$ in $\prod_{i \in I} A_i / \mathcal{U}$.

::: theorem thm:jns-jonsson-lemma (Jónsson's lemma) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $\mathcal{K}$ be a class of algebras such that $\mathsf{V}(\mathcal{K})$ is congruence distributive. Then each subdirectly irreducible algebra in $\mathsf{V}(\mathcal{K})$ lies in $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$. Hence each member of $\mathsf{V}(\mathcal{K})$ is a subdirect product of algebras in $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$.
:::

::: proof
Step 1: the setting. Let $A \in \mathsf{V}(\mathcal{K}) = \mathsf{HSP}(\mathcal{K})$ be subdirectly irreducible. Then $A$ is a homomorphic image of an algebra that embeds into a product $P = \prod_{i \in I} A_i$ with all $A_i \in \mathcal{K}$. Replace this algebra by its image in $P$. So there are a subalgebra $B$ of $P$ and a homomorphism $h$ of $B$ onto $A$. Put $\psi = \ker h$. Since $B \in \mathsf{SP}(\mathcal{K}) \subseteq \mathsf{V}(\mathcal{K})$, the lattice $\operatorname{Con} B$ is distributive. Step 3 uses this fact. No other step uses congruence distributivity.

Step 2: $\psi$ is meet-irreducible. That is, $\psi \ne \nabla_B$, and $\psi = \varphi_1 \cap \varphi_2$ with $\varphi_1, \varphi_2 \in \operatorname{Con} B$ gives $\psi = \varphi_1$ or $\psi = \varphi_2$. First, $\psi \ne \nabla_B$, since $A$ has more than one element. By @thm:alc-isomorphism (1), $B/\psi \cong A$, so $B/\psi$ is subdirectly irreducible with a monolith $\mu$ (@prop:alc-si-monolith). Suppose that $\psi \subsetneq \varphi_1$ and $\psi \subsetneq \varphi_2$. By @prop:alc-correspondence, $\varphi_1/\psi$ and $\varphi_2/\psi$ are congruences of $B/\psi$ other than $\Delta$, so both contain $\mu$. The correspondence is a lattice isomorphism, so $(\varphi_1 \cap \varphi_2)/\psi = \varphi_1/\psi \cap \varphi_2/\psi \supseteq \mu$. Hence $\varphi_1 \cap \varphi_2 \ne \psi$. This is the only use of subdirect irreducibility.

Step 3: the family $W$. Let $W$ be the family of the sets $J \subseteq I$ with $\theta_J^B \subseteq \psi$. We check the hypotheses of @lem:jns-ultrafilter-inside.

- $I \in W$, since $\theta_I^B = \Delta_B$. Also $\varnothing \notin W$, since $\theta_\varnothing^B = \nabla_B \not\subseteq \psi$. So $I \ne \varnothing$.
- If $J \in W$ and $J \subseteq K$, then $\theta_K^B \subseteq \theta_J^B \subseteq \psi$, so $K \in W$.
- Let $J \cup K \in W$. Then $\theta_J^B \cap \theta_K^B = \theta_{J \cup K}^B \subseteq \psi$. The second distributive law holds in $\operatorname{Con} B$ by @prop:mdi-distributive-dual, so
$$ \psi = \psi \vee (\theta_J^B \cap \theta_K^B) = (\psi \vee \theta_J^B) \cap (\psi \vee \theta_K^B) . $$
By Step 2, $\psi = \psi \vee \theta_J^B$ or $\psi = \psi \vee \theta_K^B$. That is, $\theta_J^B \subseteq \psi$ or $\theta_K^B \subseteq \psi$, so $J \in W$ or $K \in W$.

Step 4: the ultraproduct. By @lem:jns-ultrafilter-inside there is an ultrafilter $\mathcal{U}$ on $I$ with $\mathcal{U} \subseteq W$; this step uses Zorn's lemma. By @prop:jns-filter-congruence,
$$ \theta_{\mathcal{U}} \cap B^2 = \bigcup_{J \in \mathcal{U}} \theta_J^B \subseteq \psi . $$
The ultraproduct is $P/\theta_{\mathcal{U}}$, with the natural map $\nu_{\theta_{\mathcal{U}}} \colon P \to P/\theta_{\mathcal{U}}$. The kernel of its restriction to $B$ is $\kappa = \theta_{\mathcal{U}} \cap B^2$. The image $\nu_{\theta_{\mathcal{U}}}(B)$ is a subalgebra of the ultraproduct, and it is isomorphic to $B/\kappa$ by @thm:alc-isomorphism (1). Since $\kappa \subseteq \ker h$, @lem:alc-factor-through gives a homomorphism $g \colon B/\kappa \to A$ with $g \circ \nu_\kappa = h$. It is onto, since $h$ is onto. So $A \in \mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$.

For the last sentence, let $C \in \mathsf{V}(\mathcal{K})$. By @thm:alc-birkhoff-subdirect, $C$ is a subdirect product of subdirectly irreducible quotients of $C$. These lie in $\mathsf{V}(\mathcal{K})$, so they lie in $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$.
:::

The proof used only two facts about $A$ and $B$: that $\operatorname{Con} B$ is distributive, and that $\psi$ is meet-irreducible. An algebra $A$ is *finitely subdirectly irreducible* when $\Delta_A$ is meet-irreducible in $\operatorname{Con} A$. By the correspondence theorem this holds exactly when $\psi$ is meet-irreducible in $\operatorname{Con} B$. So the proof puts each finitely subdirectly irreducible member of $\mathsf{V}(\mathcal{K})$ in $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$ as well. Burris and Sankappanavar state the definition with principal congruences [@burrissankappanavar1981, Chapter V, Definition 4.13, p. 233]. They note this stronger conclusion in their proof of Baker's theorem [@burrissankappanavar1981, Chapter V, proof of Theorem 4.18, p. 237].

The lemma is due to Jónsson [@jonsson1967, Lemma 3.1, p. 114], who draws the theorem from it [@jonsson1967, Corollary 3.2, p. 115]. Burris and Sankappanavar prove the theorem [@burrissankappanavar1981, Chapter IV, Theorem 6.8, pp. 147-149], and they isolate the ultrafilter part of the argument as Jónsson's lemma [@burrissankappanavar1981, Chapter IV, Corollary 6.9, p. 149]. In the notation of Step 1, their corollary and Lemma 3.1 of Jónsson both give an ultrafilter $\mathcal{U}$ on $I$ with $\theta_{\mathcal{U}} \cap B^2 \subseteq \psi$.

For finitely many finite algebras the ultraproducts add nothing, by @prop:jns-finite-ultraproduct.

::: proposition prop:jns-finite-si (Finitely many finite generators) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $\mathcal{K}$ be a finite set of finite algebras such that $\mathsf{V}(\mathcal{K})$ is congruence distributive. Then each subdirectly irreducible member of $\mathsf{V}(\mathcal{K})$ lies in $\mathsf{HS}(\mathcal{K})$. In particular, $\mathsf{V}(\mathcal{K})$ has only finitely many subdirectly irreducible members up to isomorphism. None of them has more elements than the largest member of $\mathcal{K}$.
:::

::: proof
By @prop:jns-finite-ultraproduct, $\mathsf{P}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{I}(\mathcal{K})$, so $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{HSI}(\mathcal{K}) = \mathsf{HS}(\mathcal{K})$. Apply @thm:jns-jonsson-lemma. Each $B \in \mathcal{K}$ is finite, so it has finitely many subalgebras, and each of them has finitely many congruences. By @thm:alc-isomorphism (1), each homomorphic image of a subalgebra $C$ of $B$ is isomorphic to $C/\varphi$ for some $\varphi \in \operatorname{Con} C$. So $\mathsf{HS}(\{B\})$ has finitely many members up to isomorphism, each with at most $|B|$ elements. Since $\mathcal{K}$ is finite, the same holds for $\mathsf{HS}(\mathcal{K})$.
:::

Jónsson gives this corollary [@jonsson1967, Corollary 3.4, p. 115], and so do Burris and Sankappanavar [@burrissankappanavar1981, Chapter IV, Corollary 6.10, p. 149]. The count needs no finiteness of the language.

::: example ex:jns-two (The subdirectly irreducible distributive lattices)
The sublattices of $\mathbf{2}$ are the two one-element lattices and $\mathbf{2}$. The images of $\mathbf{2}$ are $\mathbf{2}$ and the one-element lattice, since $\operatorname{Con} \mathbf{2} = \{\Delta, \nabla\}$. So the subdirectly irreducible members of $\mathsf{HS}(\mathbf{2})$ are the copies of $\mathbf{2}$. Lattices form a congruence distributive variety (@prop:jns-majority-cd). By @prop:jns-finite-si, each subdirectly irreducible member of $\mathsf{V}(\mathbf{2})$ is isomorphic to $\mathbf{2}$. In @sec:jns-lattice-varieties we show that $\mathsf{V}(\mathbf{2})$ is the variety of distributive lattices. So this gives a second proof of @exr:alc-si-distributive.
:::

::: check chk:jns-jonsson-lemma

1. Let $A$ be a one-element algebra in the setting of Step 1. Which step of the proof fails, and why?
2. Where does the proof of @prop:jns-finite-si use that each member of $\mathcal{K}$ is finite, and where does it use that $\mathcal{K}$ is finite?
:::
