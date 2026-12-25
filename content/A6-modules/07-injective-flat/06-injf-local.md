---
title: Local properties
---

## One prime at a time

A finite abelian group $A$ is the direct sum of its localizations $A_{(p)}$, so $A = 0$ exactly when each $A_{(p)}$ is $0$. For $A = \mathbb{Z}/60$ the localizations are $\mathbb{Z}/4$, $\mathbb{Z}/3$ and $\mathbb{Z}/5$ at $2$, $3$ and $5$, and $0$ at the other primes. For $\mathbb{Q}/\mathbb{Z}$, the localization at $p$ is $\mathbb{Z}(p^\infty)$ (@exr:injf-local-groups). @fig:injf-local shows both.

Maps can be checked in the same way. Let $f: \mathbb{Z} \to \mathbb{Z}$ be $x \mapsto 2x$. At a prime $p \neq 2$, $f_{(p)}$ is multiplication by $2$ on $\mathbb{Z}_{(p)}$, and it is bijective, since $2$ is a unit there. At $p = 2$, $f_{(2)}$ is injective but not onto, since $1 \notin 2\mathbb{Z}_{(2)}$. So $f$ is injective and not onto, and the prime $2$ is where it fails to be onto.

::: figure fig:injf-local {fig=a6-injf-local width=0.95}
Two abelian groups seen one prime at a time. The primes $2, 3, 5, 7, 11$ are marked on a line. Above each prime is the localization of $\mathbb{Z}/60$ there: $\mathbb{Z}/4$, $\mathbb{Z}/3$, $\mathbb{Z}/5$, and $0$ at $7$ and $11$. Below each prime is the localization of $\mathbb{Q}/\mathbb{Z}$, the Prüfer group $\mathbb{Z}(p^\infty)$.
:::

For a maximal ideal $\mathfrak{m}$ and a map $f: M \to N$, write $f_{\mathfrak{m}}: M_{\mathfrak{m}} \to N_{\mathfrak{m}}$ for $(R \setminus \mathfrak{m})^{-1} f$, that is, $f_{\mathfrak{m}}(x/s) = f(x)/s$.

::: theorem thm:injf-local-global (Local to global)
Let $R$ be a commutative ring and $M$ an $R$-module.

1. If $M_{\mathfrak{m}} = 0$ for each maximal ideal $\mathfrak{m}$ of $R$, then $M = 0$.
2. A linear map $f: M \to N$ is injective exactly when $f_{\mathfrak{m}}$ is injective for each maximal ideal $\mathfrak{m}$. It is onto exactly when $f_{\mathfrak{m}}$ is onto for each $\mathfrak{m}$.
:::

::: proof
1. Let $x \in M$ with $x \neq 0$. The set $I = \{r \in R : rx = 0\}$ is an ideal, and $1 \notin I$. By @prop:rquo-maximal-exists, $I$ lies in a maximal ideal $\mathfrak{m}$. If $x/1 = 0$ in $M_{\mathfrak{m}}$, then $ux = 0$ for some $u \notin \mathfrak{m}$. But then $u \in I \subseteq \mathfrak{m}$, which is not possible. So $x/1 \neq 0$, and $M_{\mathfrak{m}} \neq 0$.

2. Let $K = \ker f$. The sequence $0 \to K \to M \xrightarrow{f} N$ is exact, so by @prop:injf-localization-exact, $0 \to K_{\mathfrak{m}} \to M_{\mathfrak{m}} \to N_{\mathfrak{m}}$ is exact, and $\ker f_{\mathfrak{m}} \cong K_{\mathfrak{m}}$. If $f$ is injective, then $K = 0$ and each $K_{\mathfrak{m}} = 0$. If each $f_{\mathfrak{m}}$ is injective, then each $K_{\mathfrak{m}} = 0$, and $K = 0$ by part 1. For onto maps, let $C = N/f(M)$. The exact sequence $M \to N \to C \to 0$ gives the exact sequence $M_{\mathfrak{m}} \to N_{\mathfrak{m}} \to C_{\mathfrak{m}} \to 0$, so $f_{\mathfrak{m}}$ is onto exactly when $C_{\mathfrak{m}} = 0$. Part 1 ends the proof as before.
:::

::: lean thm:injf-local-global
:::

The maximal ideals of $\mathbb{Z}$ are the ideals $p\mathbb{Z}$. So an abelian group is $0$ when each $A_{(p)}$ is $0$, and a homomorphism of abelian groups is injective or onto when it is so at each prime. One prime is not enough: $\mathbb{Z}/3$ has $(\mathbb{Z}/3)_{(2)} = 0$.

A property of modules or of maps is local when it holds exactly when it holds at each maximal ideal. The theorem says that being $0$, being injective and being onto are local. Flatness is local too, and @exr:injf-flat-local proves this for abelian groups. The ring $R_{\mathfrak{m}}$ has one maximal ideal, as $\mathbb{Z}_{(p)}$ does (@prop:idom-local). Its non-units are the fractions $a/s$ with $a \in \mathfrak{m}$, and they form an ideal. Chapter 9 names such rings local rings, and studies modules over them. A local property can be checked over local rings, where modules are easier to handle.

::: check chk:injf-local
1. For $f: \mathbb{Z}/12 \to \mathbb{Z}/12$, $x \mapsto 2x$, find the primes $p$ for which $f_{(p)}$ is not injective.
2. Let $M = \bigoplus_p \mathbb{Z}/p$, the sum over all primes. Find $M_{(q)}$ for a prime $q$.
3. Show that $x \mapsto 6x$ on $\mathbb{Z}$ is not onto, by finding the primes where its localization is not onto.
:::
