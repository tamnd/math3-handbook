---
title: Questions about programs
---

A compiler would gain from a test of whether a program halts on every input, or whether two programs compute the same function. This section shows that neither test exists. Both proofs use one family of programs.

Let $P_c$ be the program of two inputs that, on $(e, y)$, runs $\Phi(e, e)$ and then outputs $0$. Let $g(e) = s^1_1(c, e)$. Then $P_{g(e)}$ on $y$ runs $P_e$ on $e$, ignores what it returns, and outputs $0$. So
$$ \varphi_{g(e)}(y) \simeq \begin{cases} 0 & \text{if } e \in K, \\ \text{undefined} & \text{if } e \notin K, \end{cases} $$ {#eq:rice-g}
for every $y$. The function $g$ is primitive recursive and injective (@thm:halt-smn, @exr:halt-smn-length). It turns the question whether $P_e$ halts on one input into the question whether $P_{g(e)}$ halts on all inputs, or on any input.

::: proposition prop:rice-totality (Totality is undecidable)
The set $\mathrm{Tot} = \{ e : \varphi_e \text{ is total} \}$ satisfies $K \le_1 \mathrm{Tot}$. So $\mathrm{Tot}$ is not decidable.
:::

::: proof
By @eq:rice-g, $\varphi_{g(e)}$ is total if $e \in K$ and defined nowhere if $e \notin K$. So $e \in K \iff g(e) \in \mathrm{Tot}$, and $g$ is a one-one reduction. @prop:rice-down and @thm:halt-halting finish the proof.
:::

::: lean prop:rice-totality
:::

This answers @exr:halt-total-set. Chapter 8 shows that $\mathrm{Tot}$ is harder than $K$: no reduction goes from $\mathrm{Tot}$ to $K$.

::: proposition prop:rice-equivalence (Equivalence is undecidable)
The set $\mathrm{Eq} = \{ \pi(a, b) : \varphi_a = \varphi_b \}$ of pairs of programs that compute the same function of one argument satisfies $K \le_1 \mathrm{Eq}$. So $\mathrm{Eq}$ is not decidable.
:::

::: proof
The empty program $P_0$ halts at once with $R_0 = 0$, so $\varphi_0$ is the constant $0$. By @eq:rice-g, $\varphi_{g(e)} = \varphi_0$ exactly when $e \in K$. So $e \mapsto \pi(g(e), 0)$ reduces $K$ to $\mathrm{Eq}$, and it is injective since $g$ and $\pi$ are.
:::

::: lean prop:rice-equivalence
:::

The program $P_0$ in this proof is trivial, so even the test "does this program compute the constant $0$?" cannot exist. A test of equivalence would answer it with one argument fixed to $0$.

The same $g$ settles more questions. By @eq:rice-g, $e \in K$ exactly when $P_{g(e)}$ halts on $0$, exactly when $W_{g(e)}$ is not empty, and exactly when $\varphi_{g(e)}$ is the constant $0$. So $g$ is a one-one reduction from $K$ to each of the sets
$$ \{ e : \varphi_e(0) \downarrow \}, \qquad \{ e : W_e \neq \emptyset \}, \qquad \{ e : \varphi_e = \varphi_0 \} $$
and none of them is decidable. The first is @exr:halt-zero-input. For the set $E = \{ e : W_e = \emptyset \}$ of programs that halt on no input, $g$ gives $e \in K \iff g(e) \notin E$, so $K \le_1 \mathbb{N} \setminus E$ and $E$ is not decidable either.

Each proof had the same form: a program that waits for $P_e$ on $e$, and then behaves in one of two ways that differ in the property asked about. The next section makes the pattern into a single theorem.

::: check chk:rice-programs
1. Using $g$, write a one-one reduction of $K$ to $\{ e : \varphi_e(7) = 0 \}$.
2. Is the set $\{ e : P_e \text{ has at most } 10 \text{ instructions} \}$ decidable?
3. Does the proof of @prop:rice-equivalence also show that $\{ \pi(a, b) : W_a = W_b \}$ is not decidable?
:::
