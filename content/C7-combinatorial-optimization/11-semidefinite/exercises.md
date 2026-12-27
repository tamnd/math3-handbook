---
title: Exercises
---

::: exercise exr:sdpr-two-vertices {level=1}
A graph has two vertices and one edge with a real weight $w$. Write @eq:sdpr-cut-program with the single number $s = v_1 \cdot v_2$, and solve it for $w > 0$ and for $w < 0$. Is the value the weight of a cut in both cases?
:::

::: exercise exr:sdpr-bipartite {level=1}
Let $G$ be a connected bipartite graph with weights $w > 0$ on all edges. Find the value of the program and all its optimal solutions.
:::

::: exercise exr:sdpr-right-angle {level=1}
1. A random line separates two vectors in the plane with an angle of 90 degrees. With which probability?
2. Three vectors in $\mathbb{R}^3$ are orthogonal to each other. What is the expected number of pairs that a random plane separates?
3. With which probability are all three on the same side?
:::

::: exercise exr:sdpr-three-by-three {level=1}
Which of these matrices are tables of inner products of unit vectors? If the answer is yes, give vectors in as few dimensions as possible.
$$ \begin{bmatrix} 1 & -0.6 & -0.6 \\ -0.6 & 1 & -0.6 \\ -0.6 & -0.6 & 1 \end{bmatrix} , \qquad \begin{bmatrix} 1 & 0 & 0.8 \\ 0 & 1 & 0.6 \\ 0.8 & 0.6 & 1 \end{bmatrix} , \qquad \begin{bmatrix} 1 & 0.9 & 0.9 \\ 0.9 & 1 & 0.1 \\ 0.9 & 0.1 & 1 \end{bmatrix} $$
:::

::: exercise exr:sdpr-complete {level=2}
Let $n \ge 2$, and let all weights of the complete graph $K_n$ be 1. Show that $\operatorname{sdp}(K_n) = \frac{n^2}{4}$, and compare with the largest cut. Begin with the squared length of $v_1 + \dots + v_n$.
:::

::: exercise exr:sdpr-directed {level=2}
The arcs of a digraph have weights $w \ge 0$. We look for a set $U$ of vertices for which the arcs from $U$ to $V \setminus U$ have the largest total weight.

1. Use a vector $v_0$ for "in $U$" and write a vector program. What does an arc from $i$ to $j$ count?
2. Find the optimum and the value of the program for the directed cycle with three vertices.
3. For an arc from $i$ to $j$ let $v_0 \cdot v_i = \frac12$ and $v_0 \cdot v_j = v_i \cdot v_j = -\frac12$. Show that such vectors exist. Compare what the program counts with the probability that the random plane puts $i$ into $U$ and $j$ not. What does this say about the proof of @thm:sdpr-max-2sat for this problem?
:::

::: exercise exr:sdpr-triangles {level=2}
Let $x_{ij} = v_i \cdot v_j$. Add to @eq:sdpr-cut-program for all three different vertices $i, j, k$ the *triangle inequalities*
$$ x_{ij} + x_{jk} + x_{ik} \ge -1 , \qquad x_{ij} - x_{jk} - x_{ik} \ge -1 . $$

1. Show that signs satisfy them, so the program is still a relaxation.
2. Show that for the cycle with five vertices the value is now 4.
3. Does the vector solution with angles of 144 degrees satisfy them?
:::

::: exercise exr:sdpr-half {level=2}
Let $w \ge 0$, let $W$ be the total weight, and let $n \ge 2$.

1. Round $n$ orthogonal unit vectors by a random plane. Conclude that some cut has at least the weight $\frac12 W$.
2. Use $n$ unit vectors with the inner products $-\frac{1}{n-1}$ to show $\operatorname{opt} \ge \bigl( \frac12 + \frac{1}{\pi (n-1)} \bigr) W$. Why do such vectors exist?
:::

::: exercise exr:sdpr-corners {level=2}
Let $K$ be the body of @fig:sdpr-elliptope. Its corners are its [[extreme-point|extreme points]] (@def:cvxs-extreme-point). Show:

1. the four matrices of the splits are corners;
2. a matrix of rank 2 in $K$ with no entry 1 or $-1$ outside the diagonal is a corner;
3. there are no other corners.
:::

