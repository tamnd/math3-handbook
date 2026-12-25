---
title: SAT needs time or space
---

On 25 December 2026 nobody can prove that $\mathrm{SAT}$ needs time $n^{1 + \varepsilon}$, for some $\varepsilon > 0$, on the machines of @def:tihi-machine. But a machine that uses little time and little space at once can be ruled out. The proof uses alternation twice: it puts a quantifier in by cutting a run into parts, and it takes a quantifier out with the fast machine for $\mathrm{SAT}$. If both steps were cheap, nondeterministic time $n^2$ would collapse to a smaller time, against the hierarchy theorem of @sec:tihi-ntime.

## The model and the code

All machines in this section are machines of @def:tihi-machine, and the space is the number of visited cells of the work tapes (@def:spcx-space). A machine decides a set *in time $t$ and space $s$* if the same machine does both on every input. In a bound, $\log n$ means at least $1$.

We fix a code of formulas. A formula in conjunctive normal form is written with the five symbols $0$, $1$, $+$, $-$ and $;$, each coded by three bits. A literal is a sign, $+$ for a variable and $-$ for its negation, followed by the numeral of the variable, where leading zeros are allowed. A clause is the list of its literals followed by $;$, and a literal may occur twice in a clause. $\mathrm{SAT}$ is the set of the codes of the satisfiable formulas. We call a function $f$ *tidy* if $f(n) \leq n^d$ for a constant $d$ and a machine computes $\operatorname{bin}(f(n))$ from $\operatorname{bin}(n)$ in time polynomial in $\log n$. Sums and products of tidy functions are tidy, and so are $\lfloor n^r \rfloor$ for rational $r > 0$ and $\lceil \log n \rceil^a$, since a binary search finds a root in polynomial time.

::: theorem thm:phie-fortnow (Time and space for SAT) {lean="none: Mathlib has no such machines"}
For no constant $c$ does a machine decide $\mathrm{SAT}$ in time $c \, m^{1.2}$ and space $c \, m^{0.2}$, where $m$ is the length of the input.
:::

This is the [[time-space-tradeoff-sat|**time-space tradeoff for satisfiability**]], in a form given by Fortnow and by Fortnow, Lipton, van Melkebeek and Viglas (@fortnow1997, @fortnowlipton2005). For the proof, assume that a machine $\mathrm{Sol}$ decides $\mathrm{SAT}$ in time $c \, m^{1.2}$ and space $c \, m^{0.2}$. The first lemma says that $\mathrm{Sol}$ makes nondeterministic time deterministic at a small cost in time and space. The second puts in a quantifier.

## Taking out a quantifier

::: lemma lem:phie-solver (A fast solver makes guesses deterministic) {lean="none: Mathlib has no such machines"}
Assume $\mathrm{Sol}$ as above. Let $T$ be tidy and time-constructible, and let $L \in \mathrm{NTIME}(T)$. Then for a constant $a$, a machine decides $L$ in time $O(T(n)^{1.2} (\log n)^a)$ and space $O(T(n)^{0.2} (\log n)^a)$.
:::

The formula of @thm:npcr-short-cook-levin for $L$ is too long to write down in the space. So the machine runs $\mathrm{Sol}$ on the formula and computes each letter that $\mathrm{Sol}$ reads when it reads it, by Part 3 of the theorem.

::: proof
*The formula.* Let $N$ decide $L$ in time $c_0 T$. The hypothesis of Part 3 of @thm:npcr-short-cook-levin holds, since $T$ is tidy. By the proof of Part 3, a machine computes from $\operatorname{bin}(n)$ in time polynomial in $\log n$ the number $K$ of the clauses of $\Phi_n$ and a number $b = O(\log n)$ of digits that suffices for all variables of $\Phi_n$. Let $w_x$ be the code of $\varphi_x$ with three changes. The $n$ clauses that fix $z_1 \cdots z_n = x$ come first, the clause for $z_i$ being $z_i$ if $x_i = 1$ and $\neg z_i$ if $x_i = 0$. Each clause gets exactly three literals, by repeating a literal. Each numeral gets exactly $b$ digits. Then each clause has the code of the same length $W = 3 (3(b + 1) + 1)$, and $w_x$ has the length $m' = (n + K) W = O(T(n) (\log n)^2)$. By Part 1, $x \in L$ exactly if $w_x \in \mathrm{SAT}$.

*The tapes.* The machine $D$ has the work tapes of $\mathrm{Sol}$, a tape with the position $h$ of the input head of $\mathrm{Sol}$ in binary, and tapes for the computation of one clause. It runs $\mathrm{Sol}$ on $w_x$ step by step without writing $w_x$. For each step it needs the letter of $w_x$ at the place $h$. With the clauses numbered from $0$, this letter lies in the clause $j = \lfloor (h - 1)/W \rfloor$, at the place $h - 1 - jW$ in it.

