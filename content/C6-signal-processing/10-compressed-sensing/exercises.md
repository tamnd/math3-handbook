---
title: Exercises
---

::: exercise exr:cpsr-line {level=1}
Find the solution of smallest 1-norm of the equation $x_1 + 2x_2 = 2$. Which vectors with one nonzero entry does basis pursuit recover for the matrix $(1 \ \ 2)$?
:::

::: exercise exr:cpsr-delta-one {level=1}
The columns of a matrix have the norms $1$ and $1.1$. What is $\delta_1$? By which number should one divide the matrix to make $\delta_1$ as small as possible?
:::

::: exercise exr:cpsr-supports {level=1}
How many supports of size $8$ can a vector of length $256$ have? How long does a computer need to test them all, at a million a second?
:::

::: exercise exr:cpsr-net-count {level=1}
Compute the bound $\big( 1 + \frac2\rho \big)^s$ of @lem:cpsr-net for $\rho = \frac14$ and $s = 2$. How many points does a net of equally spaced points on the unit circle need for this $\rho$?
:::

::: exercise exr:cpsr-coherence {level=2}
Prove @prop:cpsr-coherence. Show that $\delta_2 = \mu$ for unit columns.
:::

::: exercise exr:cpsr-disjoint {level=2}
Prove @lem:cpsr-disjoint. For $\mathbb{K} = \mathbb{R}$ and unit vectors $u, v$ use $4 \langle u, v \rangle = \lVert u + v \rVert^2 - \lVert u - v \rVert^2$. Then reduce the complex case to the real part of the product.
:::

::: exercise exr:cpsr-net {level=2}
Prove @lem:cpsr-net by comparing volumes. Where does the proof use that the number of points is as large as possible?
:::

::: exercise exr:cpsr-injective {level=2}
Let $2k \le N$. Show that a matrix with $\delta_{2k} < 1$ sends different $k$-sparse vectors to different data. Show also that this property holds exactly when any $2k$ columns are independent, and that then $m \ge 2k$.
:::

::: exercise exr:cpsr-prony-hand {level=2}
Run Prony's method for $k = 2$ on the data $3, 5, 9, 17$. What is the next number of the sequence?
:::

::: exercise exr:cpsr-large-constant {level=2}
Find a matrix that has the null space property of order $1$ and $\delta_2 \ge 0.9$. Why does this not contradict @thm:cpsr-exact-recovery?
:::

::: exercise exr:cpsr-quotient {level=2}
Let $A$ be a real $m \times N$ matrix. For $w$ in the range of $A$ let $\lVert w \rVert_A$ be the smallest $\lVert z \rVert_1$ with $Az = w$. Show that this is a norm on the range.
:::

::: exercise exr:cpsr-concentration {level=3}
Prove @lem:cpsr-concentration.

1. For a standard normal $g$ show that $\mathbb{E} e^{\lambda g^2} = (1 - 2\lambda)^{-1/2}$ for $\lambda < \frac12$.
2. Bound $\mathbb{P}(\lVert Ax \rVert^2 \ge 1 + t)$ with $\lambda = \frac{t}{2(1+t)}$.
3. Bound $\mathbb{P}(\lVert Ax \rVert^2 \le 1 - t)$ in the same way.
:::

::: exercise exr:cpsr-prony {level=3}
Prove @prop:cpsr-prony. Write $H_n = V D V^{\mathsf T}$, where $D$ is the diagonal matrix of the nonzero entries of $x$.
:::

::: exercise exr:cpsr-signs {level=3}
Prove the first claim of @prop:cpsr-signs. Let $Z = \sum_j x_j \varepsilon_j$ with $\lVert x \rVert = 1$ and independent random signs, and let $g$ be a standard normal variable.

1. Show that $\mathbb{E} Z^{2q} \le \mathbb{E} g^{2q}$ for $q = 0, 1, 2, \dots$ by expanding both powers, with $g$ written as $\sum_j x_j g_j$. Deduce the upper tail.
2. Use $e^{-s} \le 1 - s + \frac{s^2}{2}$ for $s \ge 0$ to show $\mathbb{E} e^{-\lambda Z^2} \le e^{-\lambda + 3\lambda^2/2}$ for $\lambda \ge 0$. Deduce the lower tail with $\lambda = \frac t3$.
:::

