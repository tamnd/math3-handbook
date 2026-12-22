---
title: Exercises
---

::: exercise exr:proj-z2-z4 {level=1}
Let $R = \mathbb{Z}/4$, and let $p: R \to \mathbb{Z}/2$ be the reduction $n \mapsto n \bmod 2$, a homomorphism of $R$-modules onto $\mathbb{Z}/2$.

1. Show that $\ker p = 2R = \{0, 2\}$, and that $2R \cong \mathbb{Z}/2$ as $R$-modules.
2. Show that $p$ has no section: there is no homomorphism $s: \mathbb{Z}/2 \to R$ with $ps = \mathrm{id}$. (Hint: $s(1)$ must satisfy $2s(1) = 0$.)
3. Deduce that $\mathbb{Z}/2$ is not projective over $\mathbb{Z}/4$, although it is a submodule of the free module $R$.
:::

::: exercise exr:proj-z2-z6 {level=1}
1. Over $R = \mathbb{Z}/6$, find a section of the reduction $R \to \mathbb{Z}/2$, and show that $\mathbb{Z}/2$ is a projective $R$-module.
2. Over $R = \mathbb{Z}/12$, show that $9$ is an idempotent and that $9R \cong \mathbb{Z}/4$. Is $\mathbb{Z}/4$ projective over $\mathbb{Z}/12$?
3. Is $\mathbb{Z}/2$ projective over $\mathbb{Z}/12$?
:::

::: exercise exr:proj-zn-not-projective {level=1}
Let $n \geq 2$. Show in three ways that $\mathbb{Z}/n$ is not a projective $\mathbb{Z}$-module.

1. By form 2 of @thm:proj-equivalent, with the sequence $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$.
2. By @thm:proj-pid-free.
3. By the definition: show that the identity of $\mathbb{Z}/n$ does not lift through $\mathbb{Z} \to \mathbb{Z}/n$, since every homomorphism $\mathbb{Z}/n \to \mathbb{Z}$ is $0$.
:::

::: exercise exr:proj-trace-rank {level=1}
Let $e = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \\ 0 & 0 & 0 \end{pmatrix}$, acting on the columns $\mathbb{Q}^3$.

1. Check that $e^2 = e$, and find the trace and the rank of $e$.
2. Find the image and the kernel of $e$.
3. Find an invertible $g$ with $g^{-1}eg = \operatorname{diag}(1, 1, 0)$.
4. Reduce the entries of $e$ modulo $2$. Is the result idempotent over $\mathbb{F}_2$, and what are its trace and its rank there?
:::

::: exercise exr:proj-sum-projective {level=1}
1. Over $R = \mathbb{Z}/6$, show that $3R \oplus 4R$ is free, although neither summand is free.
2. Over $\mathbb{Z}$, show that $\mathbb{Z} \oplus \mathbb{Z}/2$ is not projective.
3. Over $S = M_2(k)$, show that $V \oplus V$ is free of rank $1$, where $V = k^2$ is the module of columns.
:::

::: exercise exr:proj-rank-one-q {level=2}
Let $e = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in M_2(\mathbb{Q})$.

1. Show that $e$ is idempotent of rank $1$ exactly when $d = 1 - a$ and $a(1 - a) = bc$. (Hint: use @prop:proj-trace-rank and the identity $e^2 - (\operatorname{tr} e)e + (\det e)I = 0$.)
2. List the idempotents of rank $1$ with $a = 0$.
3. Show that two idempotents of rank $1$ in $M_2(\mathbb{Q})$ are conjugate, and find $g$ with $g^{-1}\begin{pmatrix} 0 & 1 \\ 0 & 1 \end{pmatrix}g = \operatorname{diag}(1, 0)$.
:::

::: exercise exr:proj-q-not-projective {level=2}
Show that $\mathbb{Q}$ is not a projective $\mathbb{Z}$-module. (Hint: if $\mathbb{Q}$ is a direct summand of a free module $F$ with basis $(b_j)$, write the image of $x = 1$ in $F$ as $\sum c_j b_j$. Use that $x = 2^t y_t$ for an element $y_t \in \mathbb{Q}$, for every $t \geq 1$.)
:::

