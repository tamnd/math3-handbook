---
title: Several types of infected people
---

Malaria passes from people to mosquitoes and from mosquitoes back to people. A person never infects another person. Which number then decides whether the infection can grow, and what does it count?

## Infected compartments

Let a model have $m$ compartments of infected people, with the numbers or fractions $x = (x_1, \dots, x_m)$, and other variables $y$, such as the susceptible people. Let $(0, y^*)$ be an equilibrium without infection. Near it, the infected part solves approximately a linear system
$$ x' = (F - V) x . $$ {#eq:sirm-linear-types}
The matrix $F \ge 0$ holds the new infections: $F_{ij}$ is the rate at which the infected people of compartment $j$ cause new infections in compartment $i$. The matrix $V$ holds all other changes. The entry $V_{ii}$ is the rate at which people leave compartment $i$, by recovery, death or a move. For $i \ne j$ the number $-V_{ij}$ is usually the rate of moves from compartment $j$ to compartment $i$. In the SIR model near $s = s^*$ we have $m = 1$, $F = \beta s^*$ and $V = \gamma$.

::: definition def:sirm-next-generation (Next-generation matrix) {lean="none: the definition is a product of matrices; the reproduction number needs the spectral radius, which the handbook does not tie to Lean here"}
Let $F \ge 0$ and $V$ be real $m \times m$ matrices, let $V$ be invertible, and let $V^{-1} \ge 0$. The **next-generation matrix** of the split $(F, V)$ is $K = F V^{-1}$. Its spectral radius $R_0 = \rho(F V^{-1})$ is the basic reproduction number of the split.
:::

Here is the meaning of $K$. Let $V_{ij} \le 0$ for $i \ne j$, and let one person enter compartment $j$ while $x$ is small. Then the entry $(V^{-1})_{kj}$ is the mean time that this person spends in compartment $k$. So $K_{ij} = \sum_k F_{ik} (V^{-1})_{kj}$ is the mean number of new infections in compartment $i$ that this person causes [@vandendriessche2002]. Thus $K$ maps one generation of infections to the next one, and $R_0$ is the factor of growth per generation in the long run. Van den Driessche and Watmough took the name from Diekmann, Heesterbeek and Metz [@diekmannheesterbeekmetz1990]. Section 3.4 met the same matrix with births in the place of new infections. As there, $s(A)$ is the spectral abscissa of a matrix $A$, the largest real part of an eigenvalue. It has nothing to do with the susceptible fraction $s$.

::: theorem thm:sirm-next-generation (The threshold of the next-generation matrix) {lean="none: the proof uses the theorem of Perron and Frobenius of A2 and the linearization theorems of N4, which have no Lean form in this handbook"}
Let $F \ge 0$ and $V$ be real $m \times m$ matrices, with $V$ invertible and $V^{-1} \ge 0$. Let the matrix $A = F - V$ have entries $\ge 0$ off the diagonal, and let $A + cI$ be irreducible for some $c > 0$ with $A + cI \ge 0$. Let $R_0 = \rho(F V^{-1})$ and $\lambda = s(A)$.

1. The numbers $\lambda$ and $R_0 - 1$ are both negative, both $0$ or both positive.
2. If $R_0 < 1$, the point $0$ is a stable equilibrium of $x' = A x$, and every solution tends to $0$.
3. If $R_0 > 1$, the point $0$ is an unstable equilibrium of $x' = A x$.
4. If $R_0 = 1$, the point $0$ is stable, and every solution tends to a multiple of one vector $w > 0$. The solution from $w$ is constant, so $0$ does not attract it.
:::