::: exercise exr:cpsr-stable-exact {level=3}
Let $\delta_{2k} < \sqrt2 - 1$. Deduce from @thm:cpsr-stable-recovery that every $k$-sparse $x$ is the only solution of basis pursuit for $y = Ax$, and that $A$ has the null space property of order $k$. Then prove directly that a matrix with this property satisfies $\lVert z - x \rVert_1 \le \frac{2(1 + \gamma)}{1 - \gamma} \sigma_k(x)_1$ for all $x$ and every solution $z$ of basis pursuit for $y = Ax$. Here $\gamma < 1$ is the largest quotient $\frac{\lVert h_S \rVert_1}{\lVert h_{S^c} \rVert_1}$ over nonzero $h$ in the null space and $|S| \le k$.
:::

::: exercise exr:cpsr-double {level=3}
Let $k$ be even and $2k \le N$. Show that $\delta_{2k} \le 4 \delta_k$. Cut a $2k$-sparse vector into four blocks of $\frac k2$ entries.
:::

::: exercise exr:cpsr-fourier {level=4 source=rudelsonvershynin2008}
Random rows of the Fourier matrix, as in @prop:cpsr-fourier.

1. Show that $\mathbb{E} A^* A = I$ and that all columns have norm $1$.
2. Use Hoeffding's inequality (@thm:hoeffding) for the real and imaginary parts of $\langle a_i, a_j \rangle$, and @prop:cpsr-coherence, to show that $m \ge 4 k^2 \delta^{-2} \log \frac{2N^2}{\eta}$ rows give $\delta_k \le \delta$ with probability at least $1 - \eta$.
3. Write a report of two pages on how Rudelson and Vershynin replace $k^2$ by $k$ times a power of a logarithm.
:::

::: exercise exr:cpsr-polytopes {level=4 source=donohotanner2009}
Let $C = \{x \in \mathbb{R}^N : \lVert x \rVert_1 \le 1\}$, and let $A$ be a real $m \times N$ matrix.

1. Let $x$ be $k$-sparse with $\lVert x \rVert_1 = 1$. Show that $x$ is a solution of basis pursuit for $y = Ax$ if and only if $Ax$ is a boundary point of the convex set $AC$, relative to the range of $A$.
2. How many faces with $k$ corners does $C$ have? Suppose that any $m$ columns are independent, and that a hyperplane that misses $0$ contains at most $m$ of the points $\pm a_1, \dots, \pm a_N$. Explain why the share of recovered pairs of a support and a sign pattern is a quotient of two numbers of faces.
3. Report on how Donoho and Tanner find the border for large $N$.
:::

::: exercise exr:cpsr-sharp {level=4 source=caizhang2014}
How large may $\delta_{2k}$ be?

1. Let $h = \frac{1}{\sqrt6} (2, 1, 1)$, let $P = I - hh^{\mathsf T}$, and let $A = cP$ with $c > 0$. Show that basis pursuit does not recover $e_1$ as the only solution.
2. Find the smallest and largest eigenvalue of $P_S^{\mathsf T} P_S$ over all $S$ with two elements. Choose $c$ so that $\delta_2$ is as small as possible, and show that then $\delta_2 = \frac57$.
3. Report on the matrices by which Cai and Zhang show that $\frac{1}{\sqrt2}$ is the best constant.
:::

::: exercise exr:cpsr-compute {level=2 compute=true}
Repeat the experiment of @fig:cpsr-experiment for $k = 4$, $8$ and $16$ with $N = 256$ and $200$ pairs. For each $k$ find the smallest even $m$ at which at least half of the vectors come back. Compare it with $k \log \frac{eN}{k}$.
:::

::: exercise exr:cpsr-lean {level=2 lean=true}
Let $t_1, \dots, t_4$ be distinct real numbers. Prove in Lean that the $4 \times 4$ matrix with the entries $t_i^{\,j}$, $0 \le j \le 3$, has a nonzero determinant. What does this say about a matrix with the columns $(1, t_i, t_i^2, t_i^3)$ and $2$-sparse vectors?
:::

::: lean exr:cpsr-lean
:::

## Talk about it

- Explain to a friend why a photograph can be stored in few numbers, and why it is surprising that one can also measure it with few numbers.
- Discuss with your group: a doctor asks if the picture from a short scan is correct. Which parts of your answer are theorems, and which are experience?
- Teach someone the proof of @thm:cpsr-exact-recovery with a drawing of the blocks. Why do we compare each block with the one before it?
- Project: hide a vector of length $100$ with $5$ nonzero entries in $m$ random sums, and give the sums to a partner with a program for linear programs. How small can $m$ be before your partner fails?
