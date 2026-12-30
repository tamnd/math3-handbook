---
title: The same theorem three times
---

A group homomorphism $h \colon G \to H$ gives an isomorphism $G/\ker h \cong h(G)$ (@thm:hom-first-isomorphism). A ring homomorphism gives the same, with an ideal in place of a normal subgroup (@thm:rquo-first-isomorphism). A homomorphism of modules gives it with a submodule (@thm:modh-isomorphism-theorems). Each proof sends the class of $a$ to $h(a)$ and checks three facts. The map is well defined, it respects the operations, and it is injective.

The proofs use the kernel only through one relation on the domain:
$$ a \sim a' \iff h(a) = h(a') . $$ {#eq:alc-kernel-relation}
For groups, $h(a) = h(a')$ exactly when $a^{-1} a' \in \ker h$. So the classes of $\sim$ are the cosets of $\ker h$, and the normal subgroup is the class of $1$. For rings and modules, $h(a) = h(a')$ exactly when $a' - a \in \ker h$, and the ideal or the submodule is the class of $0$. In each case $\sim$ is an [[equivalence-relation|equivalence relation]] that the operations respect: if $a \sim a'$ and $b \sim b'$, then $ab \sim a'b'$.

So the relation is the basic object, and the normal subgroup is one of its classes. For groups and rings, one class fixes the whole relation. For lattices this can fail. Let $\mathbf{4}$ be the chain $0 < 1 < 2 < 3$, as a lattice. A map between chains that keeps the order keeps maxima and minima, so it is a lattice homomorphism. Send two neighbours of $\mathbf{4}$ to one point of the chain $0 < 1 < 2$, and keep the order. The relations of these three maps have the classes $\{0\}, \{1, 2\}, \{3\}$, or $\{0\}, \{1\}, \{2, 3\}$, or $\{0, 1\}, \{2\}, \{3\}$. The identity map gives equality. The class $\{0\}$ of $0$ is the same for equality and the first relation. The class $\{1\}$ is the same for equality and the second, and $\{2\}$ and $\{3\}$ for equality and the third. So in $\mathbf{4}$, no single class fixes the relation.

This chapter therefore works with the relations themselves, the congruences, for algebras of any kind.

::: check chk:alc-opening

1. Which pairs $(a, b)$ of integers satisfy @eq:alc-kernel-relation for the ring homomorphism $\mathbb{Z} \to \mathbb{Z}/6$? Which class is the ideal $6\mathbb{Z}$?
2. Let $\mathbf{3}$ be the chain $0 < 1 < 2$ and $\mathbf{2}$ the chain $0 < 1$. Let $g \colon \mathbf{3} \to \mathbf{2}$ be given by $g(0) = g(1) = 0$ and $g(2) = 1$. Find the classes of the relation of $g$. Which of them are ideals of the lattice $\mathbf{3}$ (@def:ltc-ideal)?
:::
