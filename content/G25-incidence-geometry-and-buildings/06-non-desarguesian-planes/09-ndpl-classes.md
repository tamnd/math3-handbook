---
title: A map of the planes
---

We have now met planes with different amounts of symmetry: the Pappian and the Desarguesian planes, the Moufang planes, the translation planes and their duals, and the Hughes planes. This section puts them on one map, first by the pairs $(C, l)$ for which a plane is $(C, l)$-transitive, and then by the planes of order $9$.

## Transitivity as a measure

For a projective plane $\Pi$ let
$$ \mathcal{T}(\Pi) = \{ (C, l) : \Pi \text{ is } (C, l)\text{-transitive} \} . $$
An isomorphism $g$ of $\Pi$ onto a plane $\Pi'$ maps $\mathcal{T}(\Pi)$ onto $\mathcal{T}(\Pi')$, by the transport step in the proof of @thm:ndpl-moufang. So the shape of $\mathcal{T}(\Pi)$ is a property of the plane and not of its coordinates. The results of this chapter and of Chapter 2 read as follows.

- $\Pi$ is a translation plane with respect to a line $l$ if and only if $\mathcal{T}(\Pi)$ contains the pair $(C, l)$ for each point $C$ of $l$ (@def:ndpl-translation-plane).
- $\Pi$ is a Moufang plane if and only if $\mathcal{T}(\Pi)$ contains each pair $(C, l)$ in which the point $C$ lies on the line $l$ (@def:ndpl-moufang).
- $\Pi$ is Desarguesian if and only if $\mathcal{T}(\Pi)$ contains all pairs (@cor:dsrg-all).
- For a translation plane $\Pi(Q)$, the pair $((\infty), [0, 0])$ lies in $\mathcal{T}(\Pi(Q))$ if and only if $Q$ is a near-field (@prop:ndpl-associative).

The **Lenz-Barlotti classification** sorts the projective planes by the possible sets $\mathcal{T}(\Pi)$. Lenz gave it in 1954, and Barlotti refined it in 1957. We take the following facts from the survey in Coulter's paper [@coulter2016, Section 5]. The types run from I and II, with few or no transitivities, up to the type VII.2 of the Desarguesian planes. No plane has the type VI. A translation plane, and also the dual of a translation plane, has the type IV or higher. A plane with a translation line and a translation point on this line has the type V or higher. Infinite planes are known of the types III.1, III.2 and VII.1, but no finite plane has one of these types. For VII.1 the reason is the theorem of Artin and Zorn of Section 6.8. Coulter wrote in 2016 that it is not known whether finite planes of the types I.2, I.3, I.4 and II.2 exist.

At the bottom of the scale are the Hughes planes. They were the first infinite class of planes without any $(C, l)$-transitivity, and in 2025 they and the planes of Figueroa of 1982 were the only known infinite classes of this kind [@brittaincoulterhui2025, Section 2]. @fig:ndpl-map shows how the classes of this chapter contain each other.

::: figure fig:ndpl-map {fig=g25-ndpl-map width=0.8}
The classes of projective planes in this chapter. Pappian planes lie inside Desarguesian planes, which lie inside Moufang planes. Moufang planes are translation planes for each line and dual translation planes for each point. For finite planes the three inner classes are one class. The Hughes planes lie outside both translation classes.
:::

## The four planes of order nine

There are exactly four projective planes of order $9$ up to isomorphism [@moorhouse2007, Section 6 and Example 7.4]. Moorhouse cites for this a computer search by Lam, Kolesova and Thiel of 1991. The four planes are the following.

1. $\mathbf{P}^2(\mathbb{F}_9)$, which is Pappian.
2. The Hall plane of order $9$. By @ex:ndpl-hall-nine it is the plane of the near-field of Section 6.1. It is a translation plane with respect to $l_\infty$.
3. The dual of the Hall plane. It has a translation point.
4. The Hughes plane of order $9$ of Section 6.6.

The classical plane and the Hughes plane are isomorphic to their duals, and the Hall plane is not [@moorhouse2007, Section 6]. The full collineation groups of the four planes have $1$, $2$, $2$ and $2$ orbits on the lines. Removing a line of each orbit gives exactly $1 + 2 + 2 + 2 = 7$ affine planes of order $9$ up to isomorphism [@moorhouse2007, Example 7.4]. The program of this chapter adds a count that tells three of the planes apart at once. The plane $\mathbf{P}^2(\mathbb{F}_9)$ has no subplane of order $2$, the Hall plane and its dual have $51840$ each, and the Hughes plane has $33696$ (@exr:ndpl-fano-count).

## Larger orders

The notes of Moorhouse list the known planes of some small orders [@moorhouse2007, Table 6.6]. In the version of August 2017 that we read, there are at least $22$ planes of order $16$, at least $193$ planes of order $25$ and at least $13$ planes of order $27$, up to isomorphism. Up to isomorphism and duality these are at least $13$, $99$ and $8$ planes. For each prime order up to $31$ the table lists only $\mathbf{P}^2(\mathbb{F}_p)$. In the notes Moorhouse calls the question whether there is a finite plane whose order is not a prime power the most significant open problem of finite geometry. He calls the question whether each plane of prime order is Desarguesian perhaps the second [@moorhouse2007, Section 6]. On 1 January 2027, the day of our search, we found no report that settles either question.

::: check chk:ndpl-classes
1. Let $\Pi$ be the Hall plane of order $9$. Which pairs $(C, l)$ with $C$ on $l$ do you know to lie in $\mathcal{T}(\Pi)$? Does $((\infty), [0, 0])$ lie in it?
2. Why can a finite Moufang plane not have the type VII.1?
3. A plane of order $9$ has a subplane of order $2$. Which of the four planes can it be?
:::
