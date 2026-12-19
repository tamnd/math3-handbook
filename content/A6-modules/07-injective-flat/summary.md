---
title: Summary
---

- A module $E$ is injective when each map $A \to E$ extends along each injection $A \to B$. Then $\operatorname{Hom}_R(-, E)$ is exact, and $E$ is a direct summand of each module that contains it (@prop:injf-injective-forms).
- By Baer's criterion it is enough to extend maps from left ideals into $R$ (@thm:injf-baer). Over a principal ideal domain, injective means divisible (@thm:injf-pid-divisible). So $\mathbb{Q}$, $\mathbb{Q}/\mathbb{Z}$ and the Prüfer groups $\mathbb{Z}(p^\infty)$ are injective, while $\mathbb{Z}$ and $\mathbb{Z}/n$ are not.
- $\mathbb{Q}/\mathbb{Z}$ is the direct sum of the groups $\mathbb{Z}(p^\infty)$, whose proper subgroups are the finite cyclic groups $H_k$ (@prop:injf-prufer). Division by $n$ in $\mathbb{Z}(p^\infty)$ has $p^j$ solutions, where $p^j$ is the power of $p$ in $n$ (@alg:injf-prufer).
- Characters $M \to \mathbb{Q}/\mathbb{Z}$ separate the elements of $M$ (@prop:injf-character). So each module lies in an injective module, a submodule of $\operatorname{Hom}_{\mathbb{Z}}(R, D)$ for a product $D$ of copies of $\mathbb{Q}/\mathbb{Z}$ (@thm:injf-enough-injectives).
- A module $N$ is flat when $- \otimes_R N$ keeps injective maps injective. Projective modules are flat (@prop:injf-projective-flat), and over a principal ideal domain flat means torsion-free (@thm:injf-flat-torsion-free). So $\mathbb{Q}$, $\mathbb{Z}_{(p)}$ and $\mathbb{Z}^{\mathbb{N}}$ are flat but not projective. Over a commutative ring, $N$ is flat exactly when $N^+$ is injective (@prop:injf-lambek).
- The localized module $S^{-1}M$ has the fractions $m/s$, with $m/s = m'/s'$ when $u(s'm - sm') = 0$ for some $u \in S$ (@def:injf-localized-module). It is $S^{-1}R \otimes_R M$ (@thm:injf-localization-tensor), and $\mathbb{Z}_{(p)} \otimes \mathbb{Z}/n \cong \mathbb{Z}/p^e$ for the power $p^e$ of $p$ in $n$ (@eq:injf-zp-zn).
- Localization is exact, so $S^{-1}R$ is flat (@prop:injf-localization-exact). A module is $0$, and a map is injective or onto, exactly when this holds at each maximal ideal (@thm:injf-local-global).
- Over $\mathbb{Z}$: free and projective are the same, flat is torsion-free and injective is divisible. @fig:injf-table marks eight groups with these properties.