::: exercise exr:proj-triangular {level=2}
Let $R = T_2(k)$ be the ring of upper triangular $2 \times 2$ matrices over a field $k$.

1. Show that $R = Re_{11} \oplus Re_{22}$, and find the dimensions of the two summands over $k$.
2. Show that neither summand is free, and that they are not isomorphic.
3. Let $S_2 = k$, with $\begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$ acting as multiplication by $d$. Show that $S_2$ is a quotient of $Re_{22}$ and that it is not projective. (Hint: a section would send $1$ to an element $v$ of $Re_{22}$ with $kv$ a submodule.)
:::

::: exercise exr:proj-length-two {level=2}
Let $R$ be commutative and let $(a_1, a_2)$ be a unimodular row, with $a_1b_1 + a_2b_2 = 1$.

1. Show that the kernel of $(a_1\ a_2): R^2 \to R$ is free with the basis $(-a_2, a_1)$. (Hint: for $(u, v)$ in the kernel, put $t = b_1v - b_2u$.)
2. Show that $\begin{pmatrix} a_1 & a_2 \\ -b_2 & b_1 \end{pmatrix}$ is invertible, so the row is the first row of an invertible matrix.
3. Apply 1 and 2 to the row $(1 + x, x)$ over $\mathbb{Q}[x]$.
:::

::: exercise exr:proj-resolve-z4 {level=2}
Let $R = \mathbb{Z}/4$.

1. Show that $\cdots \xrightarrow{2} R \xrightarrow{2} R \xrightarrow{2} R \to \mathbb{Z}/2 \to 0$, with every map after the reduction the multiplication by $2$, is a free resolution of $\mathbb{Z}/2$.
2. Show that $\mathbb{Z}/2$ has no free resolution of finite length by finitely generated free $R$-modules. (Hint: @lem:exsq-alternating-product.)
:::

::: exercise exr:proj-compute-ideal {level=2 compute=true}
Let $R = \mathbb{Z}[\sqrt{-5}]$ and $Q = (3, 1 + \sqrt{-5})$.

1. Show that $Q = \{a + b\sqrt{-5} : a \equiv b \pmod 3\}$.
2. Let $\psi(r, s) = 3r + (1 + \sqrt{-5})s$ and $\varphi(x) = \bigl(x, \tfrac{-1 + \sqrt{-5}}{3}x\bigr)$. Show that $\varphi$ maps $Q$ into $R^2$ and that $\psi\varphi = \mathrm{id}_Q$.
3. Find the matrix $e$ of $\varphi\psi$, and check with `examples/A6/projective`, or with a program of your own, that $e^2 = e$, that $\operatorname{tr} e = 1$ and that $e$ has rank $1$.
4. Compare $e$ with the idempotent of @eq:proj-ideal-idempotent.
:::

::: exercise exr:proj-lean-projective {level=2 lean=true}
In Mathlib, `Module.Projective R P` says that $P$ is a projective $R$-module, and the instance `Module.Projective.of_free` makes every free module projective. Prove that $\mathbb{Z}^2$ is a projective $\mathbb{Z}$-module.

```lean
example : Module.Projective ℤ (ℤ × ℤ) := by
  sorry
```
:::

::: exercise exr:proj-dual-basis {level=3}
Show that a left $R$-module $P$ is projective exactly when there are elements $x_j \in P$ and homomorphisms $f_j: P \to R$, for $j$ in a set $J$, with the following property. For each $x \in P$ only finitely many $f_j(x)$ are nonzero, and $x = \sum_j f_j(x)x_j$. Find such $x_1$, $x_2$, $f_1$, $f_2$ for the ideal $I$ of @sec:proj-ideal.
:::

