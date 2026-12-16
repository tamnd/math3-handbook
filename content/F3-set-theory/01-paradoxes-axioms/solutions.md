---
title: Solutions
---

## Check yourself

::: answer chk:zfc-russell
1. All three. The number $1$ is not a member of itself, $\{1\} \notin \{1\}$ since $\{1\} \ne 1$, and $\{\{1\}\} \notin \{\{1\}\}$ since $\{\{1\}\} \ne \{1\}$. So the set is $A$ itself. It is not an element of $A$: it has three elements, and $\{1\}$ and $\{\{1\}\}$ have one.
2. The barber plays the role of $r$, and "$y$ shaves $x$" plays the role of $x \in y$.
3. The map sends each $x$ to $x$, so the diagonal set $\{x \in U : x \notin f(x)\}$ is $\{x \in U : x \notin x\}$. Each set is in $U$, so this is $\{x : x \notin x\} = R$.
:::

::: answer chk:zfc-language
1. $\neg \exists z \, (z \in x \wedge z \in y)$.
2. $\exists y \, \bigl( y \in x \wedge \forall z \, (z \in x \to z = y) \bigr)$.
3. It is a class, since $x \in x$ is a formula with one free variable. By foundation no set satisfies $x \in x$ (@thm:zfc-no-self-member), so the class has no elements, and it is the set $\emptyset$.
:::

::: answer chk:zfc-separation
1. For each $z$: $z \in \{a, a\}$ if and only if $z = a$ or $z = a$, if and only if $z = a$, if and only if $z \in \{a\}$. By extensionality the two sets are equal.
2. $A \setminus (A \setminus B) = \{x \in A : x \notin A \setminus B\}$. For $x \in A$, the condition $x \notin A \setminus B$ says that $x \notin A$ or $x \in B$, which here means $x \in B$. So the set is $\{x \in A : x \in B\} = A \cap B$.
3. $\bigcap \mathcal{F} = \{3\}$.
:::

::: answer chk:zfc-pairing-union
1. $\bigcup \{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\} = \{\emptyset, \{\emptyset\}\}$, and $\bigcup \bigcup \{\{\{\emptyset\}\}\} = \bigcup \{\{\emptyset\}\} = \{\emptyset\}$.
2. If $x \in \bigcup \mathcal{P}(A)$, then $x \in B$ for some $B \subseteq A$, so $x \in A$. If $x \in A$, then $x \in A$ and $A \in \mathcal{P}(A)$, so $x \in \bigcup \mathcal{P}(A)$.
3. Pairing gives $\{a, b\}$ and $\{c\} = \{c, c\}$, pairing again gives $\{\{a, b\}, \{c\}\}$, and union gives $\{a, b\} \cup \{c\} = \{a, b, c\}$. Extensionality makes the result unique.
:::

::: answer chk:zfc-infinity-replacement
1. $S(S(S(\emptyset))) = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$. It has three elements.
2. No. It contains $\{\emptyset\}$, but not $S(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$, which is the set itself.
3. $F[\{\emptyset, \{\emptyset\}\}] = \{\{\emptyset\}, \{\{\emptyset\}\}\}$. Pairing gives $\{\emptyset\}$ and $\{\{\emptyset\}\}$, and pairing again gives the image. Replacement is not needed here, since the image of a finite set that you can list comes from pairing and union.
:::

::: answer chk:zfc-foundation-choice
1. Only $\emptyset$. Each of the other three elements contains $\emptyset$ or $\{\emptyset\}$, and both are elements of the set.
2. If $\{a, \{a\}\} = a$, then $a \in \{a, \{a\}\} = a$, which @thm:zfc-no-self-member forbids.
3. Let $f(X)$ be the least element of $X$ in the order of the natural numbers. Each nonempty subset of $\omega$ has a least element (Chapter 2), so $f$ is defined by a formula, and separation in $\mathcal{P}(\omega) \times \omega$ gives it as a set.
:::

::: answer chk:zfc-hereditarily-finite
1. $6 = 2^1 + 2^2$, so $d(6) = \{d(1), d(2)\} = \{\{\emptyset\}, \{\{\emptyset\}\}\}$. $9 = 2^0 + 2^3$, so $d(9) = \{\emptyset, \{\emptyset, \{\emptyset\}\}\}$. The code of $\{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ is $2^1 + 2^3 = 10$.
2. $11 = 2^0 + 2^1 + 2^3$, so the elements have the codes $0$, $1$ and $3$. Their union is $\emptyset \cup \{\emptyset\} \cup \{\emptyset, \{\emptyset\}\} = \{\emptyset, \{\emptyset\}\}$, with code $3$.
3. Each hereditarily finite set is finite, and $\omega$ is infinite (@exr:zfc-successors-differ).
:::

::: answer chk:zfc-lean
1. `ZFSet.mem_sep`. Its argument `p` ranges over all properties of type `ZFSet → Prop`, and Lean can quantify over them, so one theorem covers each formula.
2. The successor $S(n) = n \cup \{n\}$: the set `n` with the element `n` added.
3. It uses `hU : r ∈ U` and the case hypothesis `h : r ∉ r`, which together say that `r` is in `U` and satisfies $x \notin x$.
:::

## Exercises

::: solution exr:zfc-union-power
1. $\bigcup A = \{\emptyset, \{\emptyset\}\}$, $\bigcup B = \{\emptyset, \{\emptyset\}\}$ and $\bigcup \bigcup B = \{\emptyset\}$. Union, applied once or twice.
2. $A \cap B = \{\{\emptyset\}\}$ and $A \setminus B = \{\emptyset, \{\emptyset, \{\emptyset\}\}\}$, by separation. $A \cup B = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}, \{\{\emptyset\}\}\}$, by pairing and union.
3. $\mathcal{P}(B) = \{\emptyset, \{\{\emptyset\}\}, \{\{\{\emptyset\}\}\}, B\}$ and $\mathcal{P}(\bigcup B) = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$, by power set.
:::

