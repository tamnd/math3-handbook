---
title: What C6 recalls from earlier volumes
---

This book does not define again what N8, C3, P1, C4 and the rest of its closure have defined. This page lists the main results that it recalls, one short paragraph for each group of ideas, in the order in which the chapters first use them. Each paragraph names the labels of the earlier volumes, so you can open the definition or the theorem itself. The page ends with the four signals and the filter that run through the book. A short Python program checked their numbers.

## Used from Chapter 1 on

**The Fourier transform on the line.** For $f \in L^1(\mathbb{R})$ it is $\hat f(\xi) = \int f(x)\, e^{-2\pi i x\xi}\, dx$ (@def:ftr-fourier-transform). A move of $f$ by $h$ multiplies $\hat f(\xi)$ by $e^{-2\pi i h\xi}$, and a factor $e^{2\pi i x\eta}$ moves $\hat f$ by $\eta$ (@prop:ftr-rules). The transform of a convolution of two integrable functions is the product of their transforms (@thm:ftr-convolution). The Gaussian $e^{-\pi x^2}$ is its own transform (@thm:ftr-gaussian). If $f$ and $\hat f$ are both integrable, then $f(x) = \int \hat f(\xi)\, e^{2\pi i x\xi}\, d\xi$ for almost every $x$ (@thm:ftr-inversion). All of this holds on $\mathbb{R}^n$ too, with $x \cdot \xi$ in place of $x\xi$, and Chapters 6 to 8 use it in the plane.

**The transform in $L^2$.** The transform on the Schwartz space (@def:ftr-schwartz) has one continuous extension to $L^2(\mathbb{R})$ (@def:plch-transform-l2). It is linear and onto, and it keeps inner products, so $\|\mathcal{F}f\|_2 = \|f\|_2$ (@thm:plch-plancherel). For $f \in L^2(\mathbb{R})$ the autocorrelation at $x$ is $\int |\mathcal{F}f(\xi)|^2 e^{2\pi i x\xi}\, d\xi$ (@prop:plch-autocorrelation).

**Fourier series in $L^2$.** Every square summable sequence $(c_n)$ is the sequence of Fourier coefficients of exactly one function in $L^2(\mathbb{T})$, and the map between the two spaces keeps the norm (@thm:ltwo-riesz-fischer). So a signal $x$ of finite energy gives a function $\hat x(\omega) = \sum_n x[n]\, e^{-in\omega}$ in $L^2$ of one period. The number $x[n]$ is its Fourier coefficient of index $-n$.

**Hilbert spaces.** A bounded linear functional on a Hilbert space is the inner product with one fixed vector (@thm:hilb-riesz-frechet). An orthonormal family is a complete orthonormal system when only $0$ is orthogonal to all of it (@def:hilb-complete-system). Then each vector is the sum of its parts along the family, and the squares of its coefficients add up to the square of its norm (@thm:hilb-parseval).

**Convolution.** For integrable functions on $\mathbb{R}^n$ the convolution is $(f * g)(x) = \int f(x - y)\, g(y)\, dy$ (@def:fub-convolution). Young's inequality says that $\|f * g\|_p \le \|f\|_1\, \|g\|_p$ for $f \in L^1$, $g \in L^p$ and $1 \le p \le \infty$ (@prop:lsp-young-convolution). Chapter 1 proves the same inequality for sequences.

**Banach limits.** A Banach limit is a linear functional on the bounded sequences $x_1, x_2, \dots$ that does not change when the first term is removed. It is nonnegative on nonnegative sequences and gives $1$ on the constant $1$ (@def:hahn-banach-limit). Banach limits exist, and each of them agrees with the limit on convergent sequences (@thm:hahn-banach-limit-exists). Chapter 1 uses one to build a system that no convolution describes.

**Mean, variance and covariance.** P1 defined the expectation, for discrete variables (@def:expectation-discrete), for densities (@def:expectation-density) and in general (@def:expectation-general). It also defined the variance (@def:variance), independence (@def:independent-random-variables), and the covariance with the word uncorrelated (@def:covariance). The variance of a sum is the sum of the variances when the variables are pairwise uncorrelated (@thm:variance-of-sum). The correlation of two random variables with finite and positive variances is their covariance divided by the product of their standard deviations (@def:correlation). The correlation of two signals in Chapter 1 is another notion, and the text says each time which one it means.

