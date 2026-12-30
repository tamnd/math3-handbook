---
title: Class operators
---

In this chapter $\mathcal{L}$ is a fixed language of algebras (@def:alc-algebra), and all algebras are algebras of $\mathcal{L}$. The letters $\mathcal{K}$ and $\mathcal{K}'$ denote classes of algebras, in the sense of @def:zfc-class. A statement about all classes is a schema, with one statement for each formula that defines a class.

::: definition def:hsp-operators (Class operators) {lean="none: this book found no class operators in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
For a class $\mathcal{K}$ of algebras:

- $\mathsf{H}(\mathcal{K})$ is the class of the algebras $B$ for which there is a homomorphism of some $A \in \mathcal{K}$ onto $B$;
- $\mathsf{S}(\mathcal{K})$ is the class of the algebras that have an embedding into some member of $\mathcal{K}$;
- $\mathsf{P}(\mathcal{K})$ is the class of the algebras isomorphic to a product $\prod_{i \in I} A_i$, where $I$ is a set, possibly empty, and each $A_i \in \mathcal{K}$;
- $\mathsf{I}(\mathcal{K})$ is the class of the algebras isomorphic to some member of $\mathcal{K}$.
:::

Each of $\mathsf{H}$, $\mathsf{S}$ and $\mathsf{P}$ contains $\mathsf{I}$: an isomorphism is onto, it is an embedding, and $A$ is a product with one factor. We write $\mathsf{O}\mathsf{O}'$ for the operator $\mathcal{K} \mapsto \mathsf{O}(\mathsf{O}'(\mathcal{K}))$. We write $\mathsf{O} \leq \mathsf{O}'$ when $\mathsf{O}(\mathcal{K}) \subseteq \mathsf{O}'(\mathcal{K})$ for every class $\mathcal{K}$. A class $\mathcal{K}$ is *closed under* $\mathsf{O}$ when $\mathsf{O}(\mathcal{K}) \subseteq \mathcal{K}$. Burris and Sankappanavar define $\mathsf{S}$ and $\mathsf{P}$ without isomorphic copies, and they take products of nonempty families only [@burrissankappanavar1981, Chapter II, Definition 9.1, pp. 60-61]. Their $\mathsf{IS}$ and $\mathsf{IP}$ are our $\mathsf{S}$ and $\mathsf{P}$, up to the empty product.

::: remark rem:hsp-witnesses (Choice from classes)
Some proofs choose, for each $i$ in a set $I$, a witness of a fact, such as an algebra of $\mathcal{K}$ and an isomorphism. The witnesses for one $i$ can form a proper class, and the axiom of choice chooses from sets. So for each $i$ we keep the witnesses of least rank $\alpha_i$ (@def:cum-rank). They lie in $V_{\alpha_i + 1}$ by @prop:cum-rank-properties, so they form a set. Replacement (@def:zfc-replacement) collects these sets over $i \in I$, and choice picks one witness from each. This chapter makes each choice from classes in this way.
:::

::: proposition prop:hsp-operator-rules (Rules for the operators) {lean="none: this book found no class operators in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
1. Each of $\mathsf{H}$, $\mathsf{S}$ and $\mathsf{P}$ is a closure operator on classes: $\mathcal{K} \subseteq \mathsf{O}(\mathcal{K})$, $\mathcal{K} \subseteq \mathcal{K}'$ implies $\mathsf{O}(\mathcal{K}) \subseteq \mathsf{O}(\mathcal{K}')$, and $\mathsf{O}\mathsf{O} = \mathsf{O}$.
2. $\mathsf{SH} \leq \mathsf{HS}$, $\mathsf{PS} \leq \mathsf{SP}$ and $\mathsf{PH} \leq \mathsf{HP}$.
:::

Take the rule $\mathsf{SH} \leq \mathsf{HS}$ and a member of $\mathcal{K}$. Each subalgebra of a homomorphic image of it is a homomorphic image of a subalgebra of a member of $\mathcal{K}$. The other two rules read in the same way. Part 1 is @def:ltc-closure-operator read for classes. The converse rules fail, by @exr:hsp-hs-not-sh and @exr:hsp-sp-not-ps.

::: proof
(1) The first two conditions follow from the definitions. Composites of onto homomorphisms are onto, so $\mathsf{HH} \leq \mathsf{H}$. Composites of embeddings are embeddings, so $\mathsf{SS} \leq \mathsf{S}$. For $\mathsf{PP} \leq \mathsf{P}$, let $B \cong \prod_{i \in I} A_i$ with $A_i \in \mathsf{P}(\mathcal{K})$. Choose, as in @rem:hsp-witnesses, isomorphisms $f_i \colon A_i \to \prod_{j \in J_i} A_{ij}$ with all $A_{ij} \in \mathcal{K}$. Let $J$ be the set of the pairs $(i, j)$ with $i \in I$ and $j \in J_i$. The map $a \mapsto (f_i(a_i)_j)_{(i, j) \in J}$ is an isomorphism of $\prod_{i \in I} A_i$ onto $\prod_{(i, j) \in J} A_{ij}$, since the operations act coordinate by coordinate on both sides. So $B \in \mathsf{P}(\mathcal{K})$.