::: solution exr:zfc-which-sets
1. A set: it is $\mathcal{P}(\omega)$, by infinity and power set.
2. A proper class: it is $\mathbf{V}$ (@thm:zfc-no-universal-set).
3. A set, by separation from $\omega$. It equals $\omega$ under foundation.
4. A proper class. If it were a set $B$, then for each set $y$ the set $\{\emptyset, y\}$ would be in $B$, so $y \in \bigcup B$, and $\bigcup B$ would contain all sets.
5. A set: it is $\bigcup \{a, b\} = a \cup b$, by pairing and union.
:::

::: solution exr:zfc-formulas
1. $\forall z \, (z \in x \to z \in y)$.
2. $\forall w \, (w \in z \leftrightarrow w = x \vee w = y)$.
3. $\forall w \, \bigl( w \in z \leftrightarrow \exists u \, (u \in x \wedge w \in u) \bigr)$.
4. $\forall w \, \bigl( w \in z \leftrightarrow \forall u \, (u \in w \to u \in x) \bigr)$.
:::

::: solution exr:zfc-codes-small
1. $2^1 + 2^2 = 6$, $2^0 + 2^1 + 2^2 = 7$ and $2^3 = 8$.
2. $20 = 2^2 + 2^4$ and $d(4) = \{d(2)\}$, so $d(20) = \{\{\{\emptyset\}\}, \{\{\{\emptyset\}\}\}\}$. $100 = 2^2 + 2^5 + 2^6$, so $d(100) = \{\{\{\emptyset\}\}, \{\emptyset, \{\{\emptyset\}\}\}, \{\{\emptyset\}, \{\{\emptyset\}\}\}\}$.
3. The codes with exactly two 1-bits: $3, 5, 6, 9, 10, 12$.
:::

::: solution exr:zfc-no-universal
1. If $r_A \in A$, then $r_A \in r_A$ exactly when $r_A \notin r_A$, by the definition of $r_A$. This is a contradiction, so $r_A \notin A$.
2. $r_A \subseteq A$, so $r_A \in \mathcal{P}(A)$, and $r_A \notin A$ by part 1.
3. If $U$ contained each set, then $\mathcal{P}(U) \subseteq U$, which part 2 forbids.
:::

::: solution exr:zfc-separation-replacement
1. Take $a = \{\emptyset\}$ and $\psi(x, y) = (x \ne \emptyset \wedge y = x) \vee (x = \emptyset \wedge y = \{\emptyset\})$. Then $F(\emptyset) = \{\emptyset\}$, $F(\{\emptyset\}) = \{\emptyset\}$ and $F(\{\{\emptyset\}\}) = \{\{\emptyset\}\}$, so $F[A] = \{\{\emptyset\}, \{\{\emptyset\}\}\}$, which is $\{x \in A : x \ne \emptyset\}$.
2. The value for the $x$ that fail $\varphi$ lands in the image. If it were $\emptyset$ and $\emptyset$ failed $\varphi$, or $\emptyset \notin A$, the image would contain an element that the separated set does not have.
3. Fix $a \in A \setminus B$, and let $\psi(x, y) = (x \notin B \wedge y = x) \vee (x \in B \wedge y = a)$. Its image on $A$ is $A \setminus B$.
:::

::: solution exr:zfc-pairing-replacement
1. The only subset of $\emptyset$ is $\emptyset$. The subsets of $\{\emptyset\}$ are $\emptyset$ and $\{\emptyset\}$. Extensionality shows that the listed sets have exactly these elements.
2. Let $\psi(x, y) = (y = a)$. On $\{\emptyset\}$ it has the one value $a$, so the image $\{a\}$ is a set.
3. The image is $\{a\}$: both elements of $\{\emptyset, \{\emptyset\}\}$ go to $a$.
4. The proof needs one set to start with. Separation from any set $A$ then gives $\emptyset = \{x \in A : x \ne x\}$, and the axiom of infinity gives such a set $A$.
:::