**Decibels.** A power $P_1$ is $10 \log_{10}(P_1/P_2)$ decibels above a power $P_2$ (@def:lsc-decibel). A filter that multiplies the size of a tone by $g$ multiplies its power by $g^2$. So its gain is $20 \log_{10} g$ decibels.

## Used from Chapter 2 on

**The sampling theorem.** A function in $L^2(\mathbb{R})$ is band-limited to $[-\frac W2, \frac W2]$ if its transform is $0$ for almost every $\xi$ outside that interval, and the smallest such $W$ is its Nyquist rate (@def:psum-band-limited). If $f$ is also continuous, then $f(x) = \sum_n f(\frac nW) \operatorname{sinc}(Wx - n)$ for every $x$ (@thm:psum-sampling). A program adds finitely many terms of this series with a known error (@alg:psum-sampling).

**Poisson summation and folding.** Let $f$ be continuous, and let $|f(x)|$ and $|\hat f(x)|$ both be at most $C(1 + |x|)^{-1-\delta}$ for some $C, \delta > 0$ and all real $x$. Then $\sum_n f(x + n) = \sum_k \hat f(k)\, e^{2\pi i kx}$ for every $x$ (@thm:psum-poisson). Under the same hypotheses the sampling series at the rate $W$ differs from $f$ by at most $2 \int_{|\xi| > W/2} |\hat f(\xi)|\, d\xi$ (@cor:psum-aliasing).

**The trigonometric system.** The functions $e^{inx}$, $n \in \mathbb{Z}$, form a complete orthonormal system of $L^2[-\pi, \pi]$, with the inner product divided by $2\pi$ (@thm:hilb-trig-complete). Chapter 2 moves it to the frequency band and gets a basis of the band-limited functions.

**Wirtinger's inequality.** Let $g$ be continuous and piecewise $C^1$ on an interval of length $\ell$, with the value $0$ at both ends. Then $\int |g|^2 \le (\ell/\pi)^2 \int |g'|^2$ (@prop:fwrk-wirtinger-interval). The theorem for the circle asks for the mean $0$ in place of the zeros (@thm:fwrk-wirtinger). Chapter 2 uses the first form between samples at uneven times.

## Used from Chapter 3 on

**The discrete Fourier transform.** A2 defined it with the factor $1/\sqrt N$ (@def:cip-dft). In that form it is a unitary matrix (@prop:cip-dft-unitary), so it keeps the sum of the squares of the sizes. N8 puts the factor $1/|G|$ into its transform on a finite abelian group $G$, and there $\frac{1}{|G|} \sum_x |f(x)|^2 = \sum_\chi |\hat f(\chi)|^2$ (@thm:fagr-plancherel). This book writes the transform without the factor, so $\sum_k |X[k]|^2 = N \sum_n |x[n]|^2$.

**The fast transform.** For even $N$ a transform of length $N$ comes from two transforms of length $N/2$, for the terms with even and with odd index (@thm:fagr-fft, @alg:fagr-fft). For $N = 2^p$ this needs $\frac N2 \log_2 N$ butterflies, each with one complex multiplication and two complex additions (@def:tgi-butterfly, @thm:tgi-fft-count).

**Circular convolution.** The transform of the circular convolution (@def:tgi-circular-convolution) of two lists of length $N$ is the product of their transforms, entry by entry (@thm:tgi-convolution). If the lists have the lengths $L$ and $M$, and zeros extend both to a length $N \ge L + M - 1$, then the circular convolution holds the usual one (@prop:tgi-zero-padding). A linear map of the functions on a finite abelian group commutes with all translations exactly when it is a convolution, and then every character is an eigenvector (@prop:fagr-circulant).

**Aliasing in the coefficients.** Let $f(x) = \sum_k c_k e^{ikx}$ with a finite sum of the $|c_k|$. Take the $N$ samples of $f$ at the points $2\pi j/N$, and let $X[k]$ be their discrete transform. Then $\frac1N X[k] = \sum_m c_{k + mN}$ (@thm:tgi-aliasing).

