---
title: Rings that fill space
---

Take a key ring and pass a second ring through it, so that the two rings hold each other like links of a chain. You cannot pull them apart without a cut. Now try to add a third ring that holds each of the first two in the same way, and stays apart from each of them. Draw it. It goes once through the first ring and once through the second, and it does not touch either of them.

In 1931 Hopf found a way to fill all of space with such rings [@hopf1931]. Each two of them are linked once, and no two of them meet. One ring is a straight line, a circle through the point at infinity. The others lie on nested tori around a central ring, as in @fig:hfib-rings. The rings are the fibers of a map from the sphere $S^3$ to the sphere $S^2$: each point of $S^2$ has one ring over it. Since the rings are linked, the map is not homotopic to a constant map, and so $\pi_3(S^2)$ is not trivial.

In type theory a map with all fibers of one shape is a family of types. A family over $S^2$ with the fiber $S^1$ is given by one equivalence of $S^1$ for each point of $S^1$, since $S^2$ is the suspension of $S^1$. The multiplication of the circle gives these equivalences. The total space is then a join $S^1 * S^1$, which is $S^3$ by Chapter 6. This chapter builds the family and reads off homotopy groups from it.

Two tools come first. The first one is the classification of coverings: a family of sets over a connected type is the same as a set with an action of the fundamental group. The second one is the long exact sequence of a map. It links the homotopy groups of the base, of the total space and of the fiber. For the Hopf family it gives $\pi_2(S^2) \cong \mathbb{Z}$, from $\pi_1(S^1) \cong \mathbb{Z}$ of Chapter 8.

::: check chk:hfib-opening

1. In your drawing, how many times does the third ring pass through the first ring?
2. Hopf's rings fill space. Can two of them meet?
3. Which group of Chapter 8 gives $\pi_2(S^2)$ in this chapter?
:::