::: exercise exr:sdpr-near-bipartite {level=2}
Let $w \ge 0$ with the total weight $W > 0$, and suppose that $\operatorname{sdp}(G, w) = (1 - x) W$ with a small $x \ge 0$.

1. Show that the random plane leaves an edge with the angle $\theta$ together with a probability of at most $\sqrt{q}$, where $q = \frac12 (1 + \cos\theta)$ is what the program loses on this edge.
2. Show that the expected weight of the cut is at least $(1 - \sqrt x) W$.
3. Compare the loss of the program and the loss of the largest cut for long odd cycles. Is the square root needed?
:::

::: exercise exr:sdpr-dimension {level=2}
1. Show that a graph has a vector coloring with three colors in $\mathbb{R}^1$ exactly if it is bipartite.
2. Show that it has one in $\mathbb{R}^2$ exactly if it has a coloring with three colors.
3. Find the smallest dimension for the triangle, for the graph of Petersen and for the graph of Grötzsch.
:::

::: exercise exr:sdpr-exactly-two {level=2}
All clauses of a formula have exactly two literals, and the weights $w \ge 0$ have the sum $W$.

1. Which expected weight does a fair coin give? Describe an algorithm without a coin that always reaches it.
2. Give a formula for which no truth values do better.
3. The coin has the ratio $\frac34$, and @thm:sdpr-max-2sat has $0.878$. For which formulas is the coin's guarantee larger, if the program has the value $Z$?
:::

::: exercise exr:sdpr-derandomize {level=3 source=mahajanramesh1999}
This exercise replaces the random plane by a computation. Let $w \ge 0$ with $W > 0$, let $v_1, \dots, v_n \in \mathbb{R}^r$ be an optimal solution of @eq:sdpr-cut-program, and let $0 < \delta < 1$ be fixed. Count operations with real numbers. Let $k = \lceil 18 / \delta^2 \rceil$, and let $p$ be the smallest odd prime number with $p \ge kr$.

1. For $a, b, c, d \in \{0, \dots, p-1\}$ put $h(x) = a + bx + cx^2 + dx^3$ modulo $p$ and $\sigma(x) = \kappa \, \bigl( h(x) - \frac{p-1}{2} \bigr)$ with $\kappa = \sqrt{12 / (p^2 - 1)}$. If $a, b, c, d$ are random, show that $\sigma(x)$ for four different $x \in \{0, \dots, p-1\}$ are independent, and that $\mathbb{E}[\sigma] = 0$, $\mathbb{E}[\sigma^2] = 1$, $\mathbb{E}[\sigma^4] \le 3$.
2. Write $kr$ different values $\sigma(x)$ into a $k \times r$ matrix $S$, and let $u_i = \frac{1}{\sqrt k} S v_i \in \mathbb{R}^k$. Show $\mathbb{E} \bigl[ (u_i \cdot u_j - v_i \cdot v_j)^2 \bigr] \le \frac2k$, also for $i = j$.
3. Let $\hat u_i$ be the unit vector in the direction of $u_i$, and any unit vector if $u_i = 0$. Show that for some choice of $a, b, c, d$ the vectors $\hat u_i$ have at least the value $(1 - \delta) \operatorname{sdp}(G, w)$.
4. Show that the planes through 0 in $\mathbb{R}^k$ that contain none of the vectors $\hat u_i$ split them in at most $2n^{k-1}$ ways, and that all these ways can be found in polynomial time for fixed $k$.
5. Conclude: for fixed $\delta$ a polynomial algorithm without randomness finds from $v_1, \dots, v_n$ a cut with at least the weight $(1 - \delta) \, \alpha_{\mathrm{GW}} \operatorname{sdp}(G, w)$.
:::

::: exercise exr:sdpr-clusters {level=3 source=charikarguruswamiwirth2005}
Photos of people are given. For each two photos $i$ and $j$ there are numbers $p_{ij} \ge 0$ for "the same person" and $m_{ij} \ge 0$ for "different people". We put the photos into groups, as many groups as we like. We gain $p_{ij}$ if $i$ and $j$ are in one group, and $m_{ij}$ if they are not.

