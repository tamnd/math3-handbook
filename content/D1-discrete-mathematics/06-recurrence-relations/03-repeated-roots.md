---
title: Repeated roots
---

The rule $a_n = 4a_{n-1} - 4a_{n-2}$ has the characteristic polynomial $x^2 - 4x + 4 = (x - 2)^2$, with the single root 2. The sequence $2^n$ solves the rule, and so do its multiples $b 2^n$. But they cannot fit all start values: $b 2^n$ has $a_1 = 2a_0$. We need a second solution. Try $a_n = n 2^n$:
$$ n 2^n - 4(n-1) 2^{n-1} + 4(n-2) 2^{n-2} = 2^n \bigl( n - 2(n - 1) + (n - 2) \bigr) = 0 . $$
So $n 2^n$ is a solution too, and so is $(b_1 + b_2 n) 2^n$. With $a_0 = b_1$ and $a_1 = 2b_1 + 2b_2$, these solutions fit any start values. This section shows that the same holds for every repeated root.

## The theorem

Recall from school algebra that a root $r$ of a polynomial $p$ has multiplicity $m$ when $p(x) = (x - r)^m q(x)$ with $q(r) \ne 0$. A polynomial of degree $k$ with complex coefficients splits into factors $x - r$, so it has the form
$$ p(x) = (x - r_1)^{m_1} (x - r_2)^{m_2} \cdots (x - r_s)^{m_s} , $$
with distinct roots $r_1, \dots, r_s$ and multiplicities $m_1 + \dots + m_s = k$. In the next theorem a "polynomial of degree less than $m$" can be the zero polynomial.

::: theorem thm:repeated-roots-solution (Repeated roots)
Take a homogeneous linear recurrence whose characteristic polynomial has the distinct roots $r_1, \dots, r_s$ with multiplicities $m_1, \dots, m_s$. A sequence $(a_n)$ is a solution if and only if there are polynomials $q_1, \dots, q_s$, with $q_j$ of degree less than $m_j$, such that
$$ a_n = q_1(n) r_1^n + q_2(n) r_2^n + \dots + q_s(n) r_s^n \qquad \text{for each } n \ge 0 . $$
:::

::: lean thm:repeated-roots-solution
:::

When all the roots are simple, each $q_j$ is a constant, and the theorem becomes @thm:distinct-roots-solution. For the rule $a_n = 4a_{n-1} - 4a_{n-2}$ it gives the solutions $(b_1 + b_2 n) 2^n$ that we found by hand. The $q_j$ have $m_1 + \dots + m_s = k$ coefficients in all, one for each start value.

::: example ex:rec-double-root (A double root)
Solve $a_n = 6a_{n-1} - 9a_{n-2}$ with $a_0 = 2$ and $a_1 = 3$. The characteristic polynomial is $x^2 - 6x + 9 = (x - 3)^2$. So $a_n = (b_1 + b_2 n) 3^n$, and the start values give $b_1 = 2$ and $3(b_1 + b_2) = 3$, so $b_2 = -1$ and $a_n = (2 - n) 3^n$. Check: the rule gives $a_2 = 18 - 18 = 0$, and so does the formula.
:::

::: example ex:rec-polynomial-solutions (The root 1 three times)
The rule $a_n = 3a_{n-1} - 3a_{n-2} + a_{n-3}$ has the characteristic polynomial $x^3 - 3x^2 + 3x - 1 = (x - 1)^3$. Since $1^n = 1$, its solutions are exactly the polynomials $q(n)$ of degree at most 2. Suppose that a sequence obeys this rule and its first three terms are 1, 3 and 6. Then it is the sequence of triangular numbers $\binom{n+2}{2}$, since these obey the rule and have the same first terms.
:::

@fig:rec-growth compares solutions with simple and repeated roots. A root $r > 1$ gives exponential growth, and the larger root wins. A repeated root 1 gives a polynomial, which grows more slowly than any power $r^n$ with $r > 1$.

::: figure fig:rec-growth {fig=d1-recurrence-growth width=0.85}
Four solutions of linear recurrences on a scale of powers of 2: $2^n$ (root 2), $F_{n+1}$ (roots $\phi$ and $\psi$), $(n + 1)^2$ (root 1 three times) and $n + 1$ (root 1 twice). A geometric sequence $r^n$ is a straight line of slope $\log_2 r$ on this scale, and a polynomial bends down.
:::

## The proof

The proof works one root at a time. For a number $r$ and a sequence $a = (a_n)$, write $\Delta_r a$ for the sequence with the terms
$$ (\Delta_r a)_n = a_{n+1} - r a_n . $$
For a polynomial $p(x) = e_0 + e_1 x + \dots + e_k x^k$, write $L_p a$ for the sequence with the terms
$$ (L_p a)_n = e_0 a_n + e_1 a_{n+1} + \dots + e_k a_{n+k} , $$
and say that $a$ obeys $p$ when $L_p a$ is the zero sequence. A sequence solves the homogeneous recurrence with characteristic polynomial $p$ exactly when it obeys $p$: this is the rule @eq:rec-linear for $n + k$ in place of $n$. Both $\Delta_r$ and $L_p$ respect sums and multiples of sequences.

::: lemma lem:rec-peel (Peeling off a root)
Let $p(x) = (x - r) p_1(x)$. For each sequence $a$,
$$ L_p a = L_{p_1} (\Delta_r a) = \Delta_r (L_{p_1} a) . $$
In particular, $a$ obeys $p$ if and only if $\Delta_r a$ obeys $p_1$.
:::