::: solution exr:zfc-no-loops
1. The set $\{a, b, c\}$ is nonempty. Its element $a$ meets it in $c$, $b$ meets it in $a$, and $c$ meets it in $b$. So it has no $\in$-minimal element, which foundation forbids.
2. The same argument applies to $\{a_1, \dots, a_n\}$: each $a_i$ contains $a_{i-1}$, and $a_1$ contains $a_n$.
3. If $x = \{x\}$, then $x \in x$. If $x = \{\{x\}\}$, then $x \in \{x\} \in x$, a loop of length 2.
:::

::: solution exr:zfc-intersection
1. $x \in \bigcap \{A, B\}$ if and only if $x \in y$ for $y = A$ and for $y = B$, if and only if $x \in A \cap B$.
2. If $x \in \bigcap \mathcal{F}$, then $x \in y$ for each $y \in \mathcal{F}$, in particular for $y = X$. If $\mathcal{F}$ is nonempty, pick $X \in \mathcal{F}$; then $\bigcap \mathcal{F} \subseteq X \subseteq \bigcup \mathcal{F}$.
3. For $\mathcal{F} = \emptyset$ the condition $y \in \mathcal{F}$ never holds, so each $x$ satisfies the formula. The class is $\mathbf{V}$, which is not a set.
:::

::: solution exr:zfc-hf-power-code
1. By @thm:zfc-ackermann the 1-bits of $c(y)$ are the codes of the elements of $y$, and those of $n$ the codes of the elements of $x$. So $y \subseteq x$ exactly when each 1-bit of $c(y)$ is a 1-bit of $n$.
2. The elements of $\mathcal{P}(x)$ are the subsets $y$ of $x$, and $c(y)$ runs over the submasks of $n$. The formula for $c$ gives the sum.
3. The submasks of $3$ are $0, 1, 2, 3$, so $c(\mathcal{P}(d(3))) = 1 + 2 + 4 + 8 = 15$, the code of $H_3 = \mathcal{P}(H_2)$. The submasks of $5$ are $0, 1, 4, 5$, so $c(\mathcal{P}(d(5))) = 1 + 2 + 16 + 32 = 51$.
:::

::: solution exr:zfc-rank-codes
1. $d(n)$ is transitive when each element $d(i)$, for $i$ a 1-bit of $n$, is a subset of $d(n)$. By @exr:zfc-hf-power-code this means that $i$ is a submask of $n$.
2. With the test of part 1, `i &^ n == 0` for each 1-bit `i` of `n`, the codes are $0, 1, 3, 7, 11, 15, 23, 31, 39, 47, 55, 63$.
3. $H_4$ has 6 transitive sets, with codes $0, 1, 3, 7, 11, 15$. $H_5$ has 4131 transitive sets.
:::

::: solution exr:zfc-singletons-proper
1. For each set $y$, the set $\{y\}$ is in $\mathbf{S}$, so $y \in \bigcup \mathbf{S}$.
2. A set that contains each set does not exist (@thm:zfc-no-universal-set), so $\mathbf{S}$ is not a set.
3. For $y \ne \emptyset$ the set $\{\emptyset, y\}$ has two elements and contains $y$, and $\emptyset \in \{\emptyset, \{\emptyset\}\}$. So the union of the class would contain each set.
:::

::: solution exr:zfc-successors-differ
1. For $n = 0$ the set $s_0 = \emptyset$ has no elements. Assume the claim for each $k \le n$. Then $s_{n+1} = \{s_0, \dots, s_{n-1}\} \cup \{s_n\} = \{s_0, \dots, s_n\}$. It has $n + 1$ elements if $s_n \ne s_k$ for each $k < n$, and this holds since $s_k$ has $k$ elements and $s_n$ has $n$.
2. If $m \ne n$, then $s_m$ and $s_n$ have different numbers of elements.
3. An inductive set contains each $s_n$, and these are all different, so it has a subset in bijection with $\mathbb{N}$.
:::