**The Dirichlet kernel.** It is $D_N(t) = \sum_{n=-N}^{N} e^{int}$ (@def:fejr-dirichlet-kernel). Chapter 3 meets moved copies of such sums in the transforms of windows.

**Conjugate gradients.** The condition number of an invertible matrix is $\kappa = \|A\|_2\, \|A^{-1}\|_2$ (@def:condition-number). For a symmetric positive definite matrix with $\kappa > 1$, the error in the energy norm after $k$ steps is at most $2\sigma^k$ times the first error, with $\sigma = (\sqrt\kappa - 1)/(\sqrt\kappa + 1)$ (@alg:cgm-cg, @cor:cgm-kappa-bound). Clusters help. Suppose that each eigenvalue $\lambda$ has $|\lambda - c_i| \le \delta c_i$ for one of $m$ centers $c_i > 0$, with $0 < \delta < 1$. Then after $m$ steps the error is at most $C\delta$ times the first one, and $C$ depends on the eigenvalues and the centers (@prop:cgm-cluster). A preconditioner $M$ replaces the eigenvalues of $A$ by those of $M^{-1}A$ (@def:itm-preconditioner, @alg:pcd-pcg). If $c_1\, x^{\mathsf T}Mx \le x^{\mathsf T}Ax \le c_2\, x^{\mathsf T}Mx$ for all $x$, with $0 < c_1 \le c_2$ and $A$, $M$ symmetric positive definite, these eigenvalues lie in $[c_1, c_2]$ (@thm:pcd-equivalence).

**Rounding errors.** The unit roundoff $u$ bounds the relative error of one operation (@def:flp-unit-roundoff). A product of $n$ factors $(1 + \delta_i)^{\pm 1}$ with $|\delta_i| \le u$ and $nu < 1$ is $1 + \theta$ with $|\theta| \le nu/(1 - nu)$ (@lem:bks-gamma-rules). An algorithm is backward stable when its output is the exact answer for data with a small relative change (@def:nla-backward-stable).

**Normal and exponential laws.** If $X$ is normal with the mean $\mu$ and the variance $\sigma^2$, and $a \ne 0$, then $aX + b$ is normal with the mean $a\mu + b$ and the variance $a^2\sigma^2$ (@def:normal-law, @thm:normal-affine). The exponential law with the rate $\lambda$ has the density $\lambda e^{-\lambda x}$ for $x \ge 0$ (@def:exponential-law). Chapter 3 finds it in the spectrum of white noise with normal values.

**The Wiener algebra.** It is the set of the functions $\sum_n c_n e^{int}$ with $\sum_n |c_n| < \infty$ (N7, Section 11.1). If such a function has no zero, then $1/f$ is in the set too (@thm:gelf-wiener). Chapter 3 uses the set for Toeplitz systems.

## Used from Chapter 4 on

**The Gibbs phenomenon.** The square wave jumps from $-1$ to $1$. The largest value of its partial Fourier sums tends to $1.17898$ as the number of terms grows, and not to $1$ (@thm:fejr-gibbs). So the overshoot stays near 9 percent of the jump. Chapter 4 finds it in every filter that is cut off sharply.

**Convolution on the circle.** For integrable $f$ and $g$ on the circle let $(f * g)(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x - y)\, g(y)\, dy$. Then the Fourier coefficients of $f * g$ are the products of those of $f$ and $g$ (@def:fser-convolution, @thm:fser-convolution).

**The identity theorem.** Two holomorphic functions on a region that agree on a set with a limit point in the region are equal (@thm:cif-identity). Chapter 4 uses it to show that a causal stable filter that removes a whole band is the zero filter.

**The best polynomial.** Let $f$ be continuous on $[a, b]$, and let $p$ be a polynomial of degree at most $n$. The largest error $|f - p|$ is as small as possible exactly when $f - p$ takes its largest size with alternating signs at $n + 2$ points of the interval, and this $p$ is unique (@thm:bap-equioscillation). An error with alternating signs at $n + 2$ points gives a lower bound for every polynomial of that degree (@prop:bap-de-la-vallee-poussin). The Remez algorithm finds these points step by step (C1, Section 4.4). Chapter 4 extends all three to a union of intervals and to weights.

