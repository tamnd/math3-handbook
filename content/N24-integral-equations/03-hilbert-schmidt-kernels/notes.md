---
title: Notes
---

## History

Erhard Schmidt was a student of Hilbert. In a paper of 1907 he found the expansion of @sec:hske-expansion for kernels that need not be symmetric, and he proved that its first terms are the best approximation [@schmidt1907]. Carl Eckart and Gale Young found the theorem again for matrices in 1936 [@eckart1936]. For this reason it often has only their names. We take this and the next facts from the survey in [@stewart1993]. In 1909 Émile Picard combined Schmidt's expansion with a theorem of Frigyes Riesz from 1907 [@riesz1907a], and he found the criterion of @sec:hske-picard. In his paper of 1910 he speaks of singular values, but for symmetric kernels [@picard1910]. Frank Smithies used the words in the present sense in the 1930s [@smithies1938].

Issai Schur proved the inequality $\sum |\mu_j|^2 \le \sum s_j^2$ in 1909 [@schur1909]. Hermann Weyl's note has the products and the sums [@weyl1949]. Bounds for the products of the eigenvalues of a matrix were known before. Weyl's step was to go from the products to the sums of powers with a convex function. By [@dymkatsnelson2007], S.-H. Chang had proved before that $\sum s_j^p < \infty$ implies $\sum |\mu_j|^p < \infty$, with a longer proof and without the inequality. This led Weyl to look for the inequality. George Pólya added a remark on the step with the convex function a year later [@polya1950]. Einar Hille and Jacob Tamarkin had studied before how the eigenvalues of a kernel depend on its smoothness [@hilletamarkin1931].

Oskar Perron proved in 1907 that a matrix with positive entries has a positive eigenvalue that is larger than the modulus of each other one [@perron1907]. Robert Jentzsch took this to integral equations in 1912 [@jentzsch1912], and in the same year Georg Frobenius treated matrices with zeros [@frobenius1912]. Mark Krein and Mark Rutman replaced the positive functions by a cone in a Banach space in 1948 [@kreinrutman1948].

Jacques Hadamard asked for problems whose solution exists, is unique and depends continuously on the data [@hadamard1902; @hadamard1923]. By @thm:hske-picard an equation of the first kind with a compact operator of infinite rank never has all three properties. Andrei Tikhonov proposed the method of @sec:hske-tikhonov for integral equations in 1963 [@tikhonov1963].

## Where it goes

Chapter 4 finds the size of the singular values for Abel's operator, with @lem:hske-approximation-numbers as the tool. They fall only like a power of $\frac1n$ with a small exponent, so Abel's equation reacts less to errors than the equations of @sec:hske-picard with smooth kernels. Chapter 12 studies the error of quadrature rules. There a smooth kernel gives fast convergence for the same reason as in @sec:hske-smooth and @sec:hske-analytic.

The theory of @sec:hske-picard and @sec:hske-tikhonov continues in the planned volume Inverse Problems, with other methods and with rules that choose $\alpha$ from the data. The sums $\sum s_n^p$ lead to the Schatten classes of N12. The Link section of this chapter makes the connection.

## Other books

[@kress2014, Chapters 15 and 16] has equations of the first kind and Tikhonov's method, with many other methods. [@engl1996, Chapters 2 and 5] treats equations in Hilbert spaces and the rates of @sec:hske-tikhonov in more detail. [@gohbergkrein1969, Chapter 2] and [@simon2005, Chapter 1] study the singular values of compact operators and inequalities as in @sec:hske-weyl. [@hansen1990] is a short paper on Picard's criterion for matrices.

In Mathlib [@mathlib2026], a compact operator is `IsCompactOperator`, the adjoint is `ContinuousLinearMap.adjoint`, and `exists_hilbertBasis` gives a complete orthonormal system. The eigenspaces of a compact self-adjoint operator span a dense subspace by `ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot`. The singular values are `LinearMap.singularValues`, for linear maps between spaces of finite dimension and with numbers that start at 0. Mathlib has no Schmidt expansion of a compact operator, no Hilbert-Schmidt operators and no approximation numbers. It also has no inequality of Weyl, no criterion of Picard and no theorem of Jentzsch. For matrices there is a definition of primitive matrices, `Matrix.IsPrimitive`, but no theorem of Perron.
