---
title: How to use this book
---

An odd prime $p$ splits in $\mathbb{Q}(i)$ exactly when $p \equiv 1 \pmod 4$. Of the first $10000$ primes, $4984$ split. The law is a congruence: the residue of $p$ modulo $4$ decides it. Now take the polynomial $x^3 - 2$. Among the first $10000$ primes without $2$ and $3$, it has three roots modulo $p$ for $1634$ primes, one root for $5010$ primes, and no root for $3354$ primes. No congruence decides which primes give three roots, and Chapter 10 proves this. But over the field $\mathbb{Q}(\sqrt{-3})$ the splitting field of $x^3 - 2$ is a cyclic extension of degree $3$, and there a congruence on the primes of $\mathbb{Q}(\sqrt{-3})$ decides it. Class field theory says that this is no accident. For each abelian extension $L$ of a number field $K$, the way a prime of $K$ splits in $L$ depends only on its class in a group that comes from $K$ only. The milestone of the book is this theorem, the Artin reciprocity law, with a full proof. @fig:t6-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:t6-chapter-graph {fig=t6-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. Each box names its part, and the boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it.
:::

## Why read it

A Galois extension $L/K$ of number fields with an abelian group is a class field. Class field theory finds all of them from the arithmetic of $K$. The Galois group of $L/K$ is a quotient of the idele class group $C_K$, a group that comes from $K$ only. The map from $C_K$ to the Galois group sends the class of each prime that does not ramify in $L$ to its Frobenius. Its kernel is the group of norms from $L$. Each open subgroup of finite index in $C_K$ is the group of norms of one abelian extension. Over $\mathbb{Q}$ these extensions are the subfields of the cyclotomic fields. For a squarefree $n > 0$ with $n \not\equiv 3 \pmod 4$, the Hilbert class field of $\mathbb{Q}(\sqrt{-n})$ decides which primes have the form $x^2 + ny^2$.

The book proves these theorems by one method. A field $K$ has a module $C_K$ with an action of the Galois group: the multiplicative group $K^\times$ when $K$ is a local field, and the idele class group when $K$ is a number field. Two facts on the cohomology of this module give the whole theory: $H^1 = 0$, and $H^2$ is cyclic of the order of the group. From these facts Tate's theorem gives an isomorphism from $C_K$ modulo norms onto the abelianized Galois group. The book proves Tate's theorem once, in Chapter 2. The local chapters prove the two facts for $K^\times$, and the global chapters prove them for the idele classes. The theory of Lubin and Tate then makes the local map explicit, and the global map is the product of the local maps.

When you finish the book, you can:

- compute Tate cohomology groups and Herbrand quotients, and use Tate's theorem;
- compute the Brauer group of a local field and the invariant of a cyclic algebra;
- find the norm group of an abelian extension of $\mathbb{Q}_p$, and the extension that belongs to a given open subgroup;
- build the Lubin-Tate extensions and read off their Galois groups and their ramification groups;
- work with adeles, ideles, moduli and ray class groups;
- state and use the Artin reciprocity law in the form with ideles and in the form with ideals, and compute conductors;
- find the Hilbert class field of a small quadratic field, and decide which primes have the form $x^2 + ny^2$ for some $n$;
- prove Chebotarev's density theorem and compute the densities of the types of factorization of a polynomial;
- decide from local data whether a central simple algebra over a number field is split, and whether a quadratic form over a number field is isotropic;
- state Tate duality for finite modules over local fields, and compute an Euler characteristic.

## Who this book is for

The book is for graduate students who have finished two volumes. From T5 Local Fields you need the local fields and their extensions. You need the index of the $n$-th powers in $K^\times$ (@sec:lcdv-powers) and the norms on the units of an unramified extension (@sec:lunr-local). You also need the ramification groups of the cyclotomic extensions of $\mathbb{Q}_p$ in the upper numbering (@sec:lrmg-cyclotomic). The Hilbert symbol of order $2$ with its formulas (@sec:lqfm-formulas), weak approximation (@sec:labs-approximation) and Krasner's lemma (@sec:lext-krasner) are necessary too. From A10 Homological Algebra you need the cohomology of groups. That is the cohomology of cyclic groups (@sec:grco-cyclic), Shapiro's lemma with restriction and corestriction (@sec:grco-subgroups), and Hilbert's Theorem 90 with Kummer theory (@sec:grco-galois). It is also the Brauer group of a Galois extension as $H^2$ (@sec:grco-brauer) and the exact sequence of inflation and restriction (@sec:grss-normal-subgroup).

Some tools come from earlier volumes. From T2 Algebraic Number Theory you need the Frobenius element (@sec:ramk-frobenius) and the theorem on $S$-units (@sec:unth-s-units), in Chapters 7 and 8. Chapter 10 uses the Dedekind zeta function of T2 with its pole at $1$ (@sec:dzet-formula) and Dirichlet density. From A5 Galois Theory you need the Krull topology (@sec:igal-krull) and the Galois group of a finite field as $\hat{\mathbb{Z}}$ (@sec:igal-closure-fp), from Chapter 2 on. From A6 Modules you need central simple algebras (@sec:csa-central-simple) and the Skolem-Noether theorem (@sec:csa-skolem-noether), in Chapters 3 and 11. From A3 Groups you need $p$-groups and their centers (@sec:act-class-equation), in Chapter 1. From T1 Elementary Number Theory you need the power residue symbols and quadratic reciprocity, in Chapter 8.

The closure of this book holds A1 to A7, A10, F1, F3, F6, G1, N1, N2, N3, N5, T1, T2, T5 and the school volumes S1 to S21, S23 and S24. Analytic number theory beyond T2, the representations of finite groups and étale cohomology are not assumed. No proof uses a zero-free region of an $L$-function or an Artin $L$-function. Take the test @sec:t6-are-you-ready first. It takes about an hour. Each answer names the section of an earlier volume that teaches the skill.

## How a chapter goes

Each chapter has the same parts.

1. An opening section with a question and a small computation on one of the examples of the stock below.
2. Goals and prerequisites.
3. The sections, at most nine. Each section gives definitions, theorems with full proofs, and worked examples.
4. "Check yourself" at the end of each section: three short questions, with answers at the end of the chapter.
5. Notes: the history of the ideas, where they go, and other books.
6. A summary, with a table of the symbols of the chapter.
7. Fifteen to eighteen exercises on a ladder of four steps. One star (★) is a direct use of a section, and four stars (★★★★) are harder problems, each from a source that the solution names. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read the proof of a general theorem, check it on $\mathbb{Q}$, on $\mathbb{Q}_p$ or on a quadratic field. After the proof, close the book and write the proof again in your own words.

The book keeps these rules.

- Each theorem is first seen on $\mathbb{Q}$, $\mathbb{Q}_p$ or a quadratic field.
- A number that a sentence claims is in a table, and a program of `examples/T6` computes the table.
- Each chapter tests its signs on one example: the unramified extensions, $\mathbb{C}$ over $\mathbb{R}$, or the cyclotomic fields over $\mathbb{Q}$. The tests are in the section on notation below.
- Before each long proof the text gives its plan in four lines, and the proof follows the plan.
- A theorem that the book states and does not prove is marked "stated", with its source. The text says at this place that it is not proved here.
- The word "open" always has a date. A problem is open on that date in the sources that the text names. The text does not call a problem open without such a date.

No result with a full proof rests on a stated theorem. The stated theorems are remarks and pointers. They are the theorem of Nakayama and Tate on two neighbouring degrees, Schmid's formula in characteristic $p$, and the class field theory of global function fields. They are also the bound on the relations of the Galois group of a class field tower, and Chebotarev's theorem with natural density and its effective forms. Then comes the theorem that each central simple algebra over a number field is cyclic. The last ones are the Grunwald-Wang theorem in full, the Euler characteristic formula for each finite module over a local field, and the Poitou-Tate sequence with the global Euler characteristic. Where the book uses one of them in an example, the text says so.

The book proves the global theory for number fields. It proves the local theory for all local fields, also for the fields $\mathbb{F}_q((t))$ of characteristic $p$. For the global fields of characteristic $p$ it states the results with a source, and says which steps change.

## The stock of examples

The same examples run through the book.

- The field $\mathbb{Q}_p$ with its quadratic and cyclotomic extensions, the unramified extensions of a local field, and the fields $\mathbb{R}$ and $\mathbb{C}$.
- The field $\mathbb{F}_q((t))$, with the Carlitz module of T5 as its Lubin-Tate group.
- The quadratic fields $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-5})$, $\mathbb{Q}(\sqrt{-14})$, $\mathbb{Q}(\sqrt{-23})$ and $\mathbb{Q}(\sqrt{-30030})$.
- The cyclotomic fields $\mathbb{Q}(\zeta_m)$, the field $\mathbb{Q}(\sqrt[3]{2})$ and the field $\mathbb{Q}(\sqrt{13}, \sqrt{17})$.
- The quaternion algebras over $\mathbb{Q}$, with Hamilton's quaternions as the first of them.