*The letters.* If $j \geq n$, $D$ computes the clause number $j - n + 1$ of $\Phi_n$ by Part 3, or learns that there is none and gives a blank; this takes time polynomial in $\log n$. If $j < n$, the clause fixes $z_{j+1}$, and $D$ needs the letter $x_{j+1}$ of its own input. Since the head of $\mathrm{Sol}$ moves by at most one cell in a step, $j$ changes by at most $1$. So $D$ keeps its input head on the cell $j + 1$ while $j < n$, and on the cell $n + 1$ after that, and moves it by at most one cell for each step of $\mathrm{Sol}$. The places $h = 0$ and $h = m' + 1$ give a blank.

*The cost.* $D$ first counts the letters of $x$ to find $\operatorname{bin}(n)$, in time $O(n)$. Then each step of $\mathrm{Sol}$ costs time polynomial in $\log n$. So the time is $O(n + m'^{1.2} (\log n)^{a_0}) = O(T(n)^{1.2} (\log n)^{2.4 + a_0})$, and the space is $O(m'^{0.2} + (\log n)^{a_0}) = O(T(n)^{0.2} (\log n)^{a_0})$, for a constant $a_0$.
:::

## Putting in a quantifier

A machine with time $t$ and space $s$ goes through configurations of length $O(s)$. To check its run, one player names the configurations at $k$ points of time, and the other player picks one of the $k$ parts. That part has only $t/k$ steps (@fig:phie-speedup).

::: figure fig:phie-speedup {fig=d14-phie-speedup width=0.95}
The run of a machine with time $t$ and space $s$, cut into $k$ parts. The first player names the configurations $C_1, \dots, C_{k-1}$, each of length $O(s)$. The second player picks one part, here the third, and a machine checks in $t/k$ steps that $C_2$ leads to $C_3$. For $t = n^{2.4}$, $s = n^{0.4}$ and $k = n$, the configurations and the part both have length about $n^{1.4}$.
:::

::: lemma lem:phie-cut (Cutting a run into parts) {lean="none: Mathlib has no such machines"}
Let a machine $D$ decide $L$ in time $t$ and space $s$, and let $k \geq 2$, where $t$, $s \geq \log n$ and $k$ are tidy and $t(n) \leq k(n)^2 s(n)$. Then there are a tidy function $\lambda$ with $\lambda(n) = O(k(n) s(n))$ and a set $Q \in \mathrm{NTIME}(M + 1)$, where $M$ is the length of the input, such that
$$ x \in L \iff \exists C \in \{0, 1\}^{\lambda(|x|)} \; \langle x, C \rangle \notin Q . $$
:::

::: proof
We may let $D$ erase its tapes and move its heads to cell $0$ before it accepts, so that it has one accepting configuration $C_{\mathrm{acc}}$. Code each configuration of $D$ on an input of length $n$ by a word of length exactly $e \, s(n)$, for a constant $e$, with the position of the input head in binary; this uses $s(n) \geq \log n$. Let $\lambda(n) = (k(n) - 1) \, e \, s(n)$ and $u(n) = \lceil t(n)/k(n) \rceil$.

Let $\langle x, C \rangle \in Q$ if $|C| \neq \lambda(n)$, or if $C$ is not a list of $k(n) - 1$ codes of configurations $C_1, \dots, C_{k(n)-1}$, or if for some $i \leq k(n)$ the machine $D$ does not go from $C_{i-1}$ to $C_i$ in $u(n)$ steps, where $C_0$ is the start configuration on $x$ and $C_{k(n)} = C_{\mathrm{acc}}$. A halted run counts as staying where it is.

If $x \in L$, let $C_i$ be the configuration of $D$ on $x$ after $i \, u(n)$ steps. Then $C_{k(n)} = C_{\mathrm{acc}}$, since $k(n) u(n) \geq t(n)$, and $\langle x, C_1 \cdots C_{k(n)-1} \rangle \notin Q$. If $\langle x, C \rangle \notin Q$, the parts join to a run of $D$ on $x$ from the start to $C_{\mathrm{acc}}$, so $x \in L$.

A nondeterministic machine decides $Q$ as follows. It counts $n$ and computes $\lambda(n)$, $k(n)$, $u(n)$ and $e \, s(n)$ in time $O(n)$. It checks the length and the form of $C$ in time $O(M)$, and accepts if one of them is wrong. Otherwise it guesses $i$, copies $C_{i-1}$ to its work tapes, moves its input head to the letter of $x$ under the input head of $D$, and runs $D$ for $u(n)$ steps; the input head follows the input head of $D$ inside the code of $x$. It accepts if the result differs from $C_i$. This takes time $O(M + u(n))$. Since $k(n) - 1 \geq k(n)/2$, we have $u(n) \leq t(n)/k(n) + 1 \leq k(n) s(n) + 1 = O(\lambda(n) + 1)$, and $\lambda(n) \leq M$ on the paths that run $D$. So all paths halt in time $O(M + 1)$.
:::