1. Show that this program is a relaxation: maximize $\sum_{i < j} \bigl( p_{ij} \, v_i \cdot v_j + m_{ij} (1 - v_i \cdot v_j) \bigr)$ for unit vectors with $v_i \cdot v_j \ge 0$.
2. Round with two independent random planes, which make at most four groups. With which probability are $i$ and $j$ in one group?
3. Show that the expected gain is at least $\frac34$ of the value of the program. With $s = \theta / \pi$ you need two inequalities on $[0, \frac12]$. One function is convex, the other one is concave.
:::

::: exercise exr:sdpr-clebsch {level=3}
The vertices of the graph of Clebsch with degree 5 are the 16 words of four bits. Two words are joined if they differ in exactly one place or in all four places.

1. For a word $a$ let $z_a$ be the vector with the entry $(-1)^{a_1 x_1 + \dots + a_4 x_4}$ at the word $x$. Show that the 16 vectors $z_a$ are eigenvectors of the Laplacian, and find all eigenvalues.
2. Find the value of the program and the largest cut.
3. The solution $X = \frac nk P$ in the proof of @prop:sdpr-eigenvalue-bound has the inner product $-\frac35$ for each edge. What does a random plane give for it? Compare with part 2.
:::

::: exercise exr:sdpr-two-over-pi {level=4 source=alonnaor2006}
This exercise shows that the ratio $\frac2\pi$ of @thm:sdpr-nesterov is best possible for random hyperplane rounding. Let $d \ge 2$ and $N = 2^d$. Let $v_1, \dots, v_N$ be the $N$ vectors with the entries $\pm \frac{1}{\sqrt d}$ in $\mathbb{R}^d$, and let $A$ be the $N \times N$ matrix with $a_{ij} = \frac{1}{N^2} \, v_i \cdot v_j$.

1. Show $A \succeq 0$ and $\sum_i v_i v_i^{\mathsf T} = \frac Nd I$.
2. For unit vectors $u_1, \dots, u_N$ put $M = \frac1N \sum_i u_i v_i^{\mathsf T}$. Show that $\sum_{i,j} a_{ij} \, u_i \cdot u_j = \sum_{k,l} M_{kl}^2$. Then write this number as $\frac1N \sum_i u_i \cdot M v_i$, and show that it is at most $\frac1d$. Conclude that $u_i = v_i$ is an optimal solution.
3. Let $T = v_i \cdot v_j$ for a fixed $i$ and a random $j$. Show $\mathbb{E}[T^2] = \frac1d$ and $\mathbb{E}[T^4] \le \frac{3}{d^2}$.
4. Show $t \arcsin t \le t^2 + (\frac\pi2 - 1) t^4$ for $-1 \le t \le 1$.
5. Show that random hyperplane rounding of $v_1, \dots, v_N$ gives an expected value of at most $\frac2\pi \bigl( 1 + \frac2d \bigr) \frac1d$. What follows for the ratio?
6. Find signs with the value $\frac1d$. What do they say about the program and about the rounding?
:::

::: exercise exr:sdpr-cubic {level=2 compute=true}
Make random graphs with 10, 20 and 50 vertices of degree 3, ten graphs for each size. Solve the program with row steps, compute a certificate, and cut with 100 random planes. How large is the best cut divided by the bound? Compare the mean over single planes with $\alpha_{\mathrm{GW}}$.
:::

::: exercise exr:sdpr-lean-gram {level=2 lean=true}
Let $v_1, \dots, v_n$ be vectors in the Euclidean space $\mathbb{R}^d$. Prove in Lean that the matrix with the entries $v_i \cdot v_j$ is positive semidefinite, from the fact that its quadratic form is a squared length. Then find the statement in Mathlib.
:::

## Talk about it

- *Teach it.* Draw five arrows with angles of 144 degrees on paper, and let a friend put a ruler through the center in any direction. Count the separated neighbors together. Why is it always four?
- A company says that its cut is "97 percent optimal". Which two numbers would you ask for, and how can you check them without its program?
- The random plane does not know the graph. Where did the information about the graph go?
- Project: Ask ten friends which two of them should not sit at one table, with weights from 1 to 5. Find a good split with the program of this chapter and a bound that proves how good it is.