You can check some numbers now. The norms from $\mathbb{C}$ to $\mathbb{R}$ are the positive real numbers, so $\mathbb{R}^\times$ modulo norms has two elements, as many as $\operatorname{Gal}(\mathbb{C}/\mathbb{R})$. The class group of $\mathbb{Q}(\sqrt{-23})$ has order $3$, and the splitting field of $x^3 - x - 1$ is an unramified extension of $\mathbb{Q}(\sqrt{-23})$ of degree $3$. Chapter 9 proves that it is the Hilbert class field. Hamilton's quaternions over $\mathbb{Q}$ have the local invariant $1/2$ at $2$ and at $\infty$, and $0$ at the other places. The sum of the invariants is $0$ in $\mathbb{Q}/\mathbb{Z}$, as Chapter 8 proves for each central simple algebra over a number field.

## Notation

$K$, $L$ and $M$ are fields, and $L/K$ is finite and Galois unless the text says otherwise. $G = \operatorname{Gal}(L/K)$, or $G$ is a finite group, and $H$ is a subgroup. $G_K = \operatorname{Gal}(K^{\mathrm{sep}}/K)$ is the absolute Galois group. $K^{\mathrm{ab}}$ and $K^{\mathrm{ur}}$ are the maximal abelian and the maximal unramified extensions of $K$ in $K^{\mathrm{sep}}$. $n = [L : K]$, and $n_v = [L_w : K_v]$ is the local degree at a place $w$ over $v$, with $G_w \subseteq G$ the decomposition group of $w$. A local field is a nonarchimedean local field, as in T5. The text names $\mathbb{R}$ and $\mathbb{C}$ each time. For a local field, $\mathcal{O}_K$ is the ring of integers, $U_K$ the group of units, $U_K^{(i)} = 1 + \mathfrak{m}^i$, $\pi$ a uniformizer and $q$ the size of the residue field.

