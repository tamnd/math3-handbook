---
title: What G13 recalls from A7, F6 and G7
---

This book does not prove again what A7, F6, G7 and the rest of its closure have proved. This page lists what its first four chapters recall, one short paragraph for each group of ideas, in the order in which the chapters first use them. Each paragraph names the labels of the earlier volumes, so you can open the definition or the theorem itself. From Chapter 5 on, each chapter recalls what it needs at the place where it needs it. The schemes that come back in many chapters are in @sec:g13-how-to-use.

## Used from Chapter 1 on

**Sheaves.** A presheaf on a space $X$ gives a set $F(U)$ for each open set $U$, and a restriction map for each inclusion (@def:shv-presheaf). It is a sheaf when each compatible family of sections glues to exactly one section (@def:shv-sheaf). This condition says that a certain diagram is an equalizer (@thm:shv-equalizer). Chapter 1 takes sheaves of rings and of modules, and tests the condition on a basis of open sets.

**Stalks.** The stalk $F_x$ is the filtered colimit of the sets $F(U)$ over the open sets $U$ that contain $x$, and the image of a section in it is its germ (@def:shv-stalk). Each element of a filtered colimit comes from one stage, and two elements are equal when they become equal at a later stage (@prop:lim-filtered-set). Two sections of a sheaf with the same germs are equal (@prop:shv-germs-equal). A morphism of sheaves is an isomorphism exactly when it is a bijection on every stalk (@thm:shv-stalks-iso).

