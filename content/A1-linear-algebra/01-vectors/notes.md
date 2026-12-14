---
title: Notes
---

## History

Vectors came late, after calculus. In 1843 William Rowan Hamilton found the quaternions, numbers of the form $a + bi + cj + dk$, and he called the part $bi + cj + dk$ a vector. In 1844 Hermann Grassmann published a calculus of extended quantities in any number of dimensions. It had sums, multiples and a product close to our cross product, but few readers understood it for decades. In the 1880s Josiah Willard Gibbs at Yale and Oliver Heaviside in England took from the quaternions the parts that physics needed. They made the dot product and the cross product into a separate algebra of vectors in $\mathbb{R}^3$. The notation of this chapter, with bold letters, a dot and a cross, is close to theirs. [@crowe1967] tells the full history, including the long dispute between the followers of Hamilton and of Gibbs.

The Cauchy-Schwarz inequality has three names because it was found three times. Augustin-Louis Cauchy proved it for sums in his course of analysis of 1821. Viktor Bunyakovsky proved the form for integrals in 1859, and Hermann Amandus Schwarz proved that form again with a new method in 1888. The proof by a quadratic in $t$, which @exr:cs-discriminant asks for, goes back to Schwarz. [@steele2004, Chapter 1] gives this history and many other proofs. The same book proves Lagrange's identity of @prop:cross-orthogonal for $n$ entries [@steele2004, Chapter 3]; Joseph-Louis Lagrange used it in 1773 in a paper on triangular pyramids.

Heron of Alexandria, in the first century, gave the formula for the area of a triangle from its three sides that @exr:heron derives from the cross product. [@heath1921] gives his proof, which uses circles and similar triangles and no vectors.

## Where it goes

The rest of this volume builds on two ideas of this chapter. Linear combinations lead to systems of equations in Chapter 2 and to matrices in Chapter 3. There the product of a matrix and a vector is a linear combination of the columns. Span and the test "is this vector a combination of those?" lead to subspaces, bases and dimension in Chapters 4 and 5. The dot product, lengths and angles come back in Chapter 10, where they become inner products, and orthogonal projection becomes the tool of least squares in Chapter 11. The triple product is the first determinant, and Chapter 7 makes it a volume in $\mathbb{R}^n$.

Outside this volume, vectors in $\mathbb{R}^3$ carry forces, velocities and fields in physics, and the cross product gives torque and the force on a moving charge. Vectors with many entries are the main data type of statistics and machine learning, where the cosine similarity of @sec:r-n compares texts and images.

## Other books

[@strang2023, Chapter 1] starts in the same way, with linear combinations and the dot product, and puts more weight on matrices from the first page. [@hefferon2020, One.II] treats vectors in $\mathbb{R}^n$ after linear systems, and its Topics give applications with many exercises. [@axler2024, Chapter 1] defines $\mathbb{R}^n$ and $\mathbb{C}^n$ and goes at once to abstract vector spaces, without the geometry of this chapter. Read Axler after Chapter 4 of this volume.
