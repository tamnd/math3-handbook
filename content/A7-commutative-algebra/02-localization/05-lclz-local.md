---
title: Local properties
---

A6 proved that a module is $0$ when it is $0$ at each maximal ideal, and that injective and onto maps can be tested in the same way (A6, @thm:injf-local-global). @fig:lclz-local-global shows the test for multiplication by $6$ on $\mathbb{Z}$. At each prime $p \nmid 6$ the map is multiplication by a unit of $\mathbb{Z}_{(p)}$. At $2$ and $3$ it is injective and not onto. So the map is injective and not onto.

::: figure fig:lclz-local-global {fig=a7-lclz-local-global width=0.9}
Multiplication by $6$ on $\mathbb{Z}$, prime by prime. A filled dot means that the localized map at that prime has the property of its row, and a hollow dot means that it does not. Every prime passes the test for injective, and $2$ and $3$ fail the test for onto.
:::

::: definition def:lclz-local-property (Local property)
A property of rings is a **local property** when a ring $A$ has it exactly when $A_{\mathfrak{p}}$ has it for every prime $\mathfrak{p}$ of $A$. The same words apply to properties of modules and of maps of modules, with $M_{\mathfrak{p}}$ and $f_{\mathfrak{p}}$.
:::

::: lean def:lclz-local-property
:::

::: proposition prop:lclz-exact-local (Exactness is local)
Let $M$ be an $A$-module, and $L \xrightarrow{f} M \xrightarrow{g} N$ maps of $A$-modules. The following are local, and each holds as soon as it holds at every maximal ideal:

1. $M = 0$;
2. $f$ is injective, or $f$ is onto;
3. the sequence is exact at $M$.
:::

::: proof
If $M = 0$ then every $M_{\mathfrak{p}} = 0$, and the maximal ideals are among the primes. Part 1 of @thm:injf-local-global gives the converse. Part 2 follows in the same way from part 2 of that theorem. For part 3, let $H = \ker g / \operatorname{im} f$. By exactness of localization, $H_{\mathfrak{p}} \cong \ker g_{\mathfrak{p}} / \operatorname{im} f_{\mathfrak{p}}$. So the sequence is exact at $M_{\mathfrak{p}}$ exactly when $H_{\mathfrak{p}} = 0$, and part 1 applies to $H$.
:::

::: lean prop:lclz-exact-local
:::

So $A$ embeds in $\prod_{\mathfrak{m}} A_{\mathfrak{m}}$, the product over the maximal ideals, since the kernel is $0$ at each $\mathfrak{m}$. For $\mathbb{Z}/360$ this is the map to $\mathbb{Z}/8 \times \mathbb{Z}/9 \times \mathbb{Z}/5$, which the Chinese remainder theorem makes an isomorphism. For $\mathbb{Z}$ the map $\mathbb{Z} \to \prod_p \mathbb{Z}_{(p)}$ is injective and far from onto: the element $(1/3, 1, 1, \dots)$, with $1/3$ at $p = 2$ and $1$ at every other prime, is not the image of an integer.

::: proposition prop:lclz-reduced-local (Being reduced is local)
A ring $A$ is reduced exactly when $A_{\mathfrak{p}}$ is reduced for every prime $\mathfrak{p}$. It suffices that $A_{\mathfrak{m}}$ is reduced for every maximal $\mathfrak{m}$.
:::

::: proof
By @prop:lclz-operations, $\operatorname{nil}(A_{\mathfrak{p}}) = \operatorname{nil}(A)_{\mathfrak{p}}$, the localization of the $A$-module $\operatorname{nil}(A)$. Now @prop:lclz-exact-local, part 1, applies to the module $\operatorname{nil}(A)$.
:::

::: lean prop:lclz-reduced-local
:::

The proof says more. The ring $A_{\mathfrak{p}}$ fails to be reduced exactly at the primes where $\operatorname{nil}(A)_{\mathfrak{p}} \neq 0$. Take $A = k[x, y]/(x^2, xy)$, the line with the embedded point of @ex:prsp-embedded. Here $\operatorname{nil}(A) = (x)$, since $x^2 = 0$ and $A/(x) \cong k[y]$ is reduced. At a prime $\mathfrak{p}$ with $y \notin \mathfrak{p}$, $x = xy/y = 0$ in $A_{\mathfrak{p}}$. At a prime that contains $x$ and $y$, no element outside $\mathfrak{p}$ kills $x$, since the elements that kill $x$ are those of $(x, y)$. So the ring is reduced at every point but the origin. @sec:lclz-support calls such a set of points the support of the module $\operatorname{nil}(A)$.

Not every property is local. The ring $k \times k$ has two primes, $k \times 0$ and $0 \times k$, and its local rings at them are copies of $k$, so they are domains. But $k \times k$ is not a domain (@exr:lclz-domain-not-local). Being Noetherian is not local either (@exr:lclz-product-fields). Chapter 5 shows that being integrally closed is local for domains, and Chapter 12 shows that flatness is local. Flatness over $\mathbb{Z}$ was @exr:injf-flat-local of A6.

::: pitfall
A module can be free at every prime without being free. Over $\mathbb{Z}[\sqrt{-5}]$ the ideal $(2, 1 + \sqrt{-5})$ is not principal, so it is not free, and Chapter 10 shows that each of its localizations at a prime is free of rank $1$. Freeness is not a local property.
:::

::: check chk:lclz-local
1. For $f : \mathbb{Z} \to \mathbb{Z}$, $x \mapsto 10x$, find the primes $p$ where $f_{(p)}$ is not onto.
2. Is $\mathbb{Z}/4$ reduced? Check it at its one prime.
3. Show that $\mathbb{Z}/6$ is reduced by finding its local rings.
:::
