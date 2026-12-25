---
title: The degree criterion
---

@thm:rcc-tower describes the constructible numbers, but to show that a number is not constructible we need a test that does not search through all towers. The degree over $\mathbb{Q}$ is such a test.

## Wantzel's theorem

::: theorem thm:rcc-wantzel (Wantzel's theorem) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
Every constructible number $z$ is algebraic over $\mathbb{Q}$, and its degree $[\mathbb{Q}(z) : \mathbb{Q}]$ is a power of 2.
:::

::: proof
By @thm:rcc-tower there is a tower of quadratic extensions $\mathbb{Q} = K_0 \subset \dots \subset K_n$ with $z \in K_n$. By the tower law $[K_n : \mathbb{Q}] = 2^n$, which is finite. So $z$ is algebraic, and $\mathbb{Q} \subset \mathbb{Q}(z) \subset K_n$. By @cor:fext-degree-divides, $[\mathbb{Q}(z) : \mathbb{Q}]$ divides $2^n$. The divisors of $2^n$ are the powers $2^k$ with $k \leq n$.
:::

The theorem gives a test that needs one number, the degree. To show that $z$ is not constructible, find its minimal polynomial over $\mathbb{Q}$, and check that its degree is not a power of 2. The test needs irreducibility, and A4 gave us tools for that: rational roots for degree 2 and 3 (@thm:irrt-degree-three), Eisenstein's criterion (@thm:irrt-eisenstein), and reduction modulo a prime.

## Doubling the cube

::: theorem thm:rcc-cube (Cubics and the cube) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
(a) Let $f \in \mathbb{Q}[x]$ have degree 3 and no root in $\mathbb{Q}$. Then no root of $f$ in $\mathbb{C}$ is constructible.

(b) The number $\sqrt[3]{2}$ is not constructible, so the cube cannot be doubled with ruler and compass.
:::

::: proof
(a) A polynomial of degree 3 with no root in its field is irreducible (@thm:irrt-degree-three). So $f$, divided by its leading coefficient, is the minimal polynomial of each of its roots, and each root has degree 3. Since 3 is not a power of 2, no root is constructible by @thm:rcc-wantzel.

(b) The polynomial $x^3 - 2$ has no rational root: by the rational root theorem a root would be one of $\pm 1, \pm 2$, and none of their cubes is 2. By (a), $\sqrt[3]{2}$ is not constructible. A cube of volume 2 has edge $\sqrt[3]{2}$ in the unit of the given cube.
:::

@fig:rcc-cube shows the two cubes. The unit edge is given, and the problem asks for the edge of the second cube.

::: figure fig:rcc-cube {fig=a5-rcc-cube width=0.7}
A cube of edge 1 and a cube of edge $\sqrt[3]{2} \approx 1.26$, with twice the volume. The edge $\sqrt[3]{2}$ has degree 3 over $\mathbb{Q}$, so it lies at the top of no tower of quadratic extensions.
:::

This is the proof that S16 announced for @thm:cns-impossible (a). Part (a) of @thm:rcc-cube is a little stronger, since it allows rational coefficients.

::: example ex:rcc-degree-examples (Four numbers tested by degree)
1. $\sqrt 2 + \sqrt 3$ has degree 4 (@ex:fext-minpoly-sqrt23), a power of 2, and it is constructible by @prop:rcc-field.
2. $1 + \sqrt[3]{4}$ is not constructible. If it were, then $\sqrt[3]{4}$ and $\sqrt[3]{2} = \sqrt[3]{4}^2/2$ would be too.
3. $\sqrt[6]{2}$ has the minimal polynomial $x^6 - 2$, irreducible by Eisenstein's criterion at 2. Its degree 6 is not a power of 2, so it is not constructible. Note that 6 is even: the test asks for a power of 2, not for an even number.
4. The real root of $x^3 + x + 1$ is not constructible, since the cubic has no rational root ($\pm 1$ give 3 and $-1$).
:::

::: pitfall pit:rcc-power-not-enough (A power of 2 is necessary, not sufficient)
@thm:rcc-wantzel says that a constructible number has degree a power of 2. It does not say the converse. There are numbers of degree 4 that are not constructible; @sec:rcc-converse gives one. To prove that a number is constructible, exhibit a tower, as in @thm:rcc-tower.
:::

::: check chk:rcc-degree
1. Is $\sqrt[4]{3}$ constructible? Is $\sqrt[5]{3}$?
2. Is the real root of $x^3 - 3x + 4$ constructible?
3. A number $z$ has degree 12 over $\mathbb{Q}$. Can $z$ be constructible?
:::