$\hat H^q(G, M)$ is the Tate cohomology of a finite group, for all $q \in \mathbb{Z}$, and $H^q(K, M) = H^q(G_K, M)$ for a discrete $G_K$-module. $N_G = \sum_{\sigma \in G} \sigma$ is the norm element and $I_G$ the augmentation ideal. For a cyclic group, $h(M) = |\hat H^0(G, M)|/|\hat H^1(G, M)|$ is the Herbrand quotient. The letter $h$ never means a class number, and the class number of $K$ is $h_K$. $\operatorname{Br}(K)$ is the Brauer group and $\operatorname{inv}_K$ the invariant map. $u_{L/K}$ is the fundamental class, which is not the fundamental class of a manifold.

$\operatorname{rec}_K$ is the local reciprocity map, $\operatorname{rec}_{L/K}$ the reciprocity map of a class formation, and $\operatorname{Art}_{L/K}$ the global Artin map. The letters $\varphi$ and $\psi$ stay the functions of Herbrand of T5. $F_f$ is a Lubin-Tate formal group, $[a]_f$ its endomorphisms and $\Lambda_n$ its $\pi^n$-torsion points. $K_{\pi,n} = K(\Lambda_n)$ is a Lubin-Tate field, and $K_m$ is the unramified extension of degree $m$ of a local field. $\mathbb{A}_K$, $\mathbb{I}_K$ and $C_K$ are the adeles, the ideles and the idele classes. $\mathfrak{m} = \mathfrak{m}_0 \mathfrak{m}_\infty$ is a modulus, $\mathrm{Cl}_{\mathfrak{m}}$ the ray class group and $K_{\mathfrak{m}}$ the ray class field. $H_K$ is the Hilbert class field, and $H$ without a subscript is a subgroup. $(a, b)_v$ is the Hilbert symbol of order $n$ at $v$. $M^D = \operatorname{Hom}(M, \mu)$ is the Cartier dual, with $\mu$ the group of all roots of unity in $K^{\mathrm{sep}}$.

