---
title: Algebraically closed fields
---

Over $\mathbb{Q}$ the polynomial $x^2 - 2$ has no root, and over $\mathbb{R}$ the polynomial $x^2 + 1$ has none. Over $\mathbb{C}$ every polynomial has a root, by the fundamental theorem of algebra. This section names that property, gives four forms of it, and proves that the algebraic numbers have it too.

## Four equivalent conditions

::: definition def:aclo-closed (Algebraically closed field)
A field $F$ is an **algebraically closed field** when every polynomial in $F[x]$ of degree at least 1 has a root in $F$.
:::

::: theorem thm:aclo-closed-equiv (Four forms of algebraic closedness)
For a field $F$ the following are equivalent.

1. Every polynomial in $F[x]$ of degree at least 1 has a root in $F$.
2. Every polynomial in $F[x]$ of degree at least 1 is a constant times a product of linear factors in $F[x]$.
3. The irreducible polynomials in $F[x]$ are exactly the polynomials of degree 1.
4. If $E/F$ is an algebraic extension, then $E = F$.
:::

::: proof
(1) implies (2). We induct on the degree $n$ of $f$. For $n = 1$ the polynomial $f$ is linear. For $n \geq 2$, $f$ has a root $a \in F$ by (1), so $f = (x - a)g$ with $\deg g = n - 1$. By induction $g$ is a product of linear factors, and so is $f$.

(2) implies (3). A polynomial of degree 1 is irreducible. A polynomial of degree at least 2 is a constant times at least two linear factors, so it is not irreducible.

(3) implies (4). Let $\alpha \in E$ and let $m$ be its minimal polynomial over $F$. Then $m$ is irreducible, so $m$ has degree 1 by (3). So $m = x - \alpha$ and $\alpha \in F$.

(4) implies (1). Let $f$ have degree at least 1, and let $p$ be an irreducible factor of $f$. Then $E = F[x]/(p)$ is a field and a finite extension of $F$ of degree $\deg p$, by @thm:rquo-adjoin-root. A finite extension is algebraic (@thm:fext-finite-algebraic), so $E = F$ by (4), and $\deg p = 1$. The root of $p$ is a root of $f$ in $F$.
:::

Condition (2) says that every polynomial splits over $F$ (@def:splf-splits), so $F$ is its own splitting field for every polynomial. Condition (4) says that $F$ has no room left for algebraic elements. In terms of degrees, every finite extension of $F$ has degree 1.

::: example ex:aclo-closed-examples (Which fields are algebraically closed)
1. $\mathbb{C}$ is algebraically closed. This is the fundamental theorem of algebra (@thm:fta-fundamental), proved in Chapter 6 as @thm:ftgt-fta.
2. $\mathbb{R}$ is not, since $x^2 + 1$ has no real root. By condition (4) this is the same as saying that $\mathbb{C}$ is a proper algebraic extension of $\mathbb{R}$.
3. $\mathbb{Q}$ is not, since $x^2 - 2$ has no rational root.
4. $\mathbb{F}_p$ is not. Every $a \in \mathbb{F}_p$ has $a^p = a$, so $x^p - x + 1$ takes the value 1 at every element of $\mathbb{F}_p$. For $p = 3$ it is $x^3 - x + 1$, with the values $1, 1, 1$ at $0, 1, 2$.
:::

Part 4 of the example extends to every finite field (@exr:ffld-closure). For a finite field $K$ the polynomial $1 + \prod_{a \in K}(x - a)$ takes the value 1 at each element. So an algebraically closed field is infinite.

## The algebraic numbers

The field $\overline{\mathbb{Q}}$ of the algebraic numbers is the set of complex numbers that are algebraic over $\mathbb{Q}$ (@ex:fext-algebraic-numbers). It is a subfield of $\mathbb{C}$ by @thm:fext-algebraic-subfield. It is much smaller than $\mathbb{C}$, and still every polynomial over it has a root in it. The proof works in any algebraically closed field.

::: proposition prop:aclo-qbar-closed (The algebraic elements of an algebraically closed field)
Let $L/K$ be an extension with $L$ algebraically closed, and let $K'$ be the set of the elements of $L$ that are algebraic over $K$. Then $K'$ is a field, and it is algebraically closed. In particular $\overline{\mathbb{Q}}$ is algebraically closed.
:::

::: proof
$K'$ is an intermediate field of $L/K$ by @thm:fext-algebraic-subfield. Let $f \in K'[x]$ have degree at least 1. Since $L$ is algebraically closed, $f$ has a root $\alpha \in L$. The element $\alpha$ is algebraic over $K'$, since $f(\alpha) = 0$, and every element of $K'$ is algebraic over $K$. So $\alpha$ is algebraic over $K$ by @thm:fext-algebraic-tower, and $\alpha \in K'$. For the last sentence take $K = \mathbb{Q}$ and $L = \mathbb{C}$.
:::

The proof finds the root of $f$ in $\mathbb{C}$ and then shows that it lies in $\overline{\mathbb{Q}}$. It does not say how to find a polynomial with integer coefficients for the root. Take $f = x^2 - \sqrt 2$, with a root $\alpha = \sqrt[4]{2}$. Then $\alpha^4 = 2$, so $x^4 - 2$ is such a polynomial. In general one multiplies $f$ by its conjugates over $\mathbb{Q}$, as in Chapter 1.

::: pitfall pit:aclo-real-algebraic (Real algebraic numbers are not enough)
The set $\overline{\mathbb{Q}} \cap \mathbb{R}$ of real algebraic numbers is a field, but it is not algebraically closed: $x^2 + 1$ has no root in it. @prop:aclo-qbar-closed needs a field $L$ that is algebraically closed, and $\mathbb{R}$ is not.
:::

The algebraic numbers are not all of $\mathbb{C}$. @sec:aclo-countable shows that $e$ and $\pi$ lie outside $\overline{\mathbb{Q}}$, and that in a sense almost every complex number does.

::: check chk:aclo-closed
1. Find a polynomial of degree 2 over $\mathbb{F}_2$ with no root in $\mathbb{F}_2$, and one of degree 4 over $\mathbb{F}_5$ with no root in $\mathbb{F}_5$.
2. Use condition (3) of @thm:aclo-closed-equiv to show that the only irreducible polynomials in $\mathbb{C}[x]$ are linear, and give an irreducible quadratic in $\mathbb{R}[x]$.
3. The number $\alpha = \sqrt{1 + \sqrt[3]{2}}$ is a root of $x^2 - (1 + \sqrt[3]{2})$. Find a nonzero polynomial with rational coefficients that has $\alpha$ as a root.
:::
