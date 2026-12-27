---
title: How to use this book
---

The square root has two values at each point of the plane except 0, and no continuous choice of one of them works on a loop round 0. Take two copies of the plane, cut each one along the positive real axis, and glue the upper edge of each cut to the lower edge of the other. On the surface that you get, $\sqrt{z}$ has one value at each point, and it is holomorphic. This was Riemann's idea in 1851: a function with many values is a function with one value on another surface. The curve $y^2 = x^5 - 1$ gives a surface in the same way, with two sheets over the $x$-plane that meet at the five roots of $x^5 = 1$ and at $\infty$. Chapter 2 counts its genus with the Riemann-Hurwitz formula, $2g - 2 = 2 \cdot (-2) + 6$, so $g = 2$. Chapter 3 finds two holomorphic differentials on it, $dx/y$ and $x \, dx/y$, and Chapter 4 proves that a compact surface of genus $g$ has exactly $g$ of them. The functions whose only pole is at $\infty$, of order at most 3, are the $a + bx$, and the Riemann-Roch theorem of Chapter 6 predicts this count from the genus. The method of the whole book is the same: compute a new object on a surface that you can draw, and then prove the theorem that gives it on every compact surface. @fig:g6-chapter-graph shows the ten chapters of the book in four parts and how they depend on each other.

::: figure fig:g6-chapter-graph {fig=g6-front-chapter-graph width=0.95}
The ten chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 6 are the core. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 10 uses Chapters 1 to 6 and 9. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

N5 Complex Analysis works on open sets of the plane. Many functions of N5 do not live there in a natural way: $\sqrt{z}$ and $\log z$ have many values, and the elliptic functions of N5, Chapter 13 are functions on a torus. A Riemann surface is a surface on which complex analysis works, because its charts change by holomorphic maps. On a compact Riemann surface the analysis meets the topology of G5 and the algebra of polynomials. The number of holomorphic differentials is the genus, which G5 defines by topology. The Riemann-Roch theorem, the milestone of the book, counts the meromorphic functions with given poles from the genus and the degree of the poles. Its consequence is that each compact Riemann surface is the curve of a set of polynomial equations in projective space. The Jacobian is a compact complex torus of dimension $g$ in which the surface lies. The uniformization theorem shows that each Riemann surface is a quotient of the sphere, the plane or the disc, so most surfaces carry a metric of curvature $-1$.

When you finish the book, you can:

- build a Riemann surface from charts, from a plane curve or from an algebraic function, and decide whether it is compact;
- compute the degree and the branch points of a holomorphic map, and the genus of a surface by the Riemann-Hurwitz formula;
- write a basis of the holomorphic differentials of a hyperelliptic surface or a smooth plane curve, and compute residues and periods;
- explain why a compact Riemann surface carries nonconstant meromorphic functions, through harmonic differentials and the Hodge decomposition;
- compute the divisors of functions and differentials, the spaces $L(D)$, and the map of a surface to projective space by a linear system;
- state and prove the Riemann-Roch theorem and Serre duality, and use them to find the Weierstrass points;
- compute a period matrix, build the Jacobian, and decide by Abel's theorem whether a divisor of degree 0 is the divisor of a function;
- embed a compact Riemann surface in projective space, find its function field, and compute its canonical curve;
- state the uniformization theorem, and sort the Riemann surfaces by their universal covers;
- find a fundamental domain of a Fuchsian group, and compute the genus, the elliptic points and the cusps of a modular curve.

## Who this book is for

The book is for students in the fourth year of university who have finished N5 Complex Analysis, G4 Manifolds and G5 Algebraic Topology. It is also for adults who study outside a university, with friends or in a study group. Three later books start from this one: G15 Complex Geometry, G31 Hyperbolic 3-Manifolds and T7 Modular Forms. @sec:g6-where-next at the back of the book says what each one takes from this book.

From N5 you need all thirteen chapters. The path of N5 to this book names its core, Chapters 1 to 6, and Chapters 9 to 13, with Section 8.6. This book also uses the rest of Chapters 7 and 8. Chapter 7 gives the argument principle, the local form $z \mapsto z^k$ of a holomorphic map and the open mapping theorem, for Chapters 1 and 2. Chapter 8 gives the mean value property, the maximum principle, the Poisson formula, the Dirichlet problem in the disc and Harnack's principle, for Chapters 4 and 9. Chapter 9 of N5 gives the Möbius maps and the automorphisms of the disc and the half-plane, for Chapters 1, 9 and 10. Chapter 10 gives the Riemann mapping theorem, for the proof of uniformization. Chapter 11 gives the theorem of Mittag-Leffler, for Section 6.3. Chapter 12 gives analytic continuation and the monodromy theorem, for Chapter 1, and the theta function, for Section 7.7. Chapter 13 gives the torus $\mathbb{C}/\Lambda$, the function $\wp$, the modular group and the $j$-invariant, for nearly every chapter.