The signs of class field theory differ from book to book. This book fixes them once.

- The Frobenius is arithmetic: it acts on the residue field as $x \mapsto x^q$.
- $\hat H^{-2}(G, \mathbb{Z}) = H_1(G, \mathbb{Z}) \cong I_G/I_G^2 \cong G^{\mathrm{ab}}$, with $g - 1 \mapsto g$.
- For the connecting map $\delta$ in the first factor of a cup product, $\delta(a \cup b) = \delta a \cup b$.
- The fundamental class $u_{L/K}$ has the invariant $1/[L : K]$. The reciprocity map sends $a$ to $g$ exactly when the class of $a$ in $\hat H^0$ is $\bar g \cup u_{L/K}$.
- The map $r_\pi$ of Lubin and Tate sends a unit $u$ to the action of $[u^{-1}]_f$ on the torsion points.
- The Hilbert symbol is $(a, b)_v = \operatorname{rec}_v(b)(\alpha)/\alpha$ for $\alpha^n = a$.

With these choices the book checks four tests of the sign. $\operatorname{rec}_K(\pi)$ acts on $K^{\mathrm{ur}}$ as the Frobenius. $\operatorname{rec}_{\mathbb{R}}(-1)$ is the complex conjugation. For a unit $u \in \mathbb{Z}_p^\times$, $\operatorname{rec}_{\mathbb{Q}_p}(u)$ acts on the $p$-power roots of unity as $\zeta \mapsto \zeta^{u^{-1}}$. The Artin symbol of a prime $p \nmid m$ acts on $\mathbb{Q}(\zeta_m)$ as $\zeta \mapsto \zeta^p$. A reference such as "T5, Theorem 7.4" points to a result of T5.

## The four parts

Part I, Chapters 1 and 2, is the cohomology. Chapter 1 builds the Tate groups $\hat H^q(G, M)$ for all $q \in \mathbb{Z}$, with their long exact sequence, restriction, corestriction and the transfer. It proves the normal basis theorem, the periodicity for cyclic groups, the properties of the Herbrand quotient, and the theorem that a module with $H^1 = H^2 = 0$ for all subgroups is cohomologically trivial. Chapter 2 builds the cup products in all degrees and proves Tate's theorem. It defines a class formation and its reciprocity map, and it proves the reciprocity isomorphism, its functoriality, and the norm limitation theorem.

Part II, Chapters 3 to 5, is local class field theory. Chapter 3 computes the Brauer group of a local field, $\operatorname{Br}(K) \cong \mathbb{Q}/\mathbb{Z}$, and of $\mathbb{R}$. So a local field gives a class formation. Chapter 4 proves the local reciprocity law, the unramified case and the functoriality, and it studies the norm groups, the Hilbert symbol of order $n$ and the tame symbol. Chapter 5 builds the formal groups of Lubin and Tate and their torsion points. It proves the local existence theorem and $K^{\mathrm{ab}} = K_\pi K^{\mathrm{ur}}$, finds the upper ramification groups of $K^{\mathrm{ab}}$, and proves the theorem of Hasse and Arf for abelian extensions.