**Least squares.** A vector $x$ minimizes $\|Ax - b\|_2$ exactly when it solves the normal equations $A^{\mathsf T}Ax = A^{\mathsf T}b$ (@def:normal-equations, @thm:normal-equations). If the columns of $A$ are independent, there is one minimizer. C3 computes it by a QR factorization, without forming $A^{\mathsf T}A$ (@alg:qrl-lsq).

**Steps along a noisy gradient.** Stochastic gradient descent takes each step along the gradient of one term of a sum, drawn at random (@def:sgd-method). The learning filter of Chapter 4 does the same with one sample at a time.

## Used from Chapter 5 on

**Laurent series.** A function that is holomorphic on an annulus is the sum of a Laurent series there (@def:laur-laurent-series, @thm:laur-laurent), and the coefficients are unique (@prop:laur-uniqueness). A quotient of two polynomials without common zeros is a polynomial plus finitely many terms $A/(z - a)^n$, where $a$ is a zero of the denominator (@cor:laur-partial-fractions). A pole is an isolated singularity whose Laurent series has finitely many, but at least one, negative powers (@def:laur-pole). A meromorphic function on an open set has no singularities there except poles (@def:laur-meromorphic).

**Residues and zeros.** Let $f$ be holomorphic on an open set that holds a closed disc, except at finitely many points inside the disc. Its integral along the boundary circle, run through one time counterclockwise, is $2\pi i$ times the sum of the residues at these points (@thm:res-residue-theorem). Let $f$ and $g$ be holomorphic on an open set that holds the closed disc, with $|f - g| < |f|$ on the circle. Then $f$ and $g$ have the same number of zeros inside, counted with their orders (@thm:argp-rouche). Chapter 5 inverts the z-transform with the first result and proves a test of stability with the second.

**Difference equations.** C1, Section 11.4 solved linear difference equations with constant coefficients. The solutions combine powers of the roots of a polynomial, with factors that are polynomials in $n$ for multiple roots. Chapter 5 adds an input to the equation and reads the roots as poles.

## Used from Chapter 6 on

**Changing the order of integrals.** If $f$ is integrable for the product of two σ-finite measures, its integral can be computed in either order (@thm:fub-fubini). Chapter 6 uses this to invert the short-time Fourier transform.

**The Hilbert transform.** On $L^2(\mathbb{R})$ it multiplies the Fourier transform by $-i \operatorname{sgn}(\xi)$ (@def:plch-hilbert). It is unitary, and it sends real functions to real functions (@thm:plch-hilbert-unitary). Chapter 6 adds $i$ times the Hilbert transform to a real signal and reads the frequency at each instant from the sum.

**Uncertainty.** The spread $\Delta(f)$ of a function $f \ne 0$ in $L^2(\mathbb{R})$ is the standard deviation of the density $|f|^2/\|f\|^2$ (@def:uncp-spread). Heisenberg's inequality says that $\Delta(f)\, \Delta(\hat f) \ge \frac{1}{4\pi}$ (@thm:uncp-heisenberg). Equality holds exactly for the moved and modulated Gaussians (@prop:uncp-equality).

**Time and frequency at once.** The short-time Fourier transform of $f$ with the window $g$ is $V_g f(x, \xi) = \int f(t)\, \overline{g(t - x)}\, e^{-2\pi i t\xi}\, dt$ (@def:uncp-stft). For $f, g \in L^2(\mathbb{R})$ the integral of $|V_g f|^2$ over the plane is $\|f\|^2 \|g\|^2$ (@prop:uncp-stft-inversion). N8 works mostly with a Gaussian window, and Chapter 6 takes a general one.

## Used from Chapter 7 on

**Limits under the integral sign.** Fatou's lemma says that for measurable $f_n \ge 0$ the integral of $\liminf f_n$ is at most the lim inf of the integrals (@thm:mct-fatou). If $f_n \to f$ almost everywhere and one integrable function bounds all $|f_n|$, then $\int f_n \to \int f$ (@thm:mct-dominated). Chapter 7 uses both when it builds a function from a filter as the limit of a product.

**Derivatives and moments.** If $f$ and $x f$ are integrable on the line, $\hat f$ has the continuous derivative $\widehat{g}$ with $g(x) = -2\pi i x f(x)$ (@prop:ftr-derivative). An integrable function on the circle is determined almost everywhere by its Fourier coefficients (@thm:fser-uniqueness).