From G4 you need its core path, Chapters 1 to 5 and 7 to 9 with Sections 10.1 to 10.4, and two more pieces. Chapter 6 gives the vector bundles with their transition functions, for the line bundles of Chapter 5. Section 10.7 gives the de Rham theorem, for the periods of Section 3.5 and the Hodge decomposition of Section 4.5. Section 2.4 also uses the theorem that each smooth manifold has a triangulation, which G4, Section 4.8 states. From G5 you need its path to this book: Chapters 1 to 8, Sections 9.1 to 9.5 and 10.1 to 10.3, and Chapter 11. It gives the covering spaces, the classification of the closed surfaces, and the first homology of a surface with its intersection form.

The closure of this book also holds A1 to A4, F1, F3, G1, N1, N2 and N3, and the school volumes. From N2 you need the implicit function theorem, for the plane curves of Section 1.6, and the inverse function theorem, for Section 7.6, both from N2, Chapter 8. From G1 you need the orbit space of Section 3.5, for the quotients of Section 2.7. From N3 you need the completion of a metric space of Section 3.5, for the square integrable forms of Section 4.3. From A3 you need the free abelian groups of Section 8.2, for the divisors of Chapter 5. From A4 you need the field of fractions of Section 3.5, and from A2 the degree of a field extension of Section 1.7, for the function fields of Chapter 8.

Take the test @sec:g6-are-you-ready first. It takes about 45 minutes. Each answer names the section of N5, G4 or G5 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a surface on which you can compute by hand. Then it gives the definitions, the theorems with full proofs, and more examples. A long proof, such as that of the Riemann-Roch theorem or of uniformization, starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the continuation of a root of $F(x, y) = 0$ along a path, the genus of a surface from its monodromy, and the genus of the modular curve $X_0(N)$. The programs are in the folder `examples/G6` of the source of the book, with tests that check their numbers against values that you can compute by hand.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has complex manifolds, covering maps, the upper half-plane and the modular group. It has no Riemann-Roch theorem. Many definitions and theorems of this book are tied to their names in Mathlib, and each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs are long or need the tools of later books. Examples are Radó's theorem that each Riemann surface has a countable base, Riemann's vanishing theorem and Chow's theorem on analytic sets in projective space. The text marks each of them, says where to find its proof, and checks it on examples. Most chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure: G2 Classical Geometry, G3 Curves and Surfaces, N7 Functional Analysis, A5 Galois Theory, F6 Category Theory or T4 Elliptic Curves. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Compute before you read a theorem. Five surfaces come back in every chapter, and each new object is computed on them first.

- The Riemann sphere $\mathbb{P}^1$, with the two charts $z$ and $1/z$. It has genus 0, and its meromorphic functions are the rational functions.
- The torus $\mathbb{C}/\Lambda$ of a lattice $\Lambda$. It has genus 1, its holomorphic differential is $dz$, and its functions are the elliptic functions of N5.
- The surface of $y^2 = x^5 - 1$, with two sheets over the $x$-plane. It has genus 2, its holomorphic differentials are $dx/y$ and $x \, dx/y$, and the functions with poles only at $\infty$ are the polynomials in $x$ and $y$.
- The Klein quartic $x^3 y + y^3 z + z^3 x = 0$ in the projective plane. It has genus 3, 168 automorphisms and 24 Weierstrass points, and 24 heptagons of the hyperbolic plane tile it.
- The Fermat curves $x^d + y^d = z^d$. The curve of degree $d$ has genus $(d - 1)(d - 2)/2$, so $d = 3$ gives a torus and $d = 4$ a surface of genus 3.

Each chapter computes its object on these five, from the genus in Chapter 2 to the tiling by heptagons in Chapter 10. The answers are short. On $y^2 = x^5 - 1$ the space $L(n\infty)$ has the basis of the $x^i y^j$ with $j \leq 1$ and $2i + 5j \leq n$, so $l(3\infty) = 2$, and the pole orders 1 and 3 at $\infty$ are missing. Before you read a general theorem, check it on one of the five. Then ask what the general proof must do that the example does not show. The text does the same.

Draw the sheets. Most surfaces of this book cover the sphere a few times, with ramification points where the sheets meet. Draw the branch values in the plane, the cuts between them and the sheets over the cuts. Follow a small loop round each branch value, and write down how it permutes the sheets. These permutations give the genus, the periods and the canonical homology basis.

Run the program of the chapter after you have done a small case by hand. The program of Chapter 8 finds the relation $y^2 = x^5 - 1$ again from the ten monomials $x^i y^j$ with pole order at most 10 at $\infty$, which lie in a space of dimension 9. The program of Chapter 10 finds that $X_0(N)$ has genus 0 for $N = 1$ to 10, 12, 13, 16, 18 and 25, and genus 1 for $N = 11$.

## Notation