Part III, Chapters 6 to 9, is global class field theory. Chapter 6 builds the adeles and the ideles, proves strong approximation and the compactness of $C_K^1$, and turns the ray class groups into quotients of $C_K$. Chapter 7 computes the cohomology of the ideles. It proves the two inequalities, $H^1(G, C_L) = 0$, and Hasse's norm theorem. The proof of the second inequality is algebraic, so no $L$-function enters before Chapter 10. Chapter 8 proves that the Brauer group of a number field injects into the sum of the local Brauer groups, and that the sum of the local invariants is $0$. So the idele classes give a class formation, and the Artin reciprocity law follows. Chapter 8 also gives the form with ideals and the reciprocity laws of Hilbert and of the power residues. Chapter 9 proves the existence theorem, builds the ray class fields and the Hilbert class field, and proves the theorem of Kronecker and Weber. It treats genus theory, the principal ideal theorem and the class field towers.

Part IV, Chapters 10 to 12, gives applications. Chapter 10 proves Chebotarev's density theorem from the $L$-functions of ray class characters. Chapter 11 proves the theorem of Albert, Brauer, Hasse and Noether, the equality of period and index over a number field, and the theorem of Hasse and Minkowski over a number field. It also treats the Grunwald-Wang theorem with its counterexample and Tate's computation of $H^3$. Chapter 12 proves local Tate duality for finite modules, computes Euler characteristics, and states the global duality theorems.

## Programs and Lean

Each chapter has a package in the language Go, in the folder `examples/T6` of the source of the book, with tests that check it. The package of Chapters 1 and 2 is `examples/T6/tate`. It computes the Tate groups of small groups by the Smith normal form, the Herbrand quotients, the transfer from a table of cosets, and cup products of cochains for cyclic groups. Later packages compute norm groups of extensions of $\mathbb{Q}_p$, Hilbert symbols, Lubin-Tate formal groups, Artin maps, class fields, the densities of Chebotarev's theorem and local invariants. The packages compute with exact integers and fractions. A program finds a wrong case and does not prove a claim, so the text proves each claim and uses the program as a check.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it. The library of the series plans a module for each chapter of this book. In the version that we use, Mathlib has the Tate cohomology of a finite group, and the cohomology of groups with Shapiro's lemma and Hilbert's Theorem 90. It also has the adele ring and the idele class group of a number field, formal group laws, quaternion algebras and the Brauer group. It has no Herbrand quotient, no normal basis theorem, no cup product on Tate groups, no class formation, no local or global class field theory, no Lubin-Tate formal group and no Chebotarev theorem.

## Reading paths

You can read the book in order. The paths below are shorter. The program of @fig:t6-chapter-graph checks that each path holds every section that its sections use. Each path also holds the opening section of each chapter that it enters, which proves nothing that a later section uses.

- The shortest path to the milestone: Sections 1.2 to 1.8, 2.2 to 2.7, 3.2 to 3.6, 4.2 to 4.5 and 5.2 to 5.6. Then Sections 6.2 to 6.8, 7.2 to 7.7 and 8.2 to 8.5. This path proves the Artin reciprocity law in the form with ideles.
- Local class field theory only: Sections 1.2 to 1.8, 2.2 to 2.7, 3.2 to 3.7, 4.2 to 4.7 and 5.2 to 5.7.
- The Hilbert class field and the primes $x^2 + ny^2$: the shortest path, then Sections 5.7, 8.6, 9.2, 9.3, 9.5 and 9.6.
- Chebotarev's theorem: the shortest path, then Sections 5.7, 8.6, 9.2, 9.3 and 10.2 to 10.7.
- Brauer groups and the theorem of Hasse and Minkowski: the shortest path, then Sections 3.7, 7.8 and 11.2 to 11.7.
- Local Tate duality: Sections 1.2 to 1.8, 2.2 to 2.7, 3.2 to 3.6, 4.2 to 4.6, 5.2 to 5.6 and 12.2 to 12.6.
- A course of two semesters. The first semester is the local theory, in Chapters 1 to 5 and the start of Chapter 12. It reads Sections 1.2 to 1.8, 2.2 to 2.7, 3.2 to 3.7 and 4.2 to 4.7. Then it reads Sections 5.2 to 5.7 and 12.2 to 12.5. The second semester is the global theory: Sections 6.2 to 6.8, 7.2 to 7.8, 8.2 to 8.7, 9.2 to 9.7 and 10.2 to 10.7.