::: proof
*Step 1: the vectors of Perron.* Put $B = A + cI$. It is $\ge 0$ and irreducible, so by part 1 of @thm:man-perron-frobenius the number $r = \rho(B) > 0$ is an eigenvalue of $B$ with an eigenvector $w > 0$. Each eigenvalue $\mu$ of $A$ gives the eigenvalue $c + \mu$ of $B$, so $c + \operatorname{Re} \mu \le \lvert c + \mu \rvert \le r$. The real number $r - c$ is an eigenvalue of $A$, so $\lambda = r - c$ and $A w = \lambda w$. The matrix $B^{\mathsf T}$ is irreducible too, since a path from $j$ to $i$ for $B$ is a path from $i$ to $j$ for $B^{\mathsf T}$. So there is a $v > 0$ with $v^{\mathsf T} A = \lambda v^{\mathsf T}$.

*Step 2: the sign.* Put $M = V^{-1} F \ge 0$. Then $V^{-1} A = M - I$, and $A w = \lambda w$ gives
$$ M w = w + \lambda u , \qquad u = V^{-1} w . $$
Each row of $V^{-1}$ is $\ge 0$, and no row is $0$, since $V^{-1}$ is invertible. As $w > 0$, this gives $u > 0$. Let $\varepsilon = \min_i u_i / w_i > 0$, so that $u \ge \varepsilon w$.

If $\lambda > 0$, then $M w \ge (1 + \lambda \varepsilon) w$. As $M \ge 0$ keeps inequalities, induction gives $M^t w \ge (1 + \lambda\varepsilon)^t w$. With the largest row sum $\lVert \cdot \rVert_\infty$, this gives $(1 + \lambda\varepsilon)^t \min_i w_i \le \lVert M^t \rVert_\infty \max_i w_i$. Gelfand's formula @thm:man-gelfand gives $\rho(M) \ge 1 + \lambda\varepsilon > 1$.

If $\lambda < 0$, then $M w \le (1 + \lambda\varepsilon) w$, so $w^{\mathsf T} M^{\mathsf T} \le (1 + \lambda\varepsilon) w^{\mathsf T}$. Part 1 of @lem:popm-spectral-tools for $M^{\mathsf T}$ gives $\rho(M) = \rho(M^{\mathsf T}) \le 1 + \lambda\varepsilon < 1$.

If $\lambda = 0$, then $M w = w$, so $\rho(M) \ge 1$, and part 1 of @lem:popm-spectral-tools gives $\rho(M) \le 1$.

Finally $F V^{-1} = V M V^{-1}$ is similar to $M$, so $R_0 = \rho(M)$. The three cases for $\lambda$ give the three cases for $R_0$, and part 1 follows.

*Step 3: the linear system.* By @thm:lsys-exp-solution the solutions are $x(t) = e^{tA} x_0$.

Let $R_0 < 1$. Then $\lambda < 0$, so every eigenvalue of $A$ has negative real part. @thm:lzn-attracting for $f(x) = Ax$ gives $\delta > 0$, $C \ge 1$ and $\nu > 0$ with $\lvert e^{tA} x_0 \rvert \le C e^{-\nu t} \lvert x_0 \rvert$ when $\lvert x_0 \rvert < \delta$. For a larger $x_0$, apply this to $\delta x_0 / (2 \lvert x_0 \rvert)$ and multiply by $2 \lvert x_0 \rvert / \delta$. So the bound holds for all $x_0$, and part 2 follows.

Let $R_0 > 1$. Then $\lambda > 0$, and the solution from $\eta w$ is $\eta e^{\lambda t} w$. For every $\eta > 0$ it leaves the ball of radius $1$, so $0$ is unstable.