(2) For $\mathsf{SH} \leq \mathsf{HS}$, let $D \in \mathsf{SH}(\mathcal{K})$, with an embedding $e \colon D \to C$ and a homomorphism $h$ of some $A \in \mathcal{K}$ onto $C$. The set $A' = h^{-1}(e(D))$ is nonempty, since $h$ is onto. It is a subuniverse, since $e(D)$ is one and $h$ is a homomorphism. So $A' \in \mathsf{S}(\mathcal{K})$, and the restriction of $e^{-1} \circ h$ to $A'$ is a homomorphism onto $D$. Hence $D \in \mathsf{HS}(\mathcal{K})$.

For $\mathsf{PS} \leq \mathsf{SP}$, let $B \cong \prod_{i \in I} A_i$ with $A_i \in \mathsf{S}(\mathcal{K})$. Choose embeddings $e_i \colon A_i \to C_i$ with $C_i \in \mathcal{K}$, as in @rem:hsp-witnesses. The map $(a_i)_{i \in I} \mapsto (e_i(a_i))_{i \in I}$ is a homomorphism in each coordinate, and it is injective since each $e_i$ is injective. So $B$ embeds into $\prod_{i \in I} C_i$, and $B \in \mathsf{SP}(\mathcal{K})$.

For $\mathsf{PH} \leq \mathsf{HP}$, let $B \cong \prod_{i \in I} B_i$ with $B_i \in \mathsf{H}(\mathcal{K})$. Choose $A_i \in \mathcal{K}$ and homomorphisms $h_i$ of $A_i$ onto $B_i$, as in @rem:hsp-witnesses. The map $h$ with $h(a)_i = h_i(a_i)$ is a homomorphism $\prod_{i \in I} A_i \to \prod_{i \in I} B_i$, coordinate by coordinate. It is onto: for $b \in \prod_{i \in I} B_i$, the axiom of choice gives an $a_i \in h_i^{-1}(b_i)$ for each $i$. So $B \in \mathsf{HP}(\mathcal{K})$.
:::

::: definition def:hsp-variety (Variety) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
A **variety** is a class of algebras closed under $\mathsf{H}$, $\mathsf{S}$ and $\mathsf{P}$.
:::

This is not the affine variety of A4 (@def:noeth-variety). In this volume a variety is always a class of algebras. The groups, the abelian groups, the rings, the lattices and the Boolean algebras each form a variety. So does the class of all algebras of $\mathcal{L}$.

::: theorem thm:hsp-tarski (Tarski) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
For each class $\mathcal{K}$, the class $\mathsf{HSP}(\mathcal{K})$ is a variety, and it is contained in each variety that contains $\mathcal{K}$.
:::

::: proof
Let $\mathcal{V} \supseteq \mathcal{K}$ be a variety. By monotonicity $\mathsf{HSP}(\mathcal{K}) \subseteq \mathsf{HSP}(\mathcal{V}) \subseteq \mathcal{V}$. By @prop:hsp-operator-rules,
$$ \mathsf{H}\,\mathsf{HSP} = \mathsf{HSP}, \quad \mathsf{S}\,\mathsf{HSP} \leq \mathsf{HSSP} = \mathsf{HSP}, \quad \mathsf{P}\,\mathsf{HSP} \leq \mathsf{HPSP} \leq \mathsf{HSPP} = \mathsf{HSP} . $$
:::

We write $\mathsf{V}(\mathcal{K}) = \mathsf{HSP}(\mathcal{K})$, the *variety generated by* $\mathcal{K}$, and $\mathsf{V}(A)$ for $\mathsf{V}(\{A\})$. Burris and Sankappanavar prove the same theorem and name it after Tarski [@burrissankappanavar1981, Chapter II, Theorem 9.5, pp. 61-62]. @fig:hsp-operators shows the rules and the chain that ends in $\mathsf{V}(\mathcal{K})$.

::: figure fig:hsp-operators {fig=a14-hsp-operators width=0.85}
The rules of @prop:hsp-operator-rules. Each arrow is an inclusion that holds for every class $\mathcal{K}$. The top row is the chain that ends in $\mathsf{V}(\mathcal{K})$.
:::

::: check chk:hsp-operators

1. Let $\mathcal{K} = \{\mathbb{Z}\}$, the group $(\mathbb{Z}, +, -, 0)$. Is $\mathbb{Z}/2$ in $\mathsf{H}(\mathcal{K})$? Is $\mathbb{Z} \times \mathbb{Z}$ in $\mathsf{H}(\mathcal{K})$?
2. Use @prop:hsp-operator-rules to decide whether $\mathsf{SP}(\mathcal{K})$ is closed under $\mathsf{S}$ and under $\mathsf{P}$.
:::