::: exercise exr:proj-ideal-three {level=3}
Let $R = \mathbb{Z}[\sqrt{-5}]$, $I = (2, 1 + \sqrt{-5})$ and $Q = (3, 1 + \sqrt{-5})$.

1. Show that $Q$ is not principal.
2. Show that $x \mapsto \frac{1 + \sqrt{-5}}{2}x$ maps $I$ onto $Q$, and deduce that $I \cong Q$ as $R$-modules.
3. Deduce that $Q$ is projective and not free.
:::

::: exercise exr:proj-not-projective-m {level=3}
Let $R = k[x, y]$ with $k$ a field, and let $\mathfrak{m} = (x, y)$. For an $R$-module $M$, the quotient $M/\mathfrak{m}M$ is a vector space over $k = R/\mathfrak{m}$.

1. Show that $\dim_k R^n/\mathfrak{m}R^n = n$ and $\dim_k \mathfrak{m}/\mathfrak{m}^2 = 2$.
2. Show that $(M \oplus N)/\mathfrak{m}(M \oplus N) \cong M/\mathfrak{m}M \oplus N/\mathfrak{m}N$.
3. Use @thm:proj-koszul to show that if $\mathfrak{m}$ were projective, then $R^2 \cong \mathfrak{m} \oplus R$. Deduce that $\mathfrak{m}$ is not projective, although it is a submodule of $R$.
:::

::: exercise exr:proj-conjugate {level=3}
Let $e, f \in M_n(R)$ be idempotents with $R^n e \cong R^n f$ and $R^n(1 - e) \cong R^n(1 - f)$.

1. Glue the two isomorphisms into a bijective homomorphism $\theta: R^n \to R^n$, and show that $\theta(u) = ug$ for an invertible $g \in M_n(R)$.
2. Show that $eg = gf$, so $f = g^{-1}eg$.
3. Deduce the last sentence of @prop:proj-trace-rank.
:::

::: exercise exr:proj-kaplansky {level=4 source=kaplansky1958}
A commutative ring $R$ is local when its elements that are not units form an ideal $\mathfrak{m}$. Let $R$ be local and $k = R/\mathfrak{m}$.

1. Prove Nakayama's lemma for $R$: if $M$ is a finitely generated $R$-module with $M = \mathfrak{m}M$, then $M = 0$. (Hint: take a shortest list of generators $m_1, \dots, m_n$, and write $m_1 = r_1m_1 + \cdots + r_nm_n$ with $r_i \in \mathfrak{m}$; then $1 - r_1$ is a unit.)
2. Let $P$ be finitely generated and projective, and let $x_1, \dots, x_n \in P$ map to a basis of $P/\mathfrak{m}P$ over $k$. Show that $x_1, \dots, x_n$ generate $P$.
3. Let $p: R^n \to P$ send $e_i$ to $x_i$. Show that $R^n \cong P \oplus \ker p$, and use 1 and the dimensions over $k$ to show that $\ker p = 0$. So $P$ is free.
4. Show that $\mathbb{Z}/4$ and $k[x]/(x^2)$ are local, and deduce part 3 of @exr:proj-z2-z4 once more.
:::

::: exercise exr:proj-unimodular-completion {level=4 source=suslin1976}
Let $R$ be commutative and $a = (a_1, \dots, a_n)$ a unimodular row.

1. Suppose that $a$ is the first row of an invertible matrix $g \in M_n(R)$. Show that the kernel of $a: R^n \to R$ is free with the basis $g^{-1}e_2, \dots, g^{-1}e_n$.
2. Deduce that the row $(x, y, z)$ over the ring of @prop:proj-sphere is not the first row of an invertible $3 \times 3$ matrix.
3. Suppose that $a_1b_1 + a_2b_2 = 1$. Show that $\begin{pmatrix} a_1 & a_2 & a_3 \\ -b_2 & b_1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ has determinant $1$.
4. Use @thm:proj-quillen-suslin to show that every unimodular row over $k[x_1, \dots, x_m]$ is the first row of an invertible matrix.
:::
