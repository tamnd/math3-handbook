---
title: Beyond principal ideal domains
---

## Where the structure theorem stops

The structure theorem (@thm:snf-structure) has two hypotheses: the ring is a principal ideal domain, and the module is finitely generated. This section drops each in turn and shows a module that is not a direct sum of cyclic modules. Each example rests on one idea: in a domain, two nonzero elements always meet.

## Two variables

Let $k$ be a field, $R = k[x, y]$ and $\mathfrak{m} = (x, y)$, the ideal of the polynomials with constant term $0$. It is a finitely generated submodule of the free module $R$, and it has no torsion. Over a principal ideal domain such a module is free (@thm:snf-submodule-free). Over $R$ it is not.

::: proposition prop:pidm-xy-not-free (The ideal $(x, y)$)
Let $R = k[x, y]$ and $\mathfrak{m} = (x, y)$.

1. Any two elements of $\mathfrak{m}$ are linearly dependent over $R$, and $\mathfrak{m}$ is not free.
2. $\mathfrak{m}$ is indecomposable: if $\mathfrak{m} = N_1 \oplus N_2$, then $N_1 = 0$ or $N_2 = 0$.
3. $\mathfrak{m}$ is not a direct sum of cyclic modules.
:::

::: proof
1. For $a, b \in \mathfrak{m}$, $b \cdot a - a \cdot b = 0$, and the coefficients $(b, -a)$ are not both $0$ unless $a = b = 0$. So a basis of $\mathfrak{m}$ has at most one element. It is not empty, since $\mathfrak{m} \neq 0$. A basis $\{c\}$ would give $\mathfrak{m} = Rc$. Then $c$ divides $x$ and $y$, so $c$ is a nonzero constant, which is not in $\mathfrak{m}$. So $\mathfrak{m}$ is not free.

2. Let $\mathfrak{m} = N_1 \oplus N_2$, and suppose that $a \in N_1$ and $b \in N_2$ are both nonzero. The product $ab$ is $b \cdot a \in N_1$ and also $a \cdot b \in N_2$, so $ab \in N_1 \cap N_2 = 0$. But $R$ is a domain, so $ab \neq 0$. So $N_1 = 0$ or $N_2 = 0$.

3. By part 2, a direct sum of cyclic modules equal to $\mathfrak{m}$ has one nonzero summand, so $\mathfrak{m}$ would be cyclic, $\mathfrak{m} = Rc$. Part 1 showed that this fails.
:::

The proof uses only that $R$ is a domain and that the ideal is not principal. So every ideal of a domain that is not principal is indecomposable and not free. The ideal $I = (2, 1 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$ is an example, and @thm:proj-ideal-not-free showed that it is projective. The ideal $\mathfrak{m}$ is not even projective (@exr:proj-not-projective-m).

::: figure fig:pidm-xy {fig=a6-pidm-xy width=0.8}
The monomials $x^iy^j$ with $i, j \leq 4$ as points. The ideal $(x, y)$ holds all of them except $1$. The multiples of $x$ fill the columns $i \geq 1$, the multiples of $y$ fill the rows $j \geq 1$, and the two regions overlap in the multiples of $xy$. The overlap is the relation $y \cdot x - x \cdot y = 0$, and it is why the two generators are not a basis.
:::

## Modules that are not finitely generated

Over $\mathbb{Z}$ the second hypothesis matters. The rationals have no torsion, and they are not free (@prop:modh-q-not-free). The argument of part 2 above shows more: if $\mathbb{Q} = N_1 \oplus N_2$ with $a = p/q \in N_1$ and $b = r/s \in N_2$ nonzero, then $qr \cdot a = pr = ps \cdot b$ is a nonzero element of $N_1 \cap N_2$. So $\mathbb{Q}$ is indecomposable, and it is not cyclic, so it is not a direct sum of cyclic groups.

The product $\mathbb{Z}^{\mathbb{N}}$ of countably many copies of $\mathbb{Z}$ is the group of all integer sequences, with the sum taken term by term. It has no torsion, and it contains the direct sum $\mathbb{Z}^{(\mathbb{N})}$ of the sequences with finitely many nonzero terms, which is free with the basis $e_0, e_1, e_2, \dots$ The product itself is not free. We state this without proof.

::: theorem thm:pidm-baer-specker (Baer and Specker)
1. The group $\mathbb{Z}^{\mathbb{N}}$ is not a free abelian group [@baer1937].
2. Every countable subgroup of $\mathbb{Z}^{\mathbb{N}}$ is free [@specker1950].
3. Every homomorphism $\mathbb{Z}^{\mathbb{N}} \to \mathbb{Z}$ is zero on the sequences that start with $N$ zeros, for some $N$. So $\operatorname{Hom}(\mathbb{Z}^{\mathbb{N}}, \mathbb{Z}) \cong \mathbb{Z}^{(\mathbb{N})}$, by restriction to the $e_n$ [@specker1950].
:::

Part 2 shows that no countable test can see the failure in part 1: every countable piece of $\mathbb{Z}^{\mathbb{N}}$ is free, but the whole is not. Part 3 gives part 1. If $\mathbb{Z}^{\mathbb{N}}$ had a basis $B$, then $B$ would be uncountable, since $\mathbb{Z}^{\mathbb{N}}$ is uncountable and a free abelian group on a countable set is countable. By @thm:modh-free-universal the homomorphisms to $\mathbb{Z}$ would match the maps $B \to \mathbb{Z}$, and there are uncountably many of them. Part 3 says that there are only countably many.

## Dedekind domains

Between the principal ideal domains and $k[x, y]$ lie the rings of integers of number fields, such as $\mathbb{Z}[\sqrt{-5}]$. There, ideals need not be principal, but every nonzero ideal is projective, and Steinitz's theorem (@thm:proj-steinitz) describes the finitely generated projective modules: each nonzero one is $R^{n-1} \oplus J$ for an ideal $J$, where $n \geq 1$ is its rank, and $J$ matters only up to multiplication by a nonzero element of the field of fractions. Over such a ring a finitely generated module without torsion is a direct sum of ideals, so it is projective [@steinitz1911]. For a finitely generated module $M$ with torsion submodule $T$, the quotient $M/T$ has no torsion, so it is projective, and the sequence $0 \to T \to M \to M/T \to 0$ splits by @thm:proj-equivalent. So $M \cong T \oplus R^{n-1} \oplus J$ when $M \neq T$, and the structure theorem survives with one change: the free part $R^n$ becomes $R^{n-1} \oplus J$, and the class of $J$ is a new invariant. A7 proves these results for all Dedekind domains.

::: check chk:pidm-beyond
1. Find $r, s \in k[x, y]$, not both $0$, with $r \cdot x^2 + s \cdot (xy + y^2) = 0$.
2. Is the ideal $(2, x)$ of $\mathbb{Z}[x]$ free? Is it indecomposable?
3. Show that $\mathbb{Z}[\tfrac12] = \{ a/2^n : a \in \mathbb{Z}, \ n \geq 0 \}$ is not a direct sum of cyclic groups.
:::