## The proof

::: example ex:phie-exponents (The exponents)
Let $L \in \mathrm{NTIME}(n^2)$. @lem:phie-solver gives a machine for $L$ with time $t \approx n^{2.4}$ and space $s \approx n^{0.4}$, up to powers of $\log n$. With $k \approx n$ parts, the words $C$ have length about $k s \approx n^{1.4}$, and each part has $t/k \approx n^{1.4}$ steps. So $Q$ is decided in nondeterministic linear time on inputs of length $M \approx n^{1.4}$. @lem:phie-solver for $Q$ gives a deterministic machine with time about $M^{1.2} \approx n^{1.68}$. A machine that guesses $C$ and runs it on $\langle x, C \rangle$ decides $L$ in nondeterministic time about $n^{1.68}$, which is less than $n^2$.
:::

The choice $k \approx \sqrt{t / s}$ makes both quantities $k s$ and $t / k$ equal to $\sqrt{t s}$. The powers of $\log n$ change the exponent $1.68$ only by a factor $(\log n)^a$, and there is room up to $2$.

::: proof (of @thm:phie-fortnow)
Let $g(n) = n^2 + 2$ and $f(n) = \lfloor n^{19/10} \rfloor + 2$. Both are tidy and time-constructible: a machine counts its input and computes the numeral by a binary search for the root. The function $f$ is nondecreasing, and $f(n + 1) = o(g(n))$. By @thm:tihi-ntime-hierarchy there is a set $L \in \mathrm{NTIME}(g) \setminus \mathrm{NTIME}(f)$. We show $L \in \mathrm{NTIME}(f)$, which is a contradiction.

By @lem:phie-solver, a machine $D$ decides $L$ in time $t(n) = c_1 (\lfloor n^{12/5} \rfloor + 1) \lceil \log n \rceil^a$ and space $s(n) = c_1 (\lfloor n^{2/5} \rfloor + 1) \lceil \log n \rceil^a$, for constants $c_1$ and $a$; for large $n$, $(n^2 + 2)^{1.2} \leq 2 n^{2.4}$. Let $k(n) = c_2 (n + 1)$ with a constant $c_2$ so large that $t(n) \leq k(n)^2 s(n)$. @lem:phie-cut gives $\lambda(n) = O(n^{1.4} (\log n)^a)$ and $Q \in \mathrm{NTIME}(M + 1)$. The function $M + 1$ is tidy and time-constructible. By @lem:phie-solver, a machine decides $Q$, and so also its complement, in time $O(M^{1.2} (\log M)^{a'})$.

A nondeterministic machine for $L$ computes $\lambda(n)$, guesses $C$ of this length, writes $\langle x, C \rangle$ on a work tape, and runs the machine for the complement of $Q$ with this tape as its input tape. Here $M = 2n + 2 + \lambda(n) = O(n^{1.4} (\log n)^a)$. So the time is
$$ O\big( n + M^{1.2} (\log M)^{a'} \big) = O\big( n^{1.68} (\log n)^{1.2 a + a'} \big) , $$
which is at most a constant times $f(n)$, since $1.68 < 1.9$. So $L \in \mathrm{NTIME}(f)$.
:::

The proof starts from time $n^2$ for a reason. The input $\langle x, C \rangle$ of $Q$ contains $x$, so $M \geq n$. From $\mathrm{NTIME}(n)$ the same steps give $t \approx n^{1.2}$, $k s \approx n^{0.7}$, so $M \approx n$, and the last machine has time about $n^{1.2}$: no contradiction. Starting at $n^2$ makes the guessed words longer than $x$, and no padding is needed. The proof does not relativize in this form, since Part 3 of @thm:npcr-short-cook-levin describes machines without an oracle.

The same proof works with time $n^c$ and space $n^{\varepsilon}$ as long as $c (c + \varepsilon) < 2$ (@exr:phie-root-two). With more alternations, Fortnow, Lipton, van Melkebeek and Viglas ruled out time $n^c$ with space $n^{o(1)}$ for every $c$ below the golden ratio $(1 + \sqrt{5})/2 \approx 1.618$ (@fortnowlipton2005). On 25 December 2026 the best exponent known for space $n^{o(1)}$ is due to Williams: no such machine for $\mathrm{SAT}$ runs in time $n^c$ for any $c < 2 \cos(\pi/7) \approx 1.8019$ (@williams2008). Buss and Williams proved that proofs that only trade alternations in this way cannot give a larger exponent (@busswilliams2015).

::: check chk:phie-fortnow
1. In the proof of @lem:phie-solver, why does $D$ put the $n$ clauses for $x$ first?
2. In @ex:phie-exponents, what length do the words $C$ get if $k \approx n^{1/2}$, and what time does the last machine need then?
3. Why is the contradiction with $f(n) = \lfloor n^{19/10} \rfloor + 2$ and not with $f(n) = n^{1.68}$?
:::