Let $R_0 = 1$, so $\lambda = 0$ and $r = c$. By part 2 of @thm:man-perron-frobenius, $c$ is a simple root of $\det(\mu I - B) = \det((\mu - c) I - A)$, so $0$ is a simple eigenvalue of $A$. Let $\mu \ne 0$ be another eigenvalue. If $\operatorname{Re} \mu = 0$, then $\lvert c + \mu \rvert^2 = c^2 + (\operatorname{Im} \mu)^2 > c^2 = r^2$, which is false. So $\operatorname{Re} \mu < 0$. Scale $v$ so that $v^{\mathsf T} w = 1$, and let $E = \{ y : v^{\mathsf T} y = 0 \}$. Since $v^{\mathsf T} A = 0$, the matrix $A$ maps $E$ into $E$, and $\mathbb{R}^m$ is the sum of $E$ and the line through $w$. Take a basis whose first vector is $w$ and whose other vectors span $E$. In it, $A$ has the blocks $0$ and $A_E$ on the diagonal, so $\det(\mu I - A) = \mu \det(\mu I - A_E)$. As the root $0$ is simple, all eigenvalues of $A_E$ have negative real part. The argument of the case $R_0 < 1$, for $y' = A_E y$ on $E$, gives $\lvert e^{tA} y \rvert \le C e^{-\nu t} \lvert y \rvert$ for $y \in E$. Now write $x_0 = (v^{\mathsf T} x_0) w + y$ with $y \in E$. Then
$$ e^{tA} x_0 = (v^{\mathsf T} x_0) w + e^{tA} y \to (v^{\mathsf T} x_0) w , $$
and $\lvert e^{tA} x_0 \rvert \le C' \lvert x_0 \rvert$ for a constant $C'$. This gives part 4.
:::

@thm:popm-metzler of Section 3.4 gives part 1 when $V_{ij} \le 0$ for $i \ne j$. The proof here asks for less, and its vectors $w$ and $v$ give part 4. Van den Driessche and Watmough prove parts 1 to 3 without irreducibility, for $V_{ij} \le 0$ off the diagonal, with the theory of M-matrices [@vandendriessche2002, Theorem 2]. @exr:sirm-ngm-general asks for this case.

## The equilibrium of the whole model

Let the whole model be $x' = f(x, y)$ and $y' = g(x, y)$, with an equilibrium $(0, y^*)$. Without infected people there are no new infections, so $f(0, y) = 0$ for all $y$. So the derivative of $f$ in $y$ is $0$ at $(0, y^*)$, and the Jacobian matrix there has the blocks
$$ J = \begin{pmatrix} F - V & 0 \\ J_3 & J_4 \end{pmatrix} . $$
So $\det(\mu I - J) = \det(\mu I - F + V) \det(\mu I - J_4)$, and the eigenvalues of $J$ are those of $F - V$ and those of $J_4$. Let $F$ and $V$ satisfy the hypotheses of @thm:sirm-next-generation, or those of @exr:sirm-ngm-general. Let all eigenvalues of $J_4$ have negative real part: without infection, the other variables settle. If $R_0 < 1$, all eigenvalues of $J$ have negative real part, and @thm:lzn-attracting shows that $(0, y^*)$ attracts all solutions near it. If $R_0 > 1$, then $J$ has an eigenvalue with positive real part, and $(0, y^*)$ is unstable by @exr:lzn-unstable-not-stable. This is Theorem 2 of van den Driessche and Watmough [@vandendriessche2002].

In the endemic model @eq:sirm-endemic, take $x = I$ and $y = S$, with the equilibrium $(0, 1)$. Then $F = \beta$, $V = \gamma + \mu$ and $J_4 = -\mu < 0$, so $R_0 = \beta/(\gamma + \mu)$ as in Section 4.5. In the SIR model of Section 4.2 every point $(s, 0)$ is an equilibrium, and $J_4 = 0$. There the argument says nothing, and Section 4.2 decides the matter directly.

At $R_0 = 1$ the linearization decides nothing. Van den Driessche and Watmough find models where equilibria with infection exist for $R_0 < 1$ near $1$. Then a seed of infection that is not small enough can still start an epidemic [@vandendriessche2002]. So $R_0 < 1$ is a statement about small numbers of infected people only.

## A disease with a mosquito