$X$ and $Y$ are Riemann surfaces, connected by definition, and $g(X)$, or $g$, is the genus of a compact one. $\mathbb{P}^1$ is the Riemann sphere, which N5 writes $\hat{\mathbb{C}}$, and $\mathbb{P}^n$ is the complex projective space. $\mathbb{C}/\Lambda$ is the torus of a lattice $\Lambda$. $\mathbb{D}$ is the unit disc and $H$ is the upper half-plane $\operatorname{Im} z > 0$. G4 writes $\mathbb{H}^n$ for a closed half-space, which this book does not use. For a meromorphic function $f$ and a point $p$, $\operatorname{ord}_p f$ is the order of $f$ at $p$, and $e_p$ is the multiplicity of a holomorphic map at $p$. $\partial$ and $\bar\partial$ are the parts of the exterior derivative $d$ of types $(1, 0)$ and $(0, 1)$, and $\star$ is the star operator on 1-forms. $\operatorname{Res}_p \omega$ is the residue of a meromorphic differential $\omega$ at $p$. N5 writes $\operatorname{Res}(f, a)$ for the residue of a function, which is $\operatorname{Res}_a f(z) \, dz$ here.

$\operatorname{div} f$ is the divisor of a function or a differential, $\deg D$ is the degree of a divisor $D$, and $D \geq 0$ says that $D$ has no negative coefficient. $L(D)$ is the space of the meromorphic functions $f$ with $\operatorname{div} f + D \geq 0$, and $l(D)$ is its dimension. $K$ is a canonical divisor, the divisor of a meromorphic differential. $|D|$ is the complete linear system of $D$ and $\varphi_D$ is its map to projective space. $O(D)$ is the line bundle of $D$. $H^1(D)$ is the space of Laurent tails modulo the global functions of Section 6.3, and $h^1(D)$ is its dimension. $\operatorname{Jac} X$ is the Jacobian of $X$, $A$ is the Abel-Jacobi map, $\operatorname{Sym}^g X$ is the symmetric power, and $\theta(z, Z)$ is the Riemann theta function of a period matrix $Z$. In genus 1 it is the theta function of N5. $\operatorname{PSL}(2, \mathbb{R})$ is the group of the Möbius maps of $H$, $\Gamma_0(N)$ and $\Gamma(N)$ are the congruence subgroups of $\operatorname{PSL}(2, \mathbb{Z})$, $X_0(N)$ is the modular curve of $\Gamma_0(N)$, and $j$ is the $j$-invariant. A reference such as "G5, Section 11.6" points to a section of G5. A numbered statement of an earlier book is cited in the same way, with the name of the book first, as "N5, Theorem" and its number.

## The four parts

Part I, Chapters 1 and 2, is about surfaces and maps. Chapter 1 defines Riemann surfaces by charts, builds the five running surfaces, and proves that a holomorphic map has the local form $z \mapsto z^k$, so a nonconstant map of compact surfaces is onto. Chapter 2 counts the degree of such a map, proves the Riemann-Hurwitz formula and finds the genus of each running surface. It also proves the Riemann existence theorem and Hurwitz's bound $84(g - 1)$ on the automorphisms.

Part II, Chapters 3 to 6, is about forms and the Riemann-Roch theorem. Chapter 3 studies the holomorphic and meromorphic differentials, with their periods and residues. Chapter 4 proves the Hodge decomposition on a surface and finds from it that a compact surface of genus $g$ has $g$ holomorphic differentials and many meromorphic functions. Chapter 5 defines divisors, the spaces $L(D)$ and line bundles, and maps a surface to projective space by a linear system. Chapter 6 proves Serre duality and the Riemann-Roch theorem, and finds the Weierstrass points.

Part III, Chapters 7 and 8, is about Jacobians and curves. Chapter 7 builds the period matrix and the Jacobian, and proves Abel's theorem and Jacobi inversion, with the theta function. Chapter 8 embeds each compact surface in projective space by a divisor of large degree, shows that the image is a smooth algebraic curve, and matches the compact surfaces with their fields of meromorphic functions.

Part IV, Chapters 9 and 10, is about uniformization. Chapter 9 proves by Perron's method that each simply connected Riemann surface is $\mathbb{P}^1$, $\mathbb{C}$ or $\mathbb{D}$, and finds every surface as a quotient of one of them. Chapter 10 studies the Fuchsian groups through their fundamental domains, proves Poincaré's polygon theorem for compact polygons, and computes the genus of the modular curves.

## Reading paths

You can read the book in order. The paths below are shorter, and most paths after the core lead to a later book. Each path holds every section that its sections use.

- The core, for every reader: Chapters 1 to 6.
- The path to the milestone and its consequence: the core, then Chapters 7 and 8. A reader who wants only the curves can take Sections 8.1 to 8.6 after the core.
- The path to G15 Complex Geometry: Chapters 1 to 8.
- The path to G31 Hyperbolic 3-Manifolds: Chapters 1 to 5, Sections 6.1 to 6.5, and Chapters 9 and 10.
- The path to T7 Modular Forms: the core, then Chapters 9 and 10.
- A course of one semester: the core and Sections 8.1 to 8.4, with Chapter 9 as a project.
