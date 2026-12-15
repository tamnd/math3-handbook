---
title: "Link: the units as a group"
---

The facts of this chapter have a short form in the language of groups. This section gives it for the readers of A3. The rest of the volume does not depend on it, and each later chapter proves what it needs with congruences.

## The units as a group {#sec:zn-units-group link=A3}

By @prop:zn-units-closed, the product of two units modulo $n$ is a unit, 1 is a unit, and each unit has an inverse that is a unit. The product is associative and commutative. So $(\mathbb{Z}/n\mathbb{Z})^{\times}$ with multiplication is an [[abelian-group|abelian group]] with $\varphi(n)$ elements, the [[group-of-units|group of units]] of $\mathbb{Z}/n\mathbb{Z}$. A3 writes $U(n)$ for it and $\mathbb{Z}/n$ for $\mathbb{Z}/n\mathbb{Z}$ with addition, which is a [[group]] too.

Several results of the chapter are cases of general facts about groups.

- @prop:zn-reduced-scale says that $x \mapsto ax$ permutes the elements of the group. This holds in every group, and it is why each row of a group table holds each element once.
- Euler's theorem says that $a^{\varphi(n)} = 1$ for each $a$ in a group of order $\varphi(n)$. In A3, Lagrange's theorem on subgroups shows that the [[order-of-element|order of an element]] divides the order of the group, and so $g^{|G|} = e$ for every finite group $G$. The proof of @prop:euler-theorem is the proof of this for abelian groups.
- By @thm:zn-crt-map, the map $\rho$ sends units to pairs of units, and it keeps products. So it is a [[group-isomorphism|group isomorphism]] from $(\mathbb{Z}/mn\mathbb{Z})^{\times}$ onto the product group $(\mathbb{Z}/m\mathbb{Z})^{\times} \times (\mathbb{Z}/n\mathbb{Z})^{\times}$ when $\gcd(m, n) = 1$.
- The pairing proof of Wilson's theorem works in any finite abelian group: the product of all elements equals the product of the elements $g$ with $g^2 = e$. @exr:zn-product-of-units and @exr:zn-gauss-product find this product for the groups $(\mathbb{Z}/n\mathbb{Z})^{\times}$.

The two names do not mean two subjects. Number theory asks questions about integers, and group theory supplies the words for their structure. Chapter 2 asks when $(\mathbb{Z}/n\mathbb{Z})^{\times}$ is a cyclic group, that is, when one unit has all units as its powers. The answer, the theorem on primitive roots, is a statement about this group and about integers at the same time.
