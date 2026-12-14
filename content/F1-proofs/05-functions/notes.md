---
title: Notes
---

## History

The word "function" comes from Gottfried Wilhelm Leibniz, who used it from 1673 for lengths connected with a curve, such as its tangents. Johann Bernoulli and Leonhard Euler turned it into a word for formulas. In his book of 1748 on analysis, Euler defined a function of a variable quantity as an analytic expression made from the variable and constants. A debate on the vibrating string then forced a wider view. The shape of a plucked string has a corner, and no single formula of the time described it. Joseph Fourier claimed in 1822 that each such shape is a sum of sines and cosines, which made the old line between "formula" and "curve" unclear.

In 1837 Peter Gustav Lejeune Dirichlet wrote the modern idea in words. For him, $y$ is a function of $x$ when to each value of $x$ in an interval there corresponds one value of $y$. It does not matter whether a formula or some other rule gives it. His example of a function equal to one value on the rational numbers and another value on the irrational numbers has no graph that you can draw. Israel Kleiner tells this story in a short survey [@kleiner1989]. In the early twentieth century, with the theory of sets, the rule became a set of pairs. The set of pairs is the definition in most books on sets today [@halmos1960, Section 8].

The words "injective", "surjective" and "bijective" are younger. They come from the group of French mathematicians who wrote under the name Nicolas Bourbaki, and they appear in Bourbaki's volume on the theory of sets around 1950. Before them, books spoke of "one-to-one" functions and of functions "onto" a set, and these words are still common. The notation $g \circ f$ for composition and $\operatorname{id}_A$ for the identity also became standard in the twentieth century.

The axiom of choice, which builds a right inverse in @exr:fun-right-inverse-choice, was stated by Ernst Zermelo in 1904. It caused a long debate, because it claims that a function exists without a rule that describes it. Kurt Gödel in 1938 and Paul Cohen in 1963 showed that the usual axioms of sets neither prove nor refute it.

## Where it goes

Functions are present in every later chapter. Chapter 6 treats relations, of which functions are a special case, and builds functions on sets of classes, where the question "is the rule well defined?" returns. Chapter 7 defines sequences by recursion and proves that a recursive rule gives exactly one function. Chapter 10 compares infinite sets by injections and bijections. It proves that $\mathbb{N}$ and $\mathbb{Q}$ have bijections between them, while $\mathbb{N}$ and $\mathbb{R}$ do not. In the volume on linear algebra, linear maps are functions that respect addition and scaling, and the questions of this chapter become questions about the kernel and the image. In analysis, continuous functions and the inverse function theorem extend @sec:inverse-functions to functions of real variables.

## Other books

Velleman's "How to Prove It" treats functions in its Chapter 5, with many exercises on images, preimages and inverses [@velleman2019]. Hammack's free "Book of Proof" covers the same material in its Chapter 12, with short sections and many drawings [@hammack2018]. Halmos's "Naive Set Theory" builds functions from the axioms of sets in a few pages, and it is the classic short account [@halmos1960]. For Lean, the Mathlib files `Mathlib/Logic/Function/Basic.lean` and `Mathlib/Data/Set/Image.lean` hold the lemmas of @sec:functions-in-lean [@mathlib2026]. Problem books of olympiad mathematics, such as the IMO Compendium [@djukic2006], contain many problems on functional equations like @exr:fun-imo-1987.
