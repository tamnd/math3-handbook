---
title: Exercises
---

::: exercise exr:sprs-two-entries {level=1}
Find the best approximation of $x = (5, -1, 0, 3, 2)$ with two nonzero entries and its error. Compare the error with the bound of @thm:sprs-stechkin.
:::

::: exercise exr:sprs-soft {level=1}
Apply soft thresholding at the level $1$ to $c = (3, -0.5, -2, 1.2)$. By how much does $\frac12 \lVert u - c \rVert^2 + \lVert u \rVert_1$ fall from $u = c$ to the result?
:::

::: exercise exr:sprs-three-vectors {level=1}
Three unit vectors in the plane have angles of $120$ degrees between each two of them. Find their mutual coherence and their spark. Compare the coherence with @eq:sprs-welch and the spark with part 3 of @thm:sprs-uniqueness.
:::

::: exercise exr:sprs-equality {level=2}
Let $x$ have $2k$ entries of the same size $a > 0$ and all other entries $0$. Show that @eq:sprs-stechkin is an equality for this $k$. For which other $x$ is it an equality?
:::

::: exercise exr:sprs-vandermonde {level=2}
Let $t_1, \dots, t_N$ be distinct real numbers with $N > 3$, and let $A$ be the matrix with the columns $(1, t_j, t_j^2)$. Find $\operatorname{spark}(A)$. Generalize to columns with $m$ entries.
:::

::: exercise exr:sprs-sum {level=2}
Finish the proof of @thm:sprs-uncertainty: deduce $p + q \ge \frac2\mu$ from $pq \ge \frac1{\mu^2}$. When are both inequalities equalities?
:::

::: exercise exr:sprs-two-steps {level=2}
Let $A$ have the columns $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ and $\frac13(2,1,2)$, and let $y = (2, 1, 4)$. Carry out two steps of orthogonal matching pursuit by hand. What are the residuals?
:::

::: exercise exr:sprs-lp {level=2}
Write @eq:sprs-lp in the standard form of @def:lpsx-standard-form. Show that $x = u - v$ is a solution of basis pursuit for each solution $(u, v)$, and that each solution of basis pursuit comes from one. Why is there a solution with at most $m$ nonzero entries?
:::

::: exercise exr:sprs-risk-limit {level=2}
Let $R(\theta) = \mathbb{E}(S_\lambda(\theta + w) - \theta)^2$ with a standard normal variable $w$. Show that $R(\theta) \to 1 + \lambda^2$ for $\theta \to \infty$. What does this say about the bound @eq:sprs-risk-large?
:::

::: exercise exr:sprs-symmetry {level=2}
Let $(D, X)$ be a solution of @eq:sprs-learning, with no two columns of $D$ equal or opposite, and with real entries. Show that there are at least $2^N N!$ solutions. How many are these for $N = 8$?
:::

::: exercise exr:sprs-welch {level=3}
Prove @prop:sprs-welch with the plan given there. Show that equality holds if and only if all products $|\langle a_i, a_j \rangle|$ with $i \ne j$ are equal and $AA^* = \frac Nm I$.
:::

::: exercise exr:sprs-largest-noise {level=3}
Let $w$ be a standard normal variable and $t > 0$. Show that $\mathbb{P}(w > t) \le \frac{1}{t\sqrt{2\pi}} e^{-t^2/2}$ by comparing the density with $\frac st$ times the density for $s \ge t$. Then prove @prop:sprs-largest-noise.
:::

::: exercise exr:sprs-certificate {level=3}
Prove @prop:sprs-dual-certificate. Then give an example in which $|\langle a_j, \nu \rangle| = 1$ for one $j \notin S$ and basis pursuit has more than one solution.
:::

::: exercise exr:sprs-greedy-fails {level=3}
Let $a_1 = (1, 0, 0)$, $a_2 = (0, 1, 0)$, $a_3 = \frac13(2, 2, 1)$, $a_4 = \frac13(1, -2, -2)$ and $y = a_1 + a_2$.

1. Carry out orthogonal matching pursuit until the residual is $0$. Which representation does it return?
2. Find a dual certificate for $x = (1, 1, 0, 0)$, and conclude that basis pursuit returns $x$.
:::

::: exercise exr:sprs-exact-recovery {level=4 source=tropp2004}
Let the columns of $A_S$ be independent, let $A_S^+ = (A_S^* A_S)^{-1} A_S^*$, and suppose that
$$ \max_{j \notin S} \lVert A_S^+ a_j \rVert_1 < 1 . $$

1. Show that orthogonal matching pursuit finds every $x$ with the support $S$ in $|S|$ steps.
2. Show that such an $x$ is the only solution of basis pursuit.
3. Show that the condition holds for every $S$ with $|S| < \frac12 (1 + \frac1\mu)$.
:::

::: exercise exr:sprs-donoho-elad {level=4 source=donohoelad2003}
Coherence sees only the largest product. For a dictionary with the products $g_{ij} = \langle a_i, a_j \rangle$ let $M(k)$ be the largest sum of $k$ numbers $|g_{ij}|$ with one $i$ and different $j \ne i$.

1. Suppose that $M(k) + M(k-1) < 1$. Show that every $x$ with $\lVert x \rVert_0 \le k$ is the only solution of basis pursuit for $y = Ax$.
2. Deduce @thm:sprs-basis-pursuit.
3. Donoho and Elad ask for less than $\frac12$ in each sum of $k$ sizes in one row. Show that this implies the condition of part 1.
:::

::: exercise exr:sprs-compute {level=2 compute=true}
Take the spikes and the cosines in $\mathbb{R}^{64}$. For $k = 1, \dots, 30$ make $50$ random vectors with $k$ nonzero entries, as for @fig:sprs-recovery. Print the shares that orthogonal matching pursuit and basis pursuit recover. For which $k$ does each share fall below one half? Repeat the experiment with entries of the sizes $1, \frac45, (\frac45)^2, \dots$ and compare.
:::

::: exercise exr:sprs-lean {level=2 lean=true}
Prove in Lean that $\big( \sum_{i=1}^n x_i \big)^2 \le n \sum_{i=1}^n x_i^2$ for real numbers. Where does this chapter use the inequality?
:::

## Talk about it

- Explain to a friend why a recording of a clap and a recording of a flute need different bases, and how one dictionary can serve for both.
- Discuss with your group what "nearly all random vectors are recovered" and "all vectors are recovered" mean for a user of the method. Which statement would you want for a medical image?
- Teach someone the picture of @fig:sprs-balls: why does the ball with corners give an entry $0$, and when does it not?
- Project: take a photograph in gray, compute the two-dimensional Haar coefficients, and keep the largest $1$, $5$ and $10$ percent of them. Where do you see the errors first?
