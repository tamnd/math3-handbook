---
title: "Link: good and bad bases"
---

This section is for the readers of C9 Cryptography. The later chapters do not depend on it. Minkowski's theorem says that a lattice has a short vector, but it does not say how to find it. In small dimensions this is easy, and in large dimensions a cipher can rest on it.

## Short vectors in many dimensions {#sec:geon-link-lattices link=C9}

Let $\Lambda$ be a lattice in $\mathbb{R}^n$ of covolume $V$. The cube $\lvert x_i \rvert \leq V^{1/n}$ has the volume $2^nV$, so by @cor:geon-compact it contains a vector $v \neq 0$ of $\Lambda$. Its length is at most
$$ \lvert v \rvert \leq \sqrt n \, V^{1/n} . $$ {#eq:geon-short-vector}
The proof counts volumes, and no step of it computes $v$.

If the basis is given, the way to $v$ depends on the basis. The lattice of @fig:geon-bases has the basis $(2, 1)$, $(-1, 2)$ with a right angle, and there the shortest vectors can be read off. The basis $(3, 4)$, $(4, 7)$ hides them. Both bases give the same lattice, but one is good and the other is bad. For a basis $v_1, \dots, v_n$ the number
$$ \frac{\lvert v_1 \rvert \cdots \lvert v_n \rvert}{\operatorname{covol}(\Lambda)} \geq 1 $$
measures this. It is $1$ exactly when the vectors are orthogonal. For the two bases of the example it is $1$ and $\sqrt{65} = 8.06\ldots$.

In the plane the steps of @alg:geon-short turn each basis into a good one, with a quotient of at most $\frac2{\sqrt3}$ (@exr:geon-good-basis). It is Euclid's algorithm in two dimensions, and it is fast. For large $n$ there is no longer one simple rule that says which vector to subtract from which. The known methods either need a time that grows exponentially with $n$, or they find a vector that can be longer than the shortest one by a factor that grows with $n$ [@miccianciogoldwasser2002].

Cryptography uses the difference between the two kinds of bases. The person who builds a lattice from a good basis knows short vectors. The person who sees only a bad basis must search for them. For $n$ of several hundred no fast method for this search is known, also not for a quantum computer [@peikert2016]. The security of the systems is a belief that rests on this experience, and not a theorem.

C9 continues from here. It introduces the dual lattice, the LLL algorithm for a basis that is good enough for many uses, and the hard problems on which the ciphers rest. Some of these systems use ideals in the ring $\mathbb{Z}[\zeta_m]$, and then the lattices are those of @thm:geon-covolume.
