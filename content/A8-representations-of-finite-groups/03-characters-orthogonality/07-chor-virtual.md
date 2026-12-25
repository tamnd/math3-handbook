---
title: Virtual characters
---

Sums and products of characters are characters, but differences are not. In $S_3$, $\operatorname{sgn} - 1$ has the value $-2$ at a reflection and $0$ at $1$. A representation with this character would have the degree $0$, so it would be $0$ and have the character $0$. Differences are still useful, since they let us subtract the parts of a character that we know.

::: definition def:chor-virtual (Virtual character)
A **virtual character** of $G$ is a difference $\chi - \psi$ of two characters of $G$. The virtual characters form the set $R(G) \subset \mathcal{C}(G)$.
:::

::: lean def:chor-virtual
:::

Every character is a sum of irreducible characters, so the virtual characters are the integer combinations $\sum_{\chi}a_\chi\chi$ of the irreducible characters, with $a_\chi \in \mathbb{Z}$. These coefficients are unique by @thm:chor-basis. So $R(G)$ is a free abelian group with the basis $\operatorname{Irr}(G)$. By @prop:chor-constructions it is closed under products, so it is a ring, the ring of virtual characters. A virtual character is a character exactly when all its coefficients are at least $0$.

::: proposition prop:chor-virtual-irreducible (Irreducibility of virtual characters) {lean="none: the proof needs that the irreducible characters are an orthonormal basis of the virtual characters, which is left to a later pass"}
Let $\theta \in R(G)$ with $\langle \theta, \theta \rangle = 1$ and $\theta(1) > 0$. Then $\theta$ is an irreducible character.
:::

::: proof
Write $\theta = \sum_\chi a_\chi\chi$ with integers $a_\chi$. By @thm:chor-orthogonality, $\langle \theta, \theta \rangle = \sum_\chi a_\chi^2$. A sum of squares of integers is $1$ only when one $a_\chi$ is $\pm 1$ and the others are $0$. So $\theta = \pm\chi$ for one $\chi \in \operatorname{Irr}(G)$. Since $\theta(1) > 0$ and $\chi(1) > 0$, the sign is $+$.
:::

Both conditions are needed. The virtual character $-\chi$ has the norm $1$ and is not a character, and $\theta(1) > 0$ rules it out. A class function with the norm $1$ that is not in $R(G)$, such as $\frac{1}{\sqrt{2}}(1 + \operatorname{sgn})$, need not be a character either.

The proposition finds irreducible characters without the table. In $S_4$, take the edge character $\varepsilon = 6, 2, 2, 0, 0$ of Section 3.4 and the point character $\pi = 4, 2, 0, 1, 0$. Then $\varepsilon - \pi = 2, 0, 2, -1, 0$, with the norm $\frac{1}{24}(4 + 0 + 3 \cdot 4 + 8 \cdot 1 + 0) = 1$ and the value $2$ at $1$. So $\varepsilon - \pi$ is an irreducible character, and indeed it is $\chi_2$. In $S_3$, the symmetric square $3, 1, 0$ of the plane minus the trivial character is $2, 0, -1$, the plane again. Chapter 4 uses this method to complete the table of $A_5$, and Chapter 5 builds virtual characters from induced characters.

The cube gives a second example. Let $\varphi = 3, 1, 3, 0, 1$ be the character of $S_4$ on the three pairs of opposite faces, which is $1 + \chi_2$ by Section 3.4. Then $\varepsilon - \varphi = 3, 1, -1, 0, -1$, with the norm $\frac{1}{24}(9 + 6 + 3 + 0 + 6) = 1$ and the value $3$ at $1$. So it is irreducible. It is $\chi_3$, found here without the points.

The norm also measures how far a virtual character is from being irreducible. If $\langle \theta, \theta \rangle = 2$, then $\theta = \pm\chi \pm \psi$ for two distinct irreducible characters $\chi$ and $\psi$, since $1 + 1$ is the only way to write $2$ as a sum of squares of integers. For $S_4$, the virtual character $\theta = \pi - 1 - \operatorname{sgn} = 2, 2, -2, -1, 0$ has the norm $\frac{1}{24}(4 + 24 + 12 + 8 + 0) = 2$. Since $\langle \theta, \chi_3 \rangle = 1$, it is $\chi_3 - \operatorname{sgn}$, and it is not a character.

::: check chk:chor-virtual
1. Is $2, 0, -1$ minus $1, 1, 1$ a character of $S_3$?
2. Show that $\langle \theta, \psi \rangle$ is an integer for all $\theta, \psi \in R(G)$.
3. Write $\chi_3 \cdot \chi_3$ for $S_4$ as an integer combination of $\operatorname{Irr}(S_4)$.
:::