::: solution exr:zfc-hf-finite
1. Let $x \in H_n$. Along a chain $x = y_0 \ni y_1 \ni \dots$, the set $y_k$ is in $H_{n-k}$ by @lem:zfc-stages, so each $y_k$ is in some $H_m$ and is finite.
2. Let $x$ be hereditarily finite in the second sense, and suppose that $Y = \{y \in T(x) : y \notin \mathrm{HF}\}$ is nonempty. By foundation it has an element $y$ with $y \cap Y = \emptyset$. Each element of $y$ is in $T(x)$ and not in $Y$, so it is in $\mathrm{HF}$. The set $y$ is finite, since it lies on a chain from $x$. So $y$ is a finite subset of $\mathrm{HF}$, and $y \in \mathrm{HF}$ as in the proof of @thm:zfc-hf-model. This contradicts $y \in Y$. So $Y$ is empty, and $x \in T(x)$ is in $\mathrm{HF}$.
3. Foundation gives the element $y$. Without it, a set $x$ with $x = \{x\}$ has $T(x) = \{x\}$, and all chains from $x$ pass through finite sets, but $x$ is in no $H_n$.
:::

::: solution exr:zfc-hf-arith
1. The 1-bits of $c(x \cup y)$ are the codes of the elements of $x$ or of $y$, the 1-bits of $m$ or of $n$. The same reasoning with "and" gives the intersection.
2. $\{x, y\}$ has the elements with codes $m$ and $n$, so its code has these two 1-bits, and one when $m = n$. The union $\bigcup x$ is the union of the elements of $x$, so part 1 applies to each of them.
3. $S(x) = x \cup \{x\}$, so $c(S(x)) = m \mathbin{|} 2^m$. Bit $m$ of $m$ is 0, since $m < 2^m$, so the or is a sum. This is the fact $x \notin x$.
4. $c(S(d(3))) = 3 + 8 = 11$, and $c(\bigcup d(11)) = 0 \mathbin{|} 1 \mathbin{|} 3 = 3$.
:::

::: solution exr:zfc-hf-foundation
1. $n \ge 1$, since $H_0$ is empty. The set $y$ is in $H_n = \mathcal{P}(H_{n-1})$, so $y \subseteq H_{n-1}$. If $z \in y \cap x$, then $z \in x \cap H_{n-1}$, which contradicts the choice of $n$.
2. The proof uses only the stages, @lem:zfc-stages and the least number principle on $\mathbb{N}$. It makes no use of foundation for sets outside $\mathrm{HF}$.
3. If $x_0 \in H_n$, then $x_k \in H_{n-k}$ by @lem:zfc-stages, so $x_n \in H_0 = \emptyset$, which is false. So each such sequence stops after at most $n$ steps.
:::

::: solution exr:zfc-fraenkel
1. By induction. $W_0 = \omega$ is transitive, since each natural number is the set of the smaller ones (Chapter 2). If $W_n$ is transitive and $y \in W_{n+1}$, then $y \in W_n$ or $y \in \mathcal{P}(W_n)$. In both cases $y \subseteq W_n \subseteq W_{n+1}$.
2. $\omega \subseteq W_0$, so $\omega \in W_1$. Let $a \in W_m$, $b \in W_n$ and $x \in W_n$, with $n \ge m$. Then $\{a, b\} \subseteq W_n$, so $\{a, b\} \in W_{n+1}$. Each element of $\bigcup x$ is in $W_n$ by part 1 used twice, so $\bigcup x \in W_{n+1}$. Each subset of $x$ is a subset of $W_n$, so it is in $W_{n+1}$. Then $\mathcal{P}(x) \subseteq W_{n+1}$, and $\mathcal{P}(x) \in W_{n+2}$.
3. $\omega \notin \omega$. Suppose $\mathcal{P}^n(\omega) \notin W_n$, and that $\mathcal{P}^{n+1}(\omega) \in W_{n+1}$. In both cases of the definition, $\mathcal{P}^{n+1}(\omega) \subseteq W_n$ by part 1. Then $\mathcal{P}^n(\omega) \in W_n$, a contradiction.
4. If the set were in $W_n$, it would be a subset of $W_n$ by part 1, and $\mathcal{P}^n(\omega) \in W_n$ would contradict part 3. Since each $\mathcal{P}^n(\omega)$ is in $\mathbf{M}$, the image of $\omega$ under $n \mapsto \mathcal{P}^n(\omega)$ is missing from $\mathbf{M}$.
:::

::: solution exr:zfc-mirimanoff
1. A chain from an element $y$ of $x$ extends to the chain $x \ni y \ni \dots$, so it is finite. A chain $x \ni x_1 \ni \dots$ from a set whose elements are ordinary continues as a chain from $x_1$, which is finite.
2. The elements of $\Omega$ are ordinary, so $\Omega$ is ordinary by part 1, and $\Omega \in \Omega$. Then $\Omega \ni \Omega \ni \Omega \ni \dots$ is an infinite chain, so $\Omega$ is not ordinary. This is a contradiction.
3. An infinite chain $x_0 \ni x_1 \ni \dots$ gives the set $\{x_0, x_1, \dots\}$, by replacement on $\omega$, and it has no $\in$-minimal element. So under foundation each set is ordinary, and part 2 proves @thm:zfc-no-universal-set again.
:::
