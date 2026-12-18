---
title: Recurrences and differential equations
---

## Sequences as a module

Let $k$ be a field, and let $S = k^{\mathbb{N}}$ be the space of sequences $a = (a_0, a_1, a_2, \dots)$. The shift $\sigma(a) = (a_1, a_2, \dots)$ is linear, so $S$ is a $k[x]$-module with $x \cdot a = \sigma(a)$, as in @def:canf-module-of-operator. For a monic polynomial $f = x^d + c_{d-1}x^{d-1} + \dots + c_0$,
$$ (f \cdot a)_n = a_{n+d} + c_{d-1}a_{n+d-1} + \dots + c_0 a_n . $$
So the sequences that satisfy the linear recurrence $a_{n+d} = -c_{d-1}a_{n+d-1} - \dots - c_0a_n$ are the elements of the submodule
$$ S_f = \{ a \in S : f \cdot a = 0 \} . $$
A sequence in $S_f$ is fixed by its first $d$ terms, and any first $d$ terms occur, so $S_f$ is a vector space of dimension $d$ over $k$. A1 solved such recurrences with eigenvectors (@prop:eig-recurrence), and @ex:eig-repeated-root showed that a repeated root needs more. The module view finds all solutions at once. First, a lemma that splits a module killed by a product.

::: lemma lem:pidm-primary (Splitting a module killed by a product)
Let $F$ be a field, $M$ an $F[x]$-module, and $f = f_1 f_2 \cdots f_s$ with $f_1, \dots, f_s \in F[x]$ pairwise coprime. If $fM = 0$, then
$$ M = M_1 \oplus \dots \oplus M_s, \qquad M_i = \{ m \in M : f_i m = 0 \} . $$
:::

::: proof
This is the proof of @thm:minp-primary-decomposition, part 1, which uses only that $f$ kills the module. Let $q_i = f / f_i$. No irreducible polynomial divides all the $q_i$, so there are $s_i$ with $s_1q_1 + \dots + s_sq_s = 1$. Let $e_i = s_iq_i$. Each $m \in M$ is $m = \sum e_i m$, and $f_i e_i m = s_i f m = 0$, so $e_i m \in M_i$. If $m_1 + \dots + m_s = 0$ with $m_i \in M_i$, multiply by $e_j$: for $i \neq j$, $f_i$ divides $q_j$, so $e_j m_i = 0$, and $e_j m_j = m_j - \sum_{i \neq j} e_i m_j = m_j$. So $m_j = 0$, and the sum is direct.
:::

## The solutions of a linear recurrence

::: theorem thm:pidm-recurrence (Linear recurrences)
Let $k$ be a field of characteristic $0$, and let $f = (x - \lambda_1)^{m_1} \cdots (x - \lambda_s)^{m_s}$ with distinct nonzero $\lambda_i \in k$.

1. $S_f = S_{(x - \lambda_1)^{m_1}} \oplus \dots \oplus S_{(x - \lambda_s)^{m_s}}$.
2. For $\lambda \neq 0$ and $m \geq 1$, $S_{(x - \lambda)^m} = \{ (p(n)\lambda^n)_{n \geq 0} : p \in k[t], \ \deg p < m \}$, where $\deg 0 = -\infty$.
3. The sequences $(n^j \lambda_i^n)_n$ with $1 \leq i \leq s$ and $0 \leq j < m_i$ form a basis of $S_f$.
:::

::: proof
1. The factors $(x - \lambda_i)^{m_i}$ are pairwise coprime, since the $\lambda_i$ are distinct. Apply @lem:pidm-primary to $M = S_f$.

2. Since $\lambda \neq 0$, every sequence is $a_n = \lambda^n b_n$ for one sequence $b$. Let $\Delta b = (b_{n+1} - b_n)_n$ be the difference. Then
$$ ((x - \lambda) \cdot a)_n = \lambda^{n+1}b_{n+1} - \lambda^{n+1}b_n = \lambda^{n+1}(\Delta b)_n , $$
and by induction $((x - \lambda)^m \cdot a)_n = \lambda^{n+m}(\Delta^m b)_n$. So $a \in S_{(x - \lambda)^m}$ exactly when $\Delta^m b = 0$. Let $\binom{t}{j} = t(t - 1) \cdots (t - j + 1)/j!$, a polynomial of degree $j$ in $k[t]$, which needs $j! \neq 0$ in $k$. Pascal's rule gives $\Delta \binom{n}{j} = \binom{n}{j - 1}$ for $j \geq 1$, and $\Delta \binom{n}{0} = 0$. The $\binom{t}{j}$ with $j < m$ form a basis of the polynomials of degree less than $m$, so $\Delta^m$ kills $(p(n))_n$ when $\deg p < m$. Conversely, let $\Delta^m b = 0$. For $m = 1$, $b$ is constant. For $m > 1$, by induction $\Delta b = \sum_{j < m - 1} c_j \binom{n}{j}$, and
$$ b_n = b_0 + \sum_{l < n} (\Delta b)_l = b_0 + \sum_{j < m - 1} c_j \binom{n}{j + 1} , $$
by the sum $\sum_{l < n} \binom{l}{j} = \binom{n}{j + 1}$. So $b_n = p(n)$ with $\deg p < m$.

3. The polynomials $t^j$, $j < m$, form a basis of the polynomials of degree less than $m$. The map $p \mapsto (p(n)\lambda^n)_n$ is one to one: if $p(n) = 0$ for all $n \in \mathbb{N}$, then $p$ has infinitely many roots, since $0, 1, 2, \dots$ are distinct in a field of characteristic $0$, and $p = 0$. So the $(n^j\lambda^n)_n$ with $j < m$ form a basis of $S_{(x - \lambda)^m}$, and part 1 joins these bases.
:::

