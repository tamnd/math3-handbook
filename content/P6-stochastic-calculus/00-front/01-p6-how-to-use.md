---
title: How to use this book
---

Cut the interval $[0, 1]$ into $n$ equal pieces and follow a Brownian path $B$ along them. Add up the products $B(s)\,(B(t_{k+1}) - B(t_k))$, where $s$ is a point of the piece $[t_k, t_{k+1}]$. For a smooth function in place of $B$, the choice of $s$ would not matter, and the sums would tend to $\frac12 B(1)^2$. For the Brownian path the choice matters. With $s$ at the left end the sums tend to $\frac12 (B(1)^2 - 1)$, with $s$ in the middle to $\frac12 B(1)^2$, and with $s$ at the right end to $\frac12 (B(1)^2 + 1)$. Three rules give three answers. Which one is the integral?

The reason is in P3 and P4. The sum of the squared increments of a Brownian path over $[0, t]$ tends to $t$, and not to 0 as for a smooth function. So a term of second order in Taylor's formula stays in the limit. Itô chose the left end, because then the sums are martingales, and he built an integral and a calculus with it. The chain rule of N1 changes: for $f$ with two continuous derivatives,
$$ f(B_t) = f(B_0) + \int_0^t f'(B_s)\, dB_s + \frac12 \int_0^t f''(B_s)\, ds . $$
The last term is new. With this formula you will solve equations that have noise in them, change the probability so that a drift disappears, price an option, and control a process.

The milestone of the book is the formula of Feynman and Kac. Let $X$ be the solution of a stochastic differential equation with Lipschitz coefficients, with generator $\mathcal{L}$, let $V$ be a continuous function bounded below, and let $f$ be continuous with polynomial growth. Then every solution $u$ in $C^{1,2}$ of polynomial growth of the equation $\partial_t u = \mathcal{L}u - Vu$ with $u(0, x) = f(x)$ is given by
$$ u(t, x) = \mathbb{E}_x\left[ \exp\left( -\int_0^t V(X_s)\, ds \right) f(X_t) \right] . $$
A partial differential equation is solved by a mean over paths, and a mean over paths is computed by a partial differential equation. Kac used it to find the law of the time that a Brownian path spends above 0: the fraction of $[0, 1]$ that it spends there is at most $0.1$ with probability $0.2048$. The way to the milestone is shown in @fig:p6-chapter-graph.