::: example ex:sirm-ross (The model of Ross for malaria)
In 1911 Ross wrote this model for malaria, as Bacaër gives it [@bacaer2008, Chapter 14, pages 85 to 87]. A place has $N$ people, of whom $I$ are infected, and $n$ mosquitoes, of whom $i$ are infected. A mosquito bites at the rate $b$. A bite passes the infection from a mosquito to a person with probability $p'$, and from a person to a mosquito with probability $p$. People recover at the rate $a$, and mosquitoes die at the rate $m$:
$$ I' = b p' i \, \frac{N - I}{N} - a I , \qquad i' = b p (n - i) \frac{I}{N} - m i . $$
Ross took $m = (\ln 3)/10$, $a = (\ln 2)/90$ and $b = \ln(8/7)$ per day, with $p' = 1/3$ and $p = 1/4$. At $I = i = 0$ the linear system is $I' = b p' i - a I$ and $i' = (b p n/N) I - m i$. Both infected compartments can produce new infections, so the first split is
$$ F = \begin{pmatrix} 0 & b p' \\ b p n/N & 0 \end{pmatrix} , \quad V = \begin{pmatrix} a & 0 \\ 0 & m \end{pmatrix} , \quad K = \begin{pmatrix} 0 & b p'/m \\ b p n/(a N) & 0 \end{pmatrix} . $$
An infected person is infected for the mean time $1/a$ and gets $b n/N$ bites per day, so $K_{21}$ counts the mosquitoes that this person infects. In the same way $K_{12}$ counts the people that one infected mosquito infects. Then $K^2$ is the diagonal matrix with both diagonal entries equal to
$$ R_{\mathrm{R}} = \frac{b^2 p p' n}{a m N} , $$
and so $\rho(K) = \sqrt{R_{\mathrm{R}}}$. One generation of $K$ is one step from a person to a mosquito, or from a mosquito to a person.

A second split counts only the new infections of people. A mosquito then counts as a stage of the infection of the person who infected it:
$$ F_2 = \begin{pmatrix} 0 & b p' \\ 0 & 0 \end{pmatrix} , \quad V_2 = \begin{pmatrix} a & 0 \\ -b p n/N & m \end{pmatrix} , \quad K_2 = \begin{pmatrix} R_{\mathrm{R}} & b p'/m \\ 0 & 0 \end{pmatrix} . $$
Here $V_2^{-1} \ge 0$, the matrix $F_2 - V_2$ is the same as $F - V$, and $\rho(K_2) = R_{\mathrm{R}}$. This is the number of new infected people per infected person, the number of Bacaër [@bacaer2008, Chapter 14, page 88]. Bacaër notes that this reading of the threshold of Ross came after Ross. Both splits give the threshold $n^* = a m N / (b^2 p p')$, with $n^*/N = 0.569$ for the numbers of Ross:

| $n/N$ | $R_{\mathrm{R}} = \rho(K_2)$ | $\rho(K)$ |
| --- | --- | --- |
| $0.5$ | $0.878$ | $0.937$ |
| $1$ | $1.756$ | $1.325$ |
| $2$ | $3.512$ | $1.874$ |
:::

Both splits satisfy @thm:sirm-next-generation, so both give the same threshold. Above it the two numbers differ, since one generation of $K_2$ is two generations of $K$. Ross concluded that malaria must disappear when the mosquitoes are fewer than $n^*$, so it is not necessary to kill all of them [@bacaer2008, Chapter 14, page 86].

::: pitfall pit:sirm-split (The number depends on the split)
The theorem fixes the threshold $1$, not the value of $R_0$. In @ex:sirm-ross with $n/N = 2$, the two splits give $1.874$ and $3.512$. To end the malaria, the mosquitoes must fall below $n^* = N/1.756$, so $1 - 1/3.512 = 71.5$ percent of them must go. The rule $1 - 1/R_0$ of the SIR model, with the number $1.874$, gives $46.6$ percent, which is not enough. Before you use a value of $R_0$, check which infections it counts as one generation.
:::

::: check chk:sirm-next-generation
1. An SEIR model at $s = 1$ has $E' = \beta I - \kappa E$ and $I' = \kappa E - \gamma I$. Find $F$, $V$, $F V^{-1}$ and $R_0$ when only $E$ receives new infections.
2. Check the entry $1.325$ of the table in @ex:sirm-ross from $n^*/N = 0.569$.
3. Where does step 2 of the proof use $u > 0$, and not only $u \ge 0$?
:::
