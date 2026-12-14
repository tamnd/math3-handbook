---
title: Notes
---

## History

Eigenvalues came from mechanics long before matrices. In the eighteenth century Leonhard Euler studied the axes about which a solid body turns without wobbling. Joseph-Louis Lagrange and Pierre-Simon Laplace studied the small oscillations of systems and the slow changes of the orbits of the planets. Each problem led to an equation that we now write as $\det(\lambda I - A) = 0$ for a symmetric matrix $A$. Astronomers called it the secular equation, because it decided the changes of the orbits over centuries. Lagrange and Laplace needed its roots to be real, since complex roots would make the orbits unstable, but their arguments for this had gaps [@hawkins1975].

Augustin-Louis Cauchy closed the gaps in 1829. He proved that the roots of the equation of a symmetric matrix are real, for each size $n$. The name "characteristic equation" comes from his later papers. He also showed that a change of variables makes the quadratic form of a symmetric matrix a sum of squares, which is the diagonalization of a symmetric matrix of Chapter 12. Thomas Hawkins traced how this work, written in the language of determinants and forms, became the spectral theory of matrices [@hawkins1975].

Arthur Cayley wrote about matrices as objects of their own in 1858 [@cayley1858]. In that memoir he stated that each square matrix is a root of its own characteristic polynomial, $p_A(A) = 0$. He checked it for $2 \times 2$ matrices, as in @exr:eig-cayley-hamilton, and for $3 \times 3$ matrices, and wrote that he did not think it necessary to prove it in general. William Rowan Hamilton had found a case of it for quaternions, so it is called the Cayley-Hamilton theorem. The words with "eigen", German for "own", came with the work of David Hilbert on integral equations around 1904, and English kept the half-German "eigenvalue" next to the older "characteristic root" and "latent root".

The Fibonacci numbers go back to the book Liber Abaci of 1202. The formula @eq:eig-binet is named after Jacques Binet, who published it in 1843, but Abraham de Moivre knew it more than a century earlier. The power method is old and natural. Richard von Mises and Hilda Pollaczek-Geiringer described it in 1929 among other practical methods for equations [@misespollaczek1929], and it is often called the method of von Mises. Inverse iteration followed in the 1940s. Semyon Gershgorin published his disc theorem of @exr:eig-gershgorin in 1931 [@gershgorin1931].

## Where it goes

Chapter 9 applies this chapter to three kinds of systems. A Markov matrix has the eigenvalue 1, and its eigenvector is the long-run distribution of a random process, which the power method finds for the matrix of the web. The eigenvalues of the Laplacian matrix of a graph count its pieces and measure how well it hangs together. The system of differential equations $\mathbf{u}' = A\mathbf{u}$ has the solutions $e^{\lambda t}\mathbf{v}$, and the signs of the real parts of the eigenvalues decide whether the solutions grow or die out.

Chapter 12 proves that a real symmetric matrix has real eigenvalues and a basis of perpendicular eigenvectors, which is the theorem of Cauchy. Chapter 13 uses it for the singular value decomposition, the eigenvalues of $A^{\mathsf T}A$. The second volume of linear algebra treats the Jordan form of @rem:eig-jordan, the Cayley-Hamilton theorem for every matrix, and the QR algorithm, which is how programs find all the eigenvalues of a matrix [@trefethenbau1997, Lectures 25 to 28]. In quantum mechanics the eigenvalues of an operator are the values that a measurement can give, and in the study of vibrations they are the squares of the natural frequencies.

## Other books

[@axler2024, Chapter 5] proves that each operator on a complex space has an eigenvalue without determinants, by a short argument with polynomials, and gives the conditions for diagonalization in the language of operators. [@strang2023, Chapter 6] has many examples of eigenvalues, of powers of matrices and of differential equations, close to this chapter and the next. [@hornjohnson2013, Chapter 1] collects the facts about eigenvalues, the characteristic polynomial and similarity at a higher level, with many exercises. [@trefethenbau1997, Lectures 24 to 28] explain how computers find eigenvalues, from the power method to the QR algorithm.
