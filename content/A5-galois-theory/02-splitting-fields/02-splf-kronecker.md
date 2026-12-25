---
title: Kronecker's construction
---

Over $\mathbb{Q}$ the roots of a polynomial already live in $\mathbb{C}$, and we only need to pick out a subfield. Over $\mathbb{F}_2$, or over an abstract field $K$, there is no $\mathbb{C}$ to look in. Kronecker's construction makes a root when none is at hand. A4 proved it (@cor:rquo-root-exists). Let $f \in K[x]$ have degree at least 1, and let $p$ be an irreducible factor of $f$. Then $K[x]/(p)$ is a field that contains $K$, and the class of $x$ is a root of $f$ in it. Its degree over $K$ is $\deg p \le \deg f$.

To reach all the roots, repeat the construction. Adjoin one root $\alpha_1$. Over $K(\alpha_1)$, the factor theorem splits off $x - \alpha_1$, and the quotient has one degree less. Adjoin a root of the quotient, and go on. @fig:splf-kronecker shows the chain of fields.

::: figure fig:splf-kronecker {fig=a5-splf-kronecker width=0.95}
Kronecker's construction for a polynomial $f$ of degree $n$. Each step adjoins a root of what is left of $f$. At the step from $K_{i-1}$ to $K_i = K_{i-1}(\alpha_i)$ the polynomial left has degree $n - i + 1$, so the step has degree at most $n - i + 1$. The degrees multiply to at most $n!$.
:::

::: theorem thm:splf-existence (Existence of a field with all the roots)
Let $f \in K[x]$ have degree $n \geq 1$. There is an extension $L/K$ such that $f$ splits over $L$ as $f = c(x - \alpha_1) \cdots (x - \alpha_n)$ and $L = K(\alpha_1, \dots, \alpha_n)$. For every such $L$, $[L : K] \le n!$.
:::

::: proof
Induction on $n$. For $n = 1$, $f = c(x - \alpha_1)$ with $\alpha_1 \in K$, and $L = K$ works. Let $n \geq 2$. By A4, @cor:rquo-root-exists, there is an extension $K_1 = K(\alpha_1)$ in which $f$ has a root $\alpha_1$, with $[K_1 : K] \le n$. By the factor theorem, $f = (x - \alpha_1)g$ with $g \in K_1[x]$ of degree $n - 1$. By induction, applied to $g$ over $K_1$, there is an extension $L = K_1(\alpha_2, \dots, \alpha_n)$ over which $g$ splits as $c(x - \alpha_2) \cdots (x - \alpha_n)$. Then $f$ splits over $L$, and $L = K(\alpha_1, \dots, \alpha_n)$.

For the bound, let $L = K(\alpha_1, \dots, \alpha_n)$ be any such field, and let $K_i = K(\alpha_1, \dots, \alpha_i)$. Over $K_{i-1}$, the polynomial $f_i = f/(c(x - \alpha_1) \cdots (x - \alpha_{i-1}))$ has degree $n - i + 1$ and the root $\alpha_i$. So $[K_i : K_{i-1}] = \deg m_{\alpha_i, K_{i-1}} \le n - i + 1$. By the tower law (A2, @thm:fld-tower),
$$ [L : K] = \prod_{i=1}^{n} [K_i : K_{i-1}] \le n(n-1)\cdots 1 = n! . $$
:::

::: lean thm:splf-existence
:::

The proof needs no field in which the roots already exist. Each $K_i$ is a quotient ring of a polynomial ring over $K_{i-1}$, so the construction works over $\mathbb{Q}$, over $\mathbb{F}_p$ and over $\mathbb{F}_p(t)$ alike.

::: example ex:splf-kronecker-cbrt2 (Kronecker's construction for x³ − 2)
Over $\mathbb{Q}$, the polynomial $x^3 - 2$ is irreducible, so the first step is $K_1 = \mathbb{Q}[x]/(x^3 - 2)$, of degree 3. Call the class of $x$ in it $t$. Over $K_1$,
$$ x^3 - 2 = (x - t)(x^2 + tx + t^2) . $$
The field $K_1$ is isomorphic to $\mathbb{Q}(\sqrt[3]{2}) \subset \mathbb{R}$ by $t \mapsto \sqrt[3]{2}$, and @sec:splf-roots showed that the quadratic has no root there. So it is irreducible over $K_1$, and $K_2 = K_1[x]/(x^2 + tx + t^2)$ has degree 2 over $K_1$. In $K_2$ the quadratic splits, so $K_3 = K_2$. The degrees are $3 \cdot 2 \cdot 1 = 6 = 3!$, and the bound of the theorem is reached.
:::

::: example ex:splf-kronecker-f2 (Kronecker's construction over F₂)
Over $\mathbb{F}_2$, the polynomial $x^2 + x + 1$ is irreducible. The first step gives $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$, with the class $\alpha$ of $x$. Then $x^2 + x + 1 = (x - \alpha)(x - \alpha - 1)$, so the second step has degree 1, and $[L : \mathbb{F}_2] = 2 = 2!$. For $x^3 + x + 1$ over $\mathbb{F}_2$ the first step has degree 3 and the second has degree 1: if $\beta$ is a root, then so are $\beta^2$ and $\beta^4 = \beta^2 + \beta$. So the bound $3! = 6$ is far from reached. Chapter 5 explains why: over a finite field one root always gives all the others.
:::

::: pitfall pit:splf-factor-first (Adjoin a root of an irreducible factor)
The ring $K[x]/(f)$ is a field only when $f$ is irreducible. For $f = (x^2 - 2)(x^2 - 3)$, the ring $\mathbb{Q}[x]/(f)$ has zero divisors: the classes of $x^2 - 2$ and $x^2 - 3$ are nonzero and their product is zero. Kronecker's construction first picks an irreducible factor $p$ of $f$, and then forms $K[x]/(p)$.
:::

::: check chk:splf-kronecker
1. Check that $\beta^2$ is a root of $x^3 + x + 1$ over $\mathbb{F}_2$ whenever $\beta$ is, using $(a + b)^2 = a^2 + b^2$.
2. What are the possible degrees $[K_1 : K]$ of the first step of Kronecker's construction for $f = (x^2 - 2)(x^3 - 2)$ over $\mathbb{Q}$?
3. Give a polynomial of degree 4 over $\mathbb{Q}$ whose construction has all steps of degree 1.
:::