**The Haar system.** The Haar functions form a complete orthonormal system of $L^2[0, 1]$, and a partial sum up to a fine scale gives the means over short intervals (@prop:hilb-haar-complete). Chapter 7 moves them to the whole line.

**Hölder continuity.** A function is Hölder continuous with the exponent $\alpha \in (0, 1]$ when $|f(x) - f(y)| \le C|x - y|^\alpha$ for a constant $C$ and all $x, y$ (@def:mcont-holder). Chapter 7 proves that the wavelet coefficients of such a function decay at a rate that depends on $\alpha$, and it states a partial converse.

## Used from Chapter 8 on

**The Laplacian and heat.** The Laplacian of a $C^2$ function is the sum of its second derivatives in the directions of the axes (@def:laplacian). In the heat equation the rate of change in time is a constant times the Laplacian in space (N2, Section 15.6). Chapter 8 smooths a picture by it.

**Histogram and median.** A histogram draws the frequency of each class as a bar (@def:dph-histogram). A median of a random variable has a probability of at least $\frac12$ on each side of it, with itself counted on both sides (@def:quantile-function). Chapter 8 computes both from the gray values of a picture.

**Cosines.** The discrete cosine transform of C1 uses the points $jk\pi/n$ and halves the two end terms (@def:tgi-dct). Chapter 8 uses another type, with the points moved by half a step.

**Tikhonov regularization.** It minimizes $\|Ax - b\|_2^2 + \lambda^2 \|x\|_2^2$ with $\lambda > 0$ (@def:svdc-tikhonov). In the singular value decomposition it multiplies the $i$-th part of the solution by $\sigma_i^2/(\sigma_i^2 + \lambda^2)$, so it acts as a filter (@thm:svdc-filter). It helps when the data satisfy the discrete Picard condition (@def:svdc-picard).

**Duality.** Let $f$ on $\mathbb{R}^n$ and $g$ on $\mathbb{R}^m$ be real-valued and convex, and let $A$ be an $m \times n$ matrix. The conjugate of $f$ is $f^*(y) = \sup_x (\langle y, x\rangle - f(x))$ (@def:cvxf-conjugate). If the infimum of $f(x) + g(Ax)$ is finite, it equals the maximum of $-f^*(A^{\mathsf T}y) - g^*(-y)$ (@thm:ldual-fenchel). C4 proves strong duality under Slater's condition too (@thm:ldual-strong-duality).

**Proximal methods.** The proximal operator of $\lambda f$ sends $v$ to the minimizer of $f(x) + \frac{1}{2\lambda}\|x - v\|^2$ (@def:prox-operator). For a proper, convex and closed $f$, the vector $v$ is the sum of the values at $v$ of the proximal operators of $f$ and of $f^*$ (@prop:prox-moreau-decomposition). The proximal gradient method takes a gradient step for the smooth part and a proximal step for the other part (@def:prox-gradient-method, @alg:prox-ista). FISTA adds momentum (@def:prox-fista), and the program of C4 also starts the momentum again when the value rises (@alg:prox-fista). Let $f$ be convex and $L$-smooth, let $g$ be proper, convex and closed, and let $f + g$ have a minimizer $x^*$. Then the error in the value of FISTA without these restarts, after $k \ge 1$ steps, is at most $2L\|x_0 - x^*\|^2/(k + 1)^2$ (@thm:prox-fista-rate). The alternating direction method of multipliers splits a problem into two easier ones (@def:prox-admm, @thm:prox-admm-convergence).

**Total variation.** The total variation of a function on an interval is the supremum of the sums of its changes $|f(x_{i+1}) - f(x_i)|$ over all partitions (@def:bv-variation). Chapter 8 defines a discrete form for pictures.

## Used from Chapter 9 on

**Subgradients.** A vector $g$ is a subgradient of $f$ at $x$ if $f(y) \ge f(x) + \langle g, y - x\rangle$ for all $y$ (@def:cvxf-subgradient). A point is a minimizer of $f$ exactly when $0$ is a subgradient there (@prop:cvxf-optimality-subgradient).