::: proof
Write $p_1(x) = g_0 + g_1 x + \dots + g_{k-1} x^{k-1}$. Then
$$ p(x) = \sum_{i=0}^{k-1} g_i x^{i+1} - r \sum_{i=0}^{k-1} g_i x^i , $$
so the term $n$ of $L_p a$ is $\sum_i g_i a_{n+i+1} - r \sum_i g_i a_{n+i}$. This is $\sum_i g_i (\Delta_r a)_{n+i}$, the term $n$ of $L_{p_1} (\Delta_r a)$. It is also $(L_{p_1} a)_{n+1} - r (L_{p_1} a)_n$, the term $n$ of $\Delta_r (L_{p_1} a)$.
:::

::: lean lem:rec-peel
:::

Next we see what $\Delta_r$ does to a sequence $q(n) s^n$, with a polynomial $q$ and a number $s \ne 0$. By the definition,
$$ \Delta_r \bigl( q(n) s^n \bigr) = \bigl( s \, q(n+1) - r \, q(n) \bigr) s^n . $$ {#eq:rec-delta}

::: lemma lem:rec-step (One step)
Let $r, s \ne 0$, and let $Q$ be a polynomial of degree $d$.

1. If $s \ne r$, then $\Delta_r$ maps each $q(n) s^n$ with $\deg q = d$ to some $Q'(n) s^n$ with $\deg Q' = d$. Each $Q(n) s^n$ is $\Delta_r$ of some $q(n) s^n$ with $\deg q = d$.
2. If $s = r$, then $\Delta_r$ maps each $q(n) r^n$ with $\deg q = d$ to some $Q'(n) r^n$ with $\deg Q' < d$. Each $Q(n) r^n$ is $\Delta_r$ of some $q(n) r^n$ with $\deg q = d + 1$.
:::

::: proof
Let $q$ have the leading term $c n^d$. By @eq:rec-delta, $\Delta_r (q(n) s^n) = Q'(n) s^n$ with $Q'(n) = s q(n+1) - r q(n)$. The leading term of $q(n+1)$ is also $c n^d$, by the binomial theorem.

1. If $s \ne r$, the leading term of $Q'$ is $(s - r) c n^d \ne 0$, so $\deg Q' = d$. For the second claim we use strong induction on $d$. Let $Q$ have the leading term $e n^d$, and put $q_0(n) = \frac{e}{s - r} n^d$. Then $\Delta_r (q_0(n) s^n) = Q_0(n) s^n$, where $Q_0$ has the same leading term as $Q$. So $Q - Q_0$ has degree less than $d$, or is zero. By the induction hypothesis $(Q - Q_0)(n) s^n$ is $\Delta_r$ of some $q_1(n) s^n$ with $\deg q_1 < d$, and $q = q_0 + q_1$ works, since $\Delta_r$ respects sums.
2. If $s = r$, then $Q'(n) = r \bigl( q(n+1) - q(n) \bigr)$, and the terms $c n^d$ cancel. So $\deg Q' < d$. For the second claim, $(n+1)^{d+1} - n^{d+1}$ has the leading term $(d + 1) n^d$. So $q_0(n) = \frac{e}{(d+1) r} n^{d+1}$ gives a $Q_0$ with the leading term $e n^d$, and the induction goes as in part 1.
:::

::: lean lem:rec-step
:::

::: proof (Proof of the theorem on repeated roots)
We use induction on the order $k$. For $k = 1$ the rule is $a_{n+1} = r_1 a_n$, its solutions are the sequences $a_0 r_1^n$, and the theorem holds. Let $k \ge 2$ and write $p(x) = (x - r) p_1(x)$, where $r = r_s$. The polynomial $p_1$ has the same roots and multiplicities as $p$, except that $r$ has multiplicity $m_s - 1$, and it drops out when $m_s = 1$. The theorem holds for $p_1$ by the induction hypothesis.

Let $a_n = \sum_j q_j(n) r_j^n$ with $\deg q_j < m_j$. By @lem:rec-step, $\Delta_r a = \sum_j Q_j(n) r_j^n$ with $\deg Q_j < m_j$ for $j < s$ and $\deg Q_s < m_s - 1$. By the theorem for $p_1$, $\Delta_r a$ obeys $p_1$, and by @lem:rec-peel $a$ obeys $p$.

Conversely, let $a$ obey $p$. By @lem:rec-peel, $\Delta_r a$ obeys $p_1$, so $\Delta_r a = \sum_j Q_j(n) r_j^n$ with the degrees named above. By @lem:rec-step there is a sequence $u_n = \sum_j q_j(n) r_j^n$ with $\Delta_r u = \Delta_r a$, $\deg q_j = \deg Q_j < m_j$ for $j < s$ and $\deg q_s \le \deg Q_s + 1 < m_s$. Then $\Delta_r (a - u) = 0$, that is, $a_{n+1} - u_{n+1} = r (a_n - u_n)$ for each $n$. So $a_n - u_n = c r^n$ with $c = a_0 - u_0$. Then $a_n = u_n + c r^n$, which has the form of the theorem: add $c$ to the constant term of $q_s$.
:::

This proof also completes the proof of @thm:distinct-roots-solution for every order $k$. In the language of A1 Linear Algebra, the solutions form a vector space of dimension $k$, and the sequences $n^i r_j^n$ with $i < m_j$ are a basis. Chapter 7 finds the same formulas in another way, with generating functions and partial fractions.

::: check chk:rec-repeated
1. Find the solution of $a_n = 4a_{n-1} - 4a_{n-2}$ with $a_0 = 0$ and $a_1 = 2$.
2. A recurrence has the characteristic polynomial $(x - 1)^2 (x + 2)$. Write the form of its solutions.
3. Is $a_n = n^2 2^n$ a solution of $a_n = 4a_{n-1} - 4a_{n-2}$?
:::