**The sheaf of a presheaf.** Each presheaf $F$ has a sheafification $F^{\#}$ with the same stalks, and each morphism from $F$ to a sheaf factors through it in one way (@def:shv-sheafification, @thm:shv-sheafification). The constant sheaf comes from a constant presheaf in this way (@def:shv-constant, @prop:shv-constant). The skyscraper sheaf at a point $x$ has the same value on every open set that contains $x$ (@def:shv-skyscraper).

**Exact sequences of sheaves.** The sheaves of abelian groups on a space form an abelian category, and a sequence of them is exact exactly when it is exact on each stalk (@thm:shv-abelian). A map onto a sheaf need not be onto on global sections (@prop:shv-exponential). Chapter 1 and Chapter 8 use both facts.

**Direct and inverse image.** For a continuous map $f : X \to Y$ the sheaf $f_\ast F$ has the sections $F(f^{-1}(V))$ over $V$, and $f^{-1}G$ is built from the sections of $G$ near the image (@def:shv-images). The functor $f^{-1}$ is left adjoint to $f_\ast$ (@thm:shv-image-adjunction). Chapter 1 uses this to write a map of sheaves of rings in two ways.

## Used from Chapter 2 on

**The spectrum of a ring.** $\operatorname{Spec} A$ is the set of the prime ideals of $A$ (@def:prsp-spectrum). Its closed sets are the sets $V(I)$ of the primes that contain an ideal $I$ (@def:prsp-zariski, @prop:prsp-closed-sets). The radical ideals correspond to the closed sets (@thm:prsp-correspondence). A ring map $A \to B$ gives a continuous map $\operatorname{Spec} B \to \operatorname{Spec} A$ (@prop:prsp-functorial). Every open cover of $\operatorname{Spec} A$ has a finite subcover (@prop:prsp-quasi-compact). The subsets that are both open and closed belong to the idempotents of $A$ (@prop:prsp-idempotents). The primes of $\mathbb{Z}[x]$ are of four kinds: $(0)$, $(p)$, $(f)$ and $(p, g)$ (@exr:prsp-dim-zx). Here $p$ is a prime number, $f$ is primitive and irreducible of positive degree, and $g$ is monic and irreducible modulo $p$.

**Generic points and components.** The irreducible closed sets are the sets $V(\mathfrak{p})$, and $\mathfrak{p}$ is the only generic point of $V(\mathfrak{p})$ (@def:prsp-generic-point, @thm:prsp-irreducible). Every prime contains a minimal prime (@prop:prsp-minimal-exist), and the minimal primes belong to the irreducible components (@cor:prsp-minimal-components). The spectrum of a Noetherian ring has finitely many components (@prop:prsp-noetherian-space, @thm:prsp-components).

**Localization.** $A_f$ is the ring of the fractions $a/f^n$ (@def:lclz-away), and it is isomorphic to $A[x]/(fx - 1)$ (@prop:lclz-away-quotient). For a prime $\mathfrak{p}$, $A_{\mathfrak{p}}$ is the local ring of the fractions $a/s$ with $s \notin \mathfrak{p}$ (@def:lclz-at-prime, @prop:lclz-local). A map from $A$ that sends the denominators to units extends in one way to the fractions (@thm:lclz-universal). The primes of $S^{-1}A$ are the primes of $A$ that do not meet $S$ (@thm:lclz-prime-correspondence). Chapter 2 reads $A_f$ as the functions on $D(f)$, and $A_{\mathfrak{p}}$ as a stalk.

**Local questions.** Localization is exact (@prop:injf-localization-exact). It commutes with quotients, and with the sum and the intersection of two submodules (@prop:lclz-operations). A module is $0$, a map is injective or onto, and a sequence is exact as soon as this holds at every maximal ideal (@prop:lclz-exact-local). A ring is reduced exactly when all its local rings are (@prop:lclz-reduced-local).

**Residue fields and fibres.** The residue field of a prime is $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$ (@def:lclz-residue-field). For a ring map $A \to B$ the primes of $B$ over $\mathfrak{p}$ are the primes of $B \otimes_A k(\mathfrak{p})$ (@thm:lclz-fibre). Chapter 2 calls this field $\kappa(x)$, and Chapter 4 makes the fibre a scheme.

**Rings with few primes.** An algebra of finite dimension over a field is Artinian (@prop:nart-finite-algebra), and an Artinian ring is a product of Artinian local rings (@thm:nart-structure). For pairwise coprime ideals the Chinese remainder theorem writes a quotient ring as a product (@thm:rcrt-crt). Chapter 2 finds with them the spectra of finite rings.

**Equivalences and adjoint functors.** A functor is an equivalence of categories exactly when it is fully faithful and each object is isomorphic to one in its image (@thm:eqv-criterion). It keeps isomorphisms, monomorphisms, and initial and terminal objects (@prop:eqv-preserves). A dual equivalence reverses the arrows (@def:eqv-dual). Two left adjoints of one functor are isomorphic in exactly one way that respects the units (@def:adj-adjunction, @thm:adj-unique). For additive functors between abelian categories, a left adjoint is right exact and a right adjoint is left exact (@prop:abc-adjoint-exact). Chapter 2 proves that rings and affine schemes are dually equivalent.

**The dictionary of an affine variety.** Over an algebraically closed field, the points of an affine variety $X$ are the maximal ideals of $k[X]$ (@thm:avar-dictionary). So $X$ is the space of the closed points of $\operatorname{Spec} k[X]$ (@prop:avar-closed-points). The polynomial maps $X \to Y$ correspond to the homomorphisms $k[Y] \to k[X]$ of $k$-algebras (@thm:avar-pullback). For a quasi-projective variety $X$, the ring of regular functions on $X$ takes the place of $k[X]$ (@prop:mrat-to-affine). Chapter 2 proves this for the maps from any locally ringed space to an affine scheme.

## Used from Chapter 3 on

**Projective space over a field.** The points of $\mathbb{P}^n$ are the lines through the origin of $k^{n + 1}$ (@def:pvar-space), and $\mathbb{P}^n$ is covered by $n + 1$ standard affine pieces (@def:pvar-piece). Over a field with $q$ elements it has $1 + q + \dots + q^n$ points (@prop:pvar-count-space). Chapter 3 glues the same pieces over any ring.

**Varieties as glued spaces.** A space with functions has a ring of functions to $k$ on each open set (@def:vspc-space). Affine varieties are glued to prevarieties (@def:vspc-prevariety, @thm:vspc-gluing). A variety is a prevariety with a closed diagonal (@def:vspc-variety). Chapter 3 turns a variety into a scheme, and Chapter 6 takes up the condition on the diagonal again.

**Closed points of algebras of finite type.** A field that is generated as an algebra over $k$ by finitely many elements is a finite extension of $k$ (@thm:nlst-zariski). So each maximal ideal of an affine algebra over $k$ has a residue field that is finite over $k$ (@prop:nlst-residue-fields). In such an algebra, and in an algebra of finite type over $\mathbb{Z}$, each prime is an intersection of maximal ideals (@prop:nlst-jacobson). In the second case the residue fields of the maximal ideals are finite (@prop:nlst-z-residue).

## Used from Chapter 4 on

**Pullbacks.** A pullback of $X \to Z$ and $Y \to Z$ is an object $P$ over both, through which each other such object factors in one way (@def:lim-pullback). Two pullback squares side by side form a pullback rectangle (@prop:lim-pasting). When $Z$ is a terminal object, which receives exactly one morphism from each object (@def:lim-terminal), the pullback is the product. A fibre product of schemes is a pullback in the category of schemes.

**Tensor products of algebras.** The tensor product of two $R$-algebras is an $R$-algebra. For commutative $A$, $B$ and $C$, two maps $A \to C$ and $B \to C$ of $R$-algebras come from exactly one map $A \otimes_R B \to C$ (@thm:tnsm-algebra). The ring $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ is $\mathbb{C} \times \mathbb{C}$ (@prop:tnsm-cc), so a product of two points can have two points. The functor $M \otimes_R -$ is right exact (@thm:tnsm-right-exact).

**Representable functors.** A functor is representable when it is isomorphic to $\operatorname{Hom}(-, A)$ or to $\operatorname{Hom}(A, -)$ for an object $A$ (@def:yon-representable). By the Yoneda lemma the natural transformations from $\operatorname{Hom}(-, X)$ to $F$ are the elements of $F(X)$ (@thm:yon-lemma). So an object is known when all maps to it are known (@cor:yon-iso). A representation is the same as a universal element (@def:yon-universal-element, @prop:yon-universal). Chapter 4 uses this for the maps to a fibre product, and Chapter 12 builds a theory on it.

**Products of projective spaces.** The Segre embedding makes $\mathbb{P}^n \times \mathbb{P}^m$ a projective variety (@prop:mrat-segre). Chapter 7 proves this over any base.