**The 1-norm in optimization.** Soft thresholding at $\lambda$ moves a number toward $0$ by $\lambda$ and gives $0$ when its size is at most $\lambda$ (@def:prox-soft-thresholding). It is the proximal operator of $\lambda\|x\|_1$, entry by entry (@prop:prox-soft-thresholding). The lasso minimizes $\frac12\|Ax - b\|^2 + \lambda\|x\|_1$ (@def:prox-lasso).

**Linear programs.** A linear program minimizes a linear function under finitely many linear equations and inequalities (@def:lpsx-linear-program). For the constraints $Ax = b$, $x \ge 0$, a point of the feasible set is an extreme point exactly when the columns of $A$ at its positive entries are linearly independent (@prop:lpsx-bfs-extreme). Chapter 9 writes its search for the smallest 1-norm as a linear program.

**Bounds for random variables.** The probability of a union is at most the sum of the probabilities (@thm:union-bound). A nonnegative variable is at least $a > 0$ with probability at most $\mathbb{E}[X]/a$ (@thm:markov-inequality). A variable with a finite variance differs from its mean by $t > 0$ or more with probability at most $\operatorname{Var}(X)/t^2$ (@thm:chebyshev-inequality).

**Null spaces.** The null space of a matrix holds the $x$ with $Ax = 0$ (@def:null-space). Chapter 9 asks which sparse vectors it holds.

## Used in Chapter 10

**Exponential bounds.** The moment generating function of $X$ is $M(t) = \mathbb{E}[e^{tX}]$, for each $t$ where this is finite (@def:mgf). For independent variables the function of the sum is the product (@thm:mgf-sum-independent), because the expectation of a product of independent integrable variables is the product of the expectations (@thm:expectation-product-independent). For the normal law it is $e^{\mu t + \sigma^2t^2/2}$ (@prop:mgf-normal). Chernoff's bound is $\mathbb{P}(X \ge a) \le e^{-ta}M(t)$ for each $t \ge 0$ with $M(t) < \infty$ (@thm:chernoff-bound). For $a \le X \le b$ with the mean $0$, $M(t) \le e^{t^2(b - a)^2/8}$ (@lem:lln-hoeffding-lemma). Hoeffding's inequality bounds sums of independent bounded variables (@thm:hoeffding).

**The chi-squared law.** It is the gamma law with the parameters $\frac k2$ and $\frac12$ (@def:cl-chi-squared), and the sum of the squares of $k$ independent standard normal variables has it. Chapter 10 needs a bound for its tails.

**Nets.** An ε-net of a set is a set of points such that each point of the first set is closer than $\varepsilon$ to one of them (@def:cpt-epsilon-net). Chapter 10 checks a random matrix on a net and moves the bound to the whole sphere.

**Vandermonde matrices.** The matrix with the entries $x_i^j$ is invertible exactly when its nodes are distinct (@def:itp-vandermonde, @prop:itp-vandermonde-det). Prony's method in Section 10.7 rests on it.

## The running signals

Four small signals and one filter run through the book.

- **The tone** of 440 Hz, sampled 8000 times a second. Its samples repeat after 200 numbers, which are 11 periods. In a record of 1024 samples it lies at $440 \cdot 1024/8000 = 56.32$ steps of the discrete transform, between two of its frequencies. Chapter 3 reads it from the transform.
- **The recursive filter** $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. It keeps a constant as it is, it delays slow signals by 9 samples, and its gain at $\omega = \pi$ is $1/19$, which is $-25.575$ decibels. Chapter 1 smooths a noisy record with it.
- **The block signal** $(3, 5, 4, 8, 13, 11, 7, 5)$. Its mean is 7 and its energy, the sum of its squares, is 478. The averages of neighbors are $(4, 6, 12, 6)$, and the half differences are $(-1, -2, 1, 1)$. Chapter 7 describes it with wavelets.
- **The noisy record.** The signal has the covariance $0.9^{|k|}$ between samples that are $k$ steps apart, and white noise of variance 1 is added to it. Chapter 4 finds the best filter for it.
- **The sparse vector** of length 256 with 8 nonzero entries. There are $\binom{256}{8} = 409663695276000$ choices for their places. Chapter 10 recovers it from 64 random measurements.
