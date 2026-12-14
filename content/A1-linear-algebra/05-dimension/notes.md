---
title: Notes
---

## History

Hermann Grassmann built the first theory of spaces of any number of dimensions in his book of 1844 [@grassmann1844]. He formed quantities from a list of units by sums and multiples, asked when a quantity can be built from others, and counted the units that a system of quantities needs. The formula of @thm:dimension-of-sum is often named after him. His readers found the book hard, and its ideas spread slowly, as the notes of Chapter 4 tell.

The exchange lemma has the name of Ernst Steinitz, who proved it in 1913 [@steinitz1913]. His subject was not linear algebra. Riemann had shown that the terms of a conditionally convergent series of real numbers can be put in an order that gives any sum. Steinitz asked the same question for series of vectors in $\mathbb{R}^n$, and he needed a lemma that replaces the vectors of a spanning list one at a time by the vectors of an independent list. The proof by a homogeneous system in @sec:exchange is the one of most modern books.

Paul Halmos wrote in 1942 a book on finite-dimensional vector spaces in the abstract style that John von Neumann used for the spaces of quantum mechanics. Its second edition of 1958 became the model for a generation of courses [@halmos1958, Sections 5 to 8]. The order of this chapter, independence, bases, dimension and coordinates, follows that model. The four subspaces of @sec:four-subspaces come from the other tradition, which starts from the matrix. Gilbert Strang calls the facts about them the fundamental theorem of linear algebra, and he drew the picture of @fig:four-subspaces in an article of 1993 [@strang1993].

The Oddtown theorem of @exr:oddtown is a classical example of the "linear algebra method" in combinatorics, where a bound on a count comes from the dimension of a space. László Babai and Péter Frankl collected many such proofs [@babai1992].

## Where it goes

Chapter 6 uses bases to write each linear map between finite-dimensional spaces as a matrix. It turns @eq:dim-column-null into the rank-nullity theorem for maps: the dimension of the space is the dimension of the kernel plus the dimension of the image. The change of basis of @sec:coordinate-vectors becomes there a relation between the matrices of one map. Chapter 10 shows that the row space and the null space are orthogonal complements, and builds bases whose vectors are orthogonal unit vectors. For each matrix $A$, Chapter 13 finds a basis of the row space and a basis of the column space that $A$ matches up. The matrix sends each vector of the first basis to a multiple of one vector of the second. This is the singular value decomposition. A2 treats spaces with no finite basis, where the existence of a basis needs the axiom of choice.

## Other books

[@axler2024, Chapter 2] proves the exchange lemma by Steinitz's method and develops dimension with no matrices at all. [@hefferon2020, Chapter Two] proves the same results with many worked examples, and has a topic on the squares of @exr:equal-sum-squares. [@strang2023, Chapter 3] puts the four subspaces at the center and computes everything from the reduced form. [@halmos1958] remains a short and clear account for a reader who likes the abstract view.