The theorem holds with $\lambda_i$ in an extension field when $f$ does not split over $k$; over $\mathbb{Q}$ we may take $\lambda_i \in \mathbb{C}$. If $f(0) = 0$, the factor $x^m$ adds the sequences that are $0$ after the place $m - 1$.

::: example ex:pidm-recurrence (A double root)
The recurrence $a_{n+2} = 4a_{n+1} - 4a_n$ of @ex:eig-repeated-root has $f = x^2 - 4x + 4 = (x - 2)^2$. By the theorem its solutions are $a_n = (c_0 + c_1n)2^n$. The start $a_0 = 1$, $a_1 = 4$ gives $c_0 = 1$ and $2(1 + c_1) = 4$, so $a_n = (1 + n)2^n$: $1, 4, 12, 32, 80, \dots$ The start $a_0 = 0$, $a_1 = 2$ gives $a_n = n2^n$, twice the solution $n2^{n-1}$ found there. The tests of `examples/A6/pidwork` run the recurrence and compare the terms with these formulas.
:::

::: figure fig:pidm-recurrence {fig=a6-pidm-recurrence width=0.9}
The terms of $a_{n+2} = 4a_{n+1} - 4a_n$ for $n = 0, \dots, 8$, divided by $2^n$, for the starts $(1, 4)$ and $(0, 2)$. The quotients $1 + n$ and $n$ lie on lines: in $a_n = p(n)2^n$ the polynomial $p$ has degree less than $2$, the exponent of the root $2$.
:::

The theorem matches the Jordan form. In the basis $e_j = \bigl(\binom{n}{j}\lambda^{n - j}\bigr)_n$, $j = 0, \dots, m - 1$, of $S_{(x - \lambda)^m}$, Pascal's rule gives $\sigma(e_j) = \lambda e_j + e_{j-1}$, so the shift has the matrix $J_m(\lambda)$. These are the entries of $J_m(\lambda)^n$ in @prop:jor-power.

## Linear differential equations

The same argument works for functions. Let $C^\infty$ be the space of smooth functions $\mathbb{R} \to \mathbb{C}$, a $\mathbb{C}[x]$-module with $x \cdot g = g'$, the derivative, which we write $D$.

::: proposition prop:pidm-exp-jordan (The solutions of $(D - \lambda)^m g = 0$)
For $\lambda \in \mathbb{C}$ and $m \geq 1$,
$$ \{ g \in C^\infty : (D - \lambda)^m g = 0 \} = \{ p(t)e^{\lambda t} : p \in \mathbb{C}[t], \ \deg p < m \} . $$
So for monic $f = \prod (x - \lambda_i)^{m_i}$ with distinct $\lambda_i$, the solutions of $f(D)g = 0$ have the basis $t^je^{\lambda_it}$, $0 \leq j < m_i$, and form a space of dimension $\deg f$.
:::

::: proof
Write $g = e^{\lambda t}h$. Then $(D - \lambda)g = \lambda e^{\lambda t}h + e^{\lambda t}h' - \lambda e^{\lambda t}h = e^{\lambda t}h'$, and by induction $(D - \lambda)^m g = e^{\lambda t}h^{(m)}$. So $(D - \lambda)^m g = 0$ exactly when $h^{(m)} = 0$, that is, when $h$ is a polynomial of degree less than $m$: a function on $\mathbb{R}$ with derivative $0$ is constant, applied to the real part and the imaginary part, and we integrate $m$ times. For the second claim, @lem:pidm-primary applied to the module $\{g : f(D)g = 0\}$ makes it the direct sum of the kernels of the $(D - \lambda_i)^{m_i}$, and by the first claim the kernel for $\lambda_i$ is the set of $p(t)e^{\lambda_it}$ with $\deg p < m_i$. In this kernel the $t^je^{\lambda_it}$ with $j < m_i$ are linearly independent: if $p(t)e^{\lambda_it} = 0$ for all $t$, then $p(t) = 0$ for all real $t$, since $e^{\lambda_it} \neq 0$, so $p = 0$. Together the bases of the summands give a basis of the sum.
:::

For a system $u' = Au$ with $A$ an $n \times n$ complex matrix, the module view gives the shape of the solutions before any computation. Let $u$ be a solution. Then $D^ju = A^ju$ for every $j$, so $p(D)u = p(A)u$ for every polynomial $p$. With $p = m_A$, the minimal polynomial, $m_A(D)u = 0$, so each coordinate of $u$ is killed by $m_A(D)$. If $m_A = \prod (x - \lambda_i)^{e_i}$, each coordinate of each solution is a combination of the $t^je^{\lambda_it}$ with $j < e_i$, by @prop:pidm-exp-jordan. The exponent $e_i$ is the size of the largest Jordan block for $\lambda_i$, in agreement with @thm:jor-exp-block, and @thm:linear-ode of A1, whose proof works in the same way over $\mathbb{C}$, gives the solution with a given start as $e^{tA}u(0)$.

::: check chk:pidm-recurrences
1. Solve $a_{n+2} = 6a_{n+1} - 9a_n$ with $a_0 = 1$ and $a_1 = 6$.
2. Give a basis of the solutions of $g''' - 3g'' + 3g' - g = 0$.
3. A $3 \times 3$ matrix $A$ has $m_A = (x - 1)^2$. Which functions can appear as coordinates of the solutions of $x' = Ax$?
:::