::: figure fig:p6-chapter-graph {fig=p6-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1, 2, 3, 5 and 12 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses. For example, the proof of the milestone needs two sections of Chapter 5 and nothing from Chapters 4 and 6. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

Noise enters most models of things that change in time. Examples are the price of a stock, the position of a particle in a fluid, the size of a population, the error of a filter and the state of a machine that is steered. A model of this kind is a differential equation with a Brownian motion in it. Its solution has no derivative, so the calculus of N1 does not apply to it. This book gives the calculus that does apply, and it proves when such an equation has a solution and how the solution behaves.

The same calculus connects probability with partial differential equations. A mean over paths of a diffusion solves a parabolic equation. The price of an option solves the equation of Black and Scholes, and the value of a control problem solves the equation of Hamilton, Jacobi and Bellman. A program can compute such a mean by simulation where no formula is known, and the equation can tell the program what to compute.

When you finish the book, you can:

- compute the quadratic variation and the covariation of continuous semimartingales, and say when a local martingale is a martingale;
- build the Itô integral of a progressive process against a continuous semimartingale, and, when the integrator is a Brownian motion, compute its mean and variance by the isometry;
- apply Itô's formula in several variables, and solve the equations of geometric Brownian motion, the Ornstein-Uhlenbeck process and the Bessel processes;
- recognize a Brownian motion by Lévy's characterization, write a continuous local martingale as a Brownian motion run with a new clock, and bound its maximum by the inequalities of Burkholder, Davis and Gundy;
- prove that a stochastic differential equation with Lipschitz coefficients has one strong solution, and simulate it by the scheme of Euler and Maruyama with an error of order $\frac12$;
- tell strong solutions from weak ones, solve a martingale problem, and use the theorem of Yamada and Watanabe;
- change the probability measure by Girsanov's theorem, with the criteria of Novikov and Kazamaki;
- write a square-integrable functional of a Brownian path as a stochastic integral, with the integrand given by the formula of Clark and Ocone;
- compute the local time of Brownian motion, and use Tanaka's formula and the occupation times formula;
- derive the equation of Hamilton, Jacobi and Bellman for a control problem, solve the problems of Merton and of the linear quadratic regulator, and prove a verification theorem;
- price and hedge a European option in the model of Black and Scholes, and compute its Greeks and its implied volatility;
- prove the formula of Feynman and Kac, and solve a parabolic equation and a Dirichlet problem by a mean over paths;
- say which of these theorems Mathlib, the library of the proof checker Lean, has checked, and at which date.

## Who this book is for

The book is for students in the first year of a graduate program who have finished P4 Stochastic Processes and N7 Functional Analysis. It is also for adults who learn on their own. Five later volumes use it. Three of them are the planned volume P11 Stochastic PDE, the planned volume P12 Schramm-Loewner Evolution and Liouville Quantum Gravity and the planned volume C22 Mathematical Finance. The other two are the planned volume C36 Mathematics of Evolution and the planned volume N35 Mean Field Games.

You do not need N4 Ordinary Differential Equations, N9 Partial Differential Equations or any finance: the facts on equations that the proofs use are proved in this book. You need these parts of earlier books.

- From P4: Chapters 1, 5 and 9 to 13, as its reading path "To P6" says. Gaussian processes, the construction of Brownian motion, its paths, the martingales in continuous time with optional stopping and Doob's inequalities, the strong Markov property and the reflection principle are used most. Dynkin's formula in Section 12.7 of P4 is the first example of a generator.
- From P3: Chapters 2, 5, 6 and 9 to 13. The change of measure by a density, conditional expectation, martingales in discrete time and their convergence, characteristic functions, weak convergence and Brownian motion are used most.
- From N7: Chapters 1, 2, 5, 6 and 7, mostly Chapter 2 on Hilbert spaces, with the projection theorem and the theorem of Riesz and Fréchet. The other chapters give the completion of a normed space, the principle of uniform boundedness, the dual of $L^p$ and the theorem of Banach and Alaoglu.
- From N6: the π-λ theorem, the integral, the convergence theorems, the spaces $L^p$, Fubini's theorem and the theorem of Radon and Nikodym.
- From N3: Chapter 12 on functions of bounded variation and the integral of Riemann and Stieltjes, and Chapter 14 on the theorem of Weierstrass and its kernels.

The closure of this book also holds P1, N1, N2, A1, A2, D1, G1, F1 and F3, and school volumes. Take the test @sec:p6-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question about numbers that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter comes with programs in the language Go, and every chapter except 2 and 10 writes its algorithms out step by step. Examples are the scheme of Euler and Maruyama, sampling with the weights of Girsanov, the price and the Greeks of an option, and the formula of Feynman and Kac by simulation. The programs are in the folder `examples/P6` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib, at the commit fc4f59e of 2026-11-16, has Brownian motion on the line, Gaussian processes, stopping times, martingales in discrete time and their convergence, and localizing sequences. In that commit we found no stochastic integral, no quadratic variation of a process and no Itô formula, so most theorems of this book still wait for a proof in Mathlib. Outside Mathlib, Lean projects check Brownian motion [@degenneledvinkamarionpfaffelhuber2025] and parts of Itô calculus, among them the Itô integral against Brownian motion and Itô's formula for functions with bounded derivatives [@coelho2026]; on 2026-12-24 both were preprints. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. Three of them are the theorem of Stroock and Varadhan on the martingale problem, the principle of dynamic programming and the comparison principle for viscosity solutions. Two more are the theorem of Hille and Yosida and the theorem of Delbaen and Schachermayer. The text says of each of them that it is stated without proof, and it names its source. No result with a full proof rests on such a theorem. A few results do rest on one, for example the derivation of the equation of Hamilton, Jacobi and Bellman in Section 10.3. Each of these names the stated theorem in its first words.

Chapters 5, 7, 10, 11 and 12 end with a section whose title starts with "Link". It shows where the chapter meets C1 Numerical Analysis, P2 Statistics, N9 Partial Differential Equations, C4 Optimization and N12 Spectral Theory. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book, and many of them have the same shape. A process is written as a martingale plus a process of finite variation. The martingale part has mean zero, or is controlled by its bracket, and the other part is computed. Itô's formula is the tool that finds the two parts. Before you read a long proof, ask which process is the martingale, and why it is a martingale and not only a local martingale.

That last question comes back in every chapter. A local martingale that starts at 0 has mean zero along a localizing sequence of stopping times. To pass to the limit, the proof needs a bound: a bounded process, a bound on the bracket, or uniform integrability. A step that says "take means" without such a bound is often wrong, and Section 7.4 shows a positive local martingale whose mean falls.

Check each formula on a small case. Take $f(x) = x^2$ in Itô's formula, or a constant drift in Girsanov's theorem, or a constant potential in the formula of Feynman and Kac. Then compare with what P3 and P4 give. Run the programs in `examples/P6`: a formula that disagrees with a simulation by more than three standard errors probably has a mistake in it.

Five processes come back in many chapters. Test each new theorem on them.

- Brownian motion $B$ itself.
- Geometric Brownian motion $S_t = S_0 \exp(\sigma B_t + (\mu - \frac12 \sigma^2)t)$, the price of a stock.
- The Ornstein-Uhlenbeck process, $dX_t = -X_t\, dt + dB_t$, which is pulled back to 0.
- The Bessel processes $\lvert B \rvert$ for a Brownian motion $B$ in $\mathbb{R}^d$.
- The solution of Tanaka's equation $dX_t = \operatorname{sgn}(X_t)\, dB_t$, which exists in one sense and not in another.

## Notation

One filtration $(\mathcal{F}_t)$ is fixed in each chapter, and it satisfies the usual conditions of P4, Section 12.2. All processes are adapted to it, and a continuous process has continuous paths. Statements on processes hold almost surely, or up to indistinguishability, and each section says which.

A Brownian motion is $B$, and $W$ is a second one where two of them meet. A continuous local martingale is $M$ or $N$, a continuous adapted process of finite variation is $A$, and a continuous semimartingale is $X = X_0 + M + A$. The quadratic variation is $\langle M \rangle_t$ and the covariation $\langle M, N \rangle_t$. P3 writes $[B]_t$ for the limit of the sums of squares, and for a continuous local martingale the two agree. The Itô integral is $(H \cdot X)_t = \int_0^t H_s \, dX_s$, and $X \circ dY$ is the integral of Stratonovich. The space of continuous martingales bounded in $L^2$ is $\mathbb{H}^2$, and the stochastic exponential of $X$ is $\mathcal{E}(X)$.

An equation $dX_t = b(X_t)\, dt + \sigma(X_t)\, dB_t$ has the drift $b$, the diffusion coefficient $\sigma$ and the diffusion matrix $a = \sigma\sigma^\top$. In Chapters 5, 6, 10 and 12 the letter $\sigma$ is the coefficient, and stopping times are $\tau$ and $\rho$. The generator is $\mathcal{L}$, the transition semigroup is $P_t$, and $\mathbb{P}_x$ and $\mathbb{E}_x$ are the law and the mean for the start at $x$. A second probability measure is $\mathbb{Q}$. The local time at $a$ is $L^a_t$, and $\operatorname{sgn}(x)$ is $-1$ for $x \le 0$ and $1$ for $x > 0$. A function in $C^{1,2}$ has one continuous derivative in $t$ and two in $x$. The standard normal distribution function is $\Phi$ and its density is $\varphi$, as in P3.

In Chapter 11, $S_t$ is the price of a stock, $r$ the interest rate, $\mu$ the rate of return and $\sigma$ the volatility. There $\Delta$, $\Gamma$, $\nu$ and $\Theta$ are the Greeks, and $\Delta$ is never the Laplacian. A reference such as "P4, Section 12.6" points to a section of P4.

## The four parts

Part I, Chapters 1 to 4, is on stochastic integration. Chapter 1 finds the quadratic variation of a continuous local martingale and defines continuous semimartingales. Chapter 2 builds the Itô integral, first on $\mathbb{H}^2$ by an isometry and then for semimartingales by localization. Chapter 3 proves Itô's formula and its first uses: the product rule, the heat equation, the stochastic exponential and the Bessel processes. Chapter 4 proves Lévy's characterization of Brownian motion, writes a continuous local martingale as a Brownian motion with a new clock, and proves the inequalities of Burkholder, Davis and Gundy.

Part II, Chapters 5 and 6, is on stochastic differential equations. Chapter 5 proves that an equation with Lipschitz coefficients has one strong solution, which is a Markov process and depends continuously on its start, and it shows how to simulate it. Chapter 6 takes weak solutions, the martingale problem and the theorem of Yamada and Watanabe, with Tanaka's equation as the example where the two kinds of solution differ.

Part III, Chapters 7 to 9, is on change of measure and structure. Chapter 7 proves Girsanov's theorem, which removes a drift by a change of the probability. Chapter 8 proves that every square-integrable functional of a Brownian path is a stochastic integral, and it writes it as a sum of multiple integrals. Chapter 9 measures the time that a path spends near a point, with local time and Tanaka's formula.

Part IV, Chapters 10 to 12, is on control, finance and the milestone. Chapter 10 steers a diffusion and finds the best control with the equation of Hamilton, Jacobi and Bellman. Chapter 11 prices and hedges options in the model of Black and Scholes. Chapter 12 has the generators of diffusions, the backward and forward equations of Kolmogorov, and the formula of Feynman and Kac.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:p6-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there. The page Where to go next also names sections beyond these paths, and planned volumes with no path here, such as C36; read those sections after the path.

- The milestone: Sections 1.2 to 1.7, 2.2 to 2.5, 3.2 to 3.4, 5.2, 5.3 and 12.2 to 12.4.
- A course of one semester: Chapters 1, 2 and 3, and Sections 4.1 to 4.5 and 5.1 to 5.6. Then Sections 7.1 to 7.4, 8.1 to 8.3 and 12.1 to 12.4.
- The path to the planned volume C22 Mathematical Finance: Sections 1.1 to 1.7, Chapters 2 and 3, and Sections 4.1, 4.2, 4.5 and 5.1 to 5.6. Then Sections 7.1 to 7.4, 7.7, 8.1 to 8.3 and 10.1 to 10.7, and Chapter 11.
- Diffusions and equations, for the planned volume P11 Stochastic PDE and for readers of N9: Sections 1.2 to 1.7 and 2.2 to 2.6, and Chapter 3. Then Sections 4.2, 4.5 and 5.1 to 5.9, and Chapters 6 and 12.
- The path to the planned volume P12 Schramm-Loewner Evolution and Liouville Quantum Gravity: Sections 1.2 to 1.7, 2.2 to 2.5 and 3.2 to 3.6. Then Sections 4.1 to 4.5, 5.2, 6.1 to 6.3 and 6.8, and Chapter 9.
- The path to the planned volume N35 Mean Field Games: Sections 1.2 to 1.7, 2.2 to 2.6 and 3.2 to 3.5. Then Sections 4.5, 5.1 to 5.4 and 5.6, Chapter 10, and Sections 12.2 to 12.4.
