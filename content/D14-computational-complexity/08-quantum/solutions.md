---
title: Solutions
---

## Check yourself

::: answer chk:bqpc-opening
1. The end $0$ has $\frac12 - \frac12 = 0$, and the end $1$ has $\frac12 + \frac12 = 1$. In the second sum the path $1 \to 1 \to 1$ has two negative signs.
2. There are $8$ paths. After two steps the amplitude is $1$ at $0$. So the third step gives $\frac{1}{\sqrt2}$ for both ends, and the probabilities are $\frac12$.
3. Both ends get the amplitude $1$. The squares have the sum $2$, and this is no probability distribution.
:::

::: answer chk:bqpc-qubits
1. The result $0$ has the probability $\frac{4 + 1}{10} = \frac12$, and the result $1$ also. After the result $1$ the state is $\frac{1}{\sqrt5} (\lvert 01 \rangle + 2 \lvert 11 \rangle)$.
2. No. It is $\lvert 0 \rangle \cdot \frac{1}{\sqrt2} (\lvert 0 \rangle - \lvert 1 \rangle)$.
3. Nothing. Here $s = 0$, and the equation $s = s^2 t$ holds for each $t$. For basis states a copy is possible, with any $\lvert g \rangle$ and $\lvert h \rangle$.
:::

::: answer chk:bqpc-circuits
1. The Hadamard gates give $\frac12 (\lvert 00 \rangle + \lvert 01 \rangle + \lvert 10 \rangle + \lvert 11 \rangle)$. The controlled NOT exchanges $10$ and $11$, and these have equal amplitudes, so the state does not change. It is the product of $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle)$ with itself, so it is not entangled.
2. We have $a \vee b = a \oplus b \oplus ab$. So it takes three gates, with the first qubits $(a, e)$, $(b, e)$ and $(a, b)$.
3. With $y = 0$ we get $\frac{1}{\sqrt2} (\lvert 00 \rangle \lvert 0 \rangle \lvert 0 \rangle + \lvert 11 \rangle \lvert 1 \rangle \lvert 1 \rangle) \lvert 11 \rangle$, where the third factor is the work qubit. With the last part the work qubit is $\lvert 0 \rangle$ in both terms, and we can write it as a factor of its own.
:::

::: answer chk:bqpc-class
1. From the state $\lvert 0^w \rangle \lvert 11 \rangle$ it must give $1$ with probability at least $\frac23$. For example, $Q_0$ has no gate, and the output qubit is one of the two qubits that start as $1$.
2. The states differ by at most $1000 \cdot 10^{-6} = 10^{-3}$. So the probability changes by at most $2 \cdot 10^{-3}$.
3. For $n \geq 1$ let $w = 0$, and let the output qubit be the first qubit of $x$. For $n = 0$ the empty word is not in the set. Take $w = 1$, and let the work qubit be the output qubit.
:::

::: answer chk:bqpc-simulation
1. The ends with the third letter $1$ are $011$ and $111$, with one path each. So $E = 2$, $O = 0$, and the probability is $\frac28 = \frac14$.
2. Before, $h = 0$, $E = 1$ and $O = 0$. After, $h = 1$. The two paths have different ends, since they differ at the new qubit, so $E = 2$ and $O = 0$. The probability is $\frac22 = 1$ in both cases.
3. Only at the end: the first number is above $\frac12$, and the second is not.
:::

::: answer chk:bqpc-simon
1. The words with $y_1 + y_2 + y_3$ even: $000$, $011$, $101$ and $110$.
2. The function does not change, so the algorithm already knows the answer. It can keep it in a table and ask a new word in place of it.
3. The circuits must decide each $1^n$ with an error of at most $\frac13$. For a function without the promise the probability of the answer could lie between $\frac13$ and $\frac23$. Then these circuits would not show $L \in \mathrm{BQP}^A$.
:::

::: answer chk:bqpc-search
1. The question changes $0, 0, 0, 1$ to $0, 0, 0, -1$, with the mean $-\frac14$. The reflection gives $-\frac12, -\frac12, -\frac12, \frac12$. So the probability is $\frac14$.
2. In the step from the sum to one $x$. The weights $w_i(x)$ belong to the run without a mark, so they are fixed before we choose $x$. We take an $x$ whose term is at most the mean.
3. $T \geq \frac{1}{12} \cdot 2^{20} = 87\,381.3\ldots$, so at least $87\,382$ questions.
:::

::: answer chk:bqpc-beyond
1. The terms with $x = 0$ are $1$ and $-1$. The terms with $x = 1$ are $1$ and $(-1) \cdot (-1) = 1$. So $\Phi(f, g) = 2 / 2^{3/2} = \frac{1}{\sqrt2}$, and the probability is $\frac12 (1 + \frac{1}{\sqrt2}) = 0.853\ldots$
2. It guesses two different words $x$ and $x'$, asks for $f(x)$ and $f(x')$, and accepts if they are equal.
3. $\mathrm{P}^A = \mathrm{PSPACE}$, and each set in $\mathrm{PSPACE}$ has a reduction $h$ to $\mathrm{TQBF}$. A circuit of Toffoli gates computes the letters of $h(x)$ and its length. The length depends on $x$, but a gate has a fixed number of qubits. So for each possible length $k$ the circuit asks the first $k$ letters, and it takes the answer for the right $k$.
:::

::: answer chk:bqpc-link-unitary
1. Here $A = 0$ and $B = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. So
$$ \widetilde Y = \begin{pmatrix} 0 & 0 & 0 & 1 \\ 0 & 0 & -1 & 0 \\ 0 & -1 & 0 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix} . $$
2. From $\mathrm{i} (\lvert a \rangle + \mathrm{i} \lvert b \rangle) = - \lvert b \rangle + \mathrm{i} \lvert a \rangle$ we get $\lvert \widetilde \varphi \rangle = - \lvert 0 \rangle \lvert b \rangle + \lvert 1 \rangle \lvert a \rangle$. The probability of $x$ is $b_x^2 + a_x^2$ as before, so a measurement does not show the factor.
:::

## Exercises

::: solution exr:bqpc-hadamard
The product $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}^2$ is $2 I$, so $H H = I$. The gate $X$ exchanges the rows of $H$: $X H = \frac{1}{\sqrt2} \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$. Then
$$ H X H = \tfrac12 \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = Z . $$
If we multiply this equation with $H$ on both sides, we get $X = H Z H$.
:::

::: solution exr:bqpc-measure
(a) The result $0$ has the probability $\frac{1 + 4}{6} = \frac56$ and leaves $\frac{1}{\sqrt5} (\lvert 00 \rangle + 2 \lvert 01 \rangle)$. The result $1$ has the probability $\frac16$ and leaves $- \lvert 10 \rangle$.

(b) The result $0$ has the probability $\frac{1 + 1}{6} = \frac13$ and leaves $\frac{1}{\sqrt2} (\lvert 00 \rangle - \lvert 10 \rangle)$. The result $1$ has the probability $\frac46 = \frac23$ and leaves $\lvert 01 \rangle$.
:::

::: solution exr:bqpc-product
(a) $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle) \cdot \frac{1}{\sqrt2} (\lvert 0 \rangle - \lvert 1 \rangle)$.

(b) If $a_{xy} = b_x c_y$, both sides are $b_0 b_1 c_0 c_1$. Now let $a_{00} a_{11} = a_{01} a_{10}$. The matrix with the rows $(a_{00}, a_{01})$ and $(a_{10}, a_{11})$ has the determinant $0$, and it is not $0$. So both rows are multiples of one vector $(c_0, c_1)$ of length $1$, with factors $b_0$ and $b_1$. Then $a_{xy} = b_x c_y$, and $1 = \sum a_{xy}^2 = b_0^2 + b_1^2$. So $(b_0, b_1)$ is a state too.
:::

::: solution exr:bqpc-cnot
Apply $H$ to the second qubit, then the controlled sign, then $H$ to the second qubit. If the first letter is $0$, the second qubit gets $H H = I$. If it is $1$, the second qubit gets $H Z H = X$ (@exr:bqpc-hadamard). This is the controlled NOT.
:::

::: solution exr:bqpc-and
Let $w_1, \dots, w_{n-2}$ be the work qubits, and write $(a, b \to c)$ for a Toffoli gate that flips $c$.

(a) Apply $(x_1, x_2 \to w_1)$ and then $(x_{i+1}, w_{i-1} \to w_i)$ for $i = 2, \dots, n - 2$. Now $w_i = x_1 \cdots x_{i+1}$. Apply $(x_n, w_{n-2} \to y)$, and then the first $n - 2$ gates in the opposite order. These are $2 (n-2) + 1 = 2n - 3$ gates.

(b) Let $D$ be the following circuit of $2 (n - 2) - 1$ gates: $(x_{i+1}, w_{i-1} \to w_i)$ for $i = n - 2, \dots, 2$, then $(x_1, x_2 \to w_1)$, then $(x_{i+1}, w_{i-1} \to w_i)$ for $i = 2, \dots, n - 2$. We claim that $D$ adds $x_1 \cdots x_{i+1}$ to $w_i$ for each $i$. For $i = 1$ this is the middle gate. For $i \geq 2$ the qubit $w_i$ gets $x_{i+1}$ times the old and $x_{i+1}$ times the new value of $w_{i-1}$. Their sum modulo $2$ is $x_{i+1}$ times $x_1 \cdots x_i$, by induction.

The circuit applies $(x_n, w_{n-2} \to y)$, $D$, the same gate again, and $D$ again. The qubit $y$ gets $x_n$ times the sum of the old and the new value of $w_{n-2}$, and this is $x_1 \cdots x_n$. The second $D$ adds the same words again and restores the work qubits. The number of gates is $2 + 2 (2n - 5) = 4 (n - 2)$. The test `TestBorrowed` of our Go package runs these circuits on all words for $3 \leq n \leq 6$.

(c) Let $g$ be the work qubit and $m = \lceil \frac n2 \rceil$. Let $C_1$ add $x_1 \cdots x_m$ to $g$, and let $C_2$ add $x_{m+1} \cdots x_n \, g$ to $y$. The circuit is $C_2, C_1, C_2, C_1$. The qubit $y$ gets $x_{m+1} \cdots x_n$ times the sum of the old and the new value of $g$, and this is $x_1 \cdots x_n$. The second $C_1$ restores $g$.

We build $C_1$ and $C_2$ as in (b). $C_1$ has $m \geq 3$ factors and needs $m - 2$ work qubits. The $n - m + 1$ qubits $x_{m+1}, \dots, x_n, y$ are free and enough. $C_2$ has $n - m + 1 \geq 3$ factors and needs $n - m - 1$ work qubits. The $m$ qubits $x_1, \dots, x_m$ are enough. The number of gates is $2 \cdot 4 (m - 2) + 2 \cdot 4 (n - m - 1) = 8 (n - 3)$.
:::

::: solution exr:bqpc-closure
(a) Let $Q_n$ be the circuit for $A$. Take two more work qubits. First use two Toffoli gates to make them $1$, from the two ones of the start. No gate of $Q_n$ touches them. Then run $Q_n$. A last Toffoli gate with these two qubits flips the output qubit. So the probability of the result $1$ changes from $p$ to $1 - p$.

(b) By @prop:bqpc-amplify take circuits for $A$ and $B$ with an error of at most $2^{-3}$. As in its proof, run both on separate qubits, each with its copy of $x$. A Toffoli gate writes the product of the two outputs to a new qubit, which is the output. If the answer is wrong, one of the two outputs is wrong. This has the probability at most $\frac18 + \frac18 < \frac13$.
:::

::: solution exr:bqpc-subroutine
A circuit without questions shows $\mathrm{BQP} \subseteq \mathrm{BQP}^B$. For the other inclusion let $A \in \mathrm{BQP}^B$. The proof of @prop:bqpc-amplify works also with questions, so let $Q_n$ be circuits for $A$ with an error of at most $\frac18$. Let $T \geq 1$ be a bound for the number of questions in $Q_n$, which is polynomial in $n$.

*The replacement.* Let $R_k$ be the circuit for $B$ and words of length $k$, with an error of at most $\varepsilon = 4^{-q}$, where $q$ is chosen below. By the proof of @prop:bqpc-amplify a machine writes it from $1^k$ and $1^q$ in polynomial time: it takes $36 q$ copies. Replace a question $\lvert u \rangle \lvert b \rangle$ to $B$ with $|u| = k$ as follows. Copy $u$ to $k$ zeros. Run $R_k$ on the copy and on fresh qubits $\lvert 0^w \rangle \lvert 11 \rangle$. Add the output qubit to $b$ with a controlled NOT. Run $R_k^{-1}$, and remove the copy. All of this is a circuit $V$ of polynomial size.

*The error for one question.* Let the extra qubits be in their start state. For a word $u$ the run of $R_k$ gives a state $\lvert r_u \rangle + \lvert s_u \rangle$, where $\lvert r_u \rangle$ has the words with the right output letter, and $\lvert s_u \rangle$ has the others. The square of the length of $\lvert s_u \rangle$ is at most $\varepsilon$. If the output letter were always right, then $R_k^{-1}$ and the removal of the copy would give exactly the state after a question. So let $U$ be the map that adds $B(u)$ to $b$ between $R_k$ and $R_k^{-1}$. For a state $\sum c_{u,b,z} \lvert u \rangle \lvert b \rangle \lvert z \rangle$, where $z$ is the word of the other qubits, the difference between the two ways is the sum of the vectors
$$ \lvert u \rangle \, \lvert z \rangle \, \lvert s_u \rangle \sum_b c_{u,b,z} \bigl( \lvert b \oplus B(u) \oplus 1 \rangle - \lvert b \oplus B(u) \rangle \bigr) . $$
For different pairs $(u, z)$ these vectors are orthogonal. Here we need that $u$ is still in its place, and this is the reason for the copy. The last sum has a length of at most $2 \sqrt{c_{u,0,z}^2 + c_{u,1,z}^2}$. So the whole difference has a length of at most $2 \sqrt \varepsilon = 2^{1-q}$.

*All questions.* As in the proof of @lem:bqpc-errors we replace one question after the other. Before each replacement the state comes from true questions, so the extra qubits are in their start state. The two last states have a difference of length at most $T \, 2^{1 - q}$, and the probability of acceptance changes by at most $T \, 2^{2 - q}$. With $2^q \geq 32 T$ this is at most $\frac18$. The error is now at most $\frac14$, so $A \in \mathrm{BQP}$.
:::

::: solution exr:bqpc-deutsch-jozsa
(a) Start with $\lvert 0^n \rangle$, apply $H$ to each qubit, ask, apply $H$ to each qubit, and measure. By @eq:bqpc-hadamard-all the word $0^n$ has the amplitude $2^{-n} \sum_x (-1)^{f(x)}$. It is $\pm 1$ if $f$ is constant, and $0$ in the other case. So answer "constant" exactly for the result $0^n$.

(b) After $2^{n-1} + 1$ different questions two different answers show the second case, and equal answers show the first. After $2^{n-1}$ equal answers both cases are possible. So a deterministic algorithm cannot stop earlier for a constant function.

(c) Ask three independent random words, and answer "constant" exactly if the three answers are equal. For a constant $f$ this is right. In the other case each answer is a fair coin, and the three are equal with probability $2 \cdot \frac18 = \frac14$.
:::

::: solution exr:bqpc-bernstein-vazirani
(a) Use the circuit of @exr:bqpc-deutsch-jozsa. The amplitude of $y$ is $2^{-n} \sum_x (-1)^{s \cdot x + x \cdot y} = 2^{-n} \sum_x (-1)^{x \cdot (s \oplus y)}$. This is $1$ for $y = s$, so the result is $s$.

(b) Fix the coins. The algorithm is now deterministic, and it gets one of at most $2^q$ sequences of answers. So it gives at most $2^q$ different results, and it is right for at most $2^q$ of the $2^n$ words $s$. For a uniform $s$ it is right with probability at most $2^{q-n}$. This holds also for random coins. So there is an $s$ for which the probability is at most $2^{q-n}$.
:::

::: solution exr:bqpc-no-message
Let $a_{uv}$ be the amplitudes, with $u$ for Alice and $v$ for Bob. Bob's result $v$ has the probability $\sum_u a_{uv}^2$. This is the square of the length of the vector $(a_{uv})_u$.

(a) Alice's matrix $U$ replaces this vector by $U (a_{uv})_u$, for each $v$. The length stays the same.

(b) Alice gets $u$ with probability $p(u)$. After it Bob gets $v$ with probability $a_{uv}^2 / p(u)$. The sum of the products over all $u$ with $p(u) > 0$ is $\sum_u a_{uv}^2$, since $a_{uv} = 0$ if $p(u) = 0$.
:::

::: solution exr:bqpc-grover
(a) Let $\lvert w \rangle$ be the basis vector of the marked place, and let $\lvert r \rangle$ be the state with equal positive amplitudes at the $N - 1$ other places. Then $\lvert u \rangle = \cos \theta \lvert r \rangle + \sin \theta \lvert w \rangle$. We show that after $t$ steps the state is $\cos \alpha \lvert r \rangle + \sin \alpha \lvert w \rangle$ with $\alpha = (2t+1) \theta$. For $t = 0$ this is true. The question changes the sign of the marked amplitude, so it replaces $\alpha$ by $- \alpha$. The second gate keeps $\lvert u \rangle$ and changes the sign of the vectors orthogonal to it. In our plane this is the reflection in the line with the angle $\theta$, and it replaces $- \alpha$ by $2 \theta + \alpha$. So the angle grows by $2 \theta$. The probability of the marked place is $\sin^2 \alpha$.

(b) Since $\frac{\pi}{4 \theta} - 1 < t \leq \frac{\pi}{4 \theta}$, the angle $(2t+1) \theta$ is between $\frac{\pi}{2} - \theta$ and $\frac{\pi}{2} + \theta$. So the probability is at least $\cos^2 \theta = 1 - \frac1N$. From $\theta \geq \sin \theta = \frac{1}{\sqrt N}$ we get $t \leq \frac{\pi}{4} \sqrt N$.
:::

::: solution exr:bqpc-unknown
(a) Let $\lvert w \rangle$ now be the state with equal amplitudes at the $M$ marked places. The solution of @exr:bqpc-grover carries over, and after $t$ steps a marked place has the probability $\sin^2 ((2t+1) \theta) = \frac12 - \frac12 \cos ((2t+1) \, 2 \theta)$. From $2 \sin \beta \cos ((2t+1) \beta) = \sin ((2t+2) \beta) - \sin (2t \beta)$ we get $\sum_{t=0}^{m-1} \cos ((2t+1) \beta) = \frac{\sin (2 m \beta)}{2 \sin \beta}$. With $\beta = 2 \theta$ the mean over $t$ is the claimed number.

(b) If $m \geq \frac{1}{\sin 2 \theta}$, the probability in (a) is at least $\frac12 - \frac14 = \frac14$. For $M \leq \frac34 N$ we have $\sin 2 \theta = 2 \sqrt{M/N} \sqrt{1 - M/N} \geq \sqrt{M/N} \geq \frac{1}{\sqrt N}$. So $m = \lceil \sqrt N \rceil$ is enough. The algorithm first asks one random place. If this is not marked, it does (a) with this $m$, and it asks the place that it has measured. If $M > \frac34 N$, the first question finds a marked place with probability above $\frac34$. The number of questions is at most $1 + (m - 1) + 1 \leq \sqrt N + 2$.
:::

::: solution exr:bqpc-garbage
(a) Let $f(x) = f(x')$ with $x \neq x'$. The vector $\lvert x \rangle - \lvert x' \rangle$ has the length $\sqrt2$, and the map sends it to $0$. An orthogonal matrix keeps lengths.

(b) At the end, the words are $\lvert y \rangle \lvert f(x) \rangle \lvert x \rangle$. For each $y$ and each $x$ there is one path, with the amplitude $\pm 2^{-n}$. Nothing cancels, since different $x$ give different ends. So each $y$ has the probability $2^n \cdot 4^{-n} = 2^{-n}$, for each $s$. The results say nothing about $s$.
:::

::: solution exr:bqpc-parity
(a) At the start the amplitudes do not depend on $X$. A gate replaces them by linear combinations with constant coefficients, so the degree does not grow. After a question the amplitude of a word with the parts $i$ and $b$ is
$$ (1 - X_i) \, a_{i, b} + X_i \, a_{i, b \oplus 1} , $$
where $a$ are the amplitudes before it. So the degree grows by at most $1$. At the end it is at most $T$. The probability of acceptance is a sum of squares of amplitudes, with degree at most $2T$.

(b) It is enough to take a monomial. It has fewer than $N$ variables, so some $X_i$ does not occur in it. The words $X$ form pairs that differ only in the letter $i$. In each pair the monomial has equal values and the sign is different. So the sum is $0$.

(c) Let $P(X)$ be the probability of the answer "odd". It is at least $\frac23$ for the $2^{N-1}$ odd words $X$, and at most $\frac13$ for the even ones. So the sum in (b) is at most $2^{N-1} (\frac13 - \frac23) < 0$. So the degree of $P$ is at least $N$, and $2T \geq N$.

(d) One question gives $X_i \oplus X_j$: from $\frac{1}{\sqrt2} (\lvert i \rangle + \lvert j \rangle)$ a sign question makes $\frac{1}{\sqrt2} ((-1)^{X_i} \lvert i \rangle + (-1)^{X_j} \lvert j \rangle)$. Up to a common sign this is $\frac{1}{\sqrt2} (\lvert i \rangle + \lvert j \rangle)$ or $\frac{1}{\sqrt2} (\lvert i \rangle - \lvert j \rangle)$. These two states are orthogonal, and a gate sends them to two basis states. Do this for $\lfloor \frac N2 \rfloor$ pairs. If $N$ is odd, one more question gives the last letter.
:::

::: solution exr:bqpc-threshold
(a) Let $g(x) = 4^h + E - O$, with $h \geq 1$ as in the proof of @thm:bqpc-pp. By its first case $g(x)$ is the number of the words $(y, y', c)$ that a machine accepts in polynomial time, so $g \in \mathrm{\#P}$. The deterministic machine writes $Q_n$, computes $h$ and asks for $g(x)$. By @eq:bqpc-pairs the probability of the result $1$ is $2^{-h} (g(x) - 4^h)$. It accepts if this is above $\frac12$.

(b) Let $A$ be in the new class. The proof of @thm:bqpc-pp uses only that $x \in A$ exactly if the probability is above $\frac12$. So $A \in \mathrm{PP}$. For the other direction let $M$ be a machine as in @def:bppr-classes for $A \in \mathrm{PP}$. The circuit in the proof of @thm:bqpc-bpp gives the result $1$ with the probability $\Pr[M(x) \text{ accepts}]$. This is above $\frac12$ exactly if $x \in A$.
:::

::: solution exr:bqpc-space
Add empty layers until the number of layers is $2^K$ with $K = \lceil \log d \rceil$. For a segment of $2^k$ layers that begins at a multiple of $2^k$ let $G$ be its matrix, with the entries $G_{zx}$. We compute approximate entries $G'_{zx}$ with $b$ binary digits after the point.

*The recursion.* For $k = 0$ the entry is a product of entries of the gates of one layer. It is $0$ or $\pm 2^{-j/2}$ for some $j \leq n$, and we round it with an error of at most $2^{-b}$. For $k \geq 1$ let $G = L F$, with the first half $F$ and the second half $L$. The machine goes through all words $w \in \{0, 1\}^n$, computes $L'_{zw}$ and $F'_{wx}$ one after the other, and adds their product, rounded with an error of at most $2^{-b}$, to a sum.

*The errors.* A matrix with $2^n$ rows and columns and with entries of absolute value at most $\eta$ has a norm of at most $2^n \eta$. Let $\varrho = 4^n 2^{-b}$, and let $e_k$ be the largest norm of $G' - G$ for segments of $2^k$ layers. Then $e_0 \leq 2^n 2^{-b} \leq \varrho$. For $k \geq 1$ the rounding adds an error matrix with entries of at most $2^n 2^{-b}$, so with a norm of at most $\varrho$. We have $L' F' - L F = (L' - L) F' + L (F' - F)$ and $\lVert F' \rVert \leq 1 + e_{k-1}$. So as long as $e_{k-1} \leq 1$,
$$ e_k \leq e_{k-1} (1 + e_{k-1}) + e_{k-1} + \varrho \leq 3 e_{k-1} + \varrho . $$
By induction $e_k \leq \bigl( \frac32 \cdot 3^k - \frac12 \bigr) \varrho$. Since $3^K < 3 \cdot 3^{\log d} \leq 3 d^2$, the choice $b = 2n + 2 \lceil \log d \rceil + 9$ gives $e_K \leq \frac{9}{2} \, d^2 \, 4^n \, 2^{-b} < \frac{1}{100}$.

*The decision.* For the start word $x$ the approximate last vector differs from the true one by at most $\frac{1}{100}$. The machine adds the squares of its entries for all $z$ with the output letter $1$. As in @lem:bqpc-errors the error is at most $\frac{1}{100} (2 + \frac{1}{100})$. The rounding of $2^n$ squares to $b$ digits adds at most $2^{n-b} < \frac{1}{100}$. So the machine can compare the sum with $\frac12$.

*Space.* Each level of the recursion keeps $z$, $x$, $w$, the number of the segment, a sum and one factor, in $O(n + b + \log d) = O(n + \log d)$ cells. There are $K + 1$ levels. A layer is read from the input with counters of $O(\log (nd))$ cells. With $\log d \leq n$ the space is $O(n \log d)$.

*Time.* A computation at the level $k$ calls $2^{n+1}$ computations at the level $k - 1$. So there are at most $2^{(n+1) K}$ calls at the level $0$, and as $K \leq 2 \log d$, this is at most $d^{2 (n+1)}$. Each takes a time polynomial in $n$ and $d$. For the last sum we need $2^n \leq d^n$ entries. Together this is $d^{O(n)}$, because $d \geq 2$.
:::

::: solution exr:bqpc-random-circuit
(a) The length is $1$ up to rounding. The largest $p_x$ is $0.012032$, about twelve times the mean $\frac{1}{1024}$, and $\sum_x p_x^2 = 0.003043$. The test `TestRandomCircuit` checks these numbers.

(b) From $g_i = |g| \, a_i$ and the independence we get $\mathbb{E}[g_i^4] = \mathbb{E}[|g|^4] \, \mathbb{E}[a_i^4]$. The left side is $3$. Further, $\mathbb{E}[|g|^4] = \sum_{i, j} \mathbb{E}[g_i^2 g_j^2] = 3 N + N (N-1) = N (N + 2)$. So the mean of $\sum a_i^4$ is $\frac{3}{N+2}$. For $N = 1024$ this is $0.002924$. The random circuit gives a number close to it, and a uniform distribution would give $\frac{1}{1024} = 0.000977$.
:::

::: solution exr:bqpc-lean
The step `dot` is @eq:bqpc-product-dot, and `keep` says that a unitary matrix keeps the scalar product. Then `h` is the equation $s = s^2$, where $s$ is the scalar product `star ψ ⬝ᵥ φ`.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.UnitaryGroup

open Matrix

variable {m : Type*} [Fintype m] [DecidableEq m]

/-- The product of two vectors, as a vector on pairs. -/
def tens (u v : m → ℂ) : m × m → ℂ := fun p => u p.1 * v p.2

theorem mul_unitary {U V : Matrix m m ℂ} (hU : U ∈ unitaryGroup m ℂ)
    (hV : V ∈ unitaryGroup m ℂ) : U * V ∈ unitaryGroup m ℂ := by
  rw [mem_unitaryGroup_iff'] at *
  rw [star_mul, mul_assoc, ← mul_assoc (star U), hU, one_mul, hV]

theorem no_cloning {U : Matrix (m × m) (m × m) ℂ} (hU : U ∈ unitaryGroup (m × m) ℂ)
    {e ψ φ : m → ℂ} (he : star e ⬝ᵥ e = 1)
    (hψ : U *ᵥ tens ψ e = tens ψ ψ) (hφ : U *ᵥ tens φ e = tens φ φ) :
    star ψ ⬝ᵥ φ = 0 ∨ star ψ ⬝ᵥ φ = 1 := by
  have dot (a b c d : m → ℂ) :
      star (tens a b) ⬝ᵥ tens c d = (star a ⬝ᵥ c) * (star b ⬝ᵥ d) := by
    simp only [tens, dotProduct, Fintype.sum_prod_type, Finset.sum_mul_sum, Pi.star_apply,
      star_mul']
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  have keep (x y : m × m → ℂ) : star (U *ᵥ x) ⬝ᵥ (U *ᵥ y) = star x ⬝ᵥ y := by
    rw [star_mulVec, dotProduct_mulVec, vecMul_vecMul, ← star_eq_conjTranspose,
      mem_unitaryGroup_iff'.1 hU, vecMul_one]
  have h := keep (tens ψ e) (tens φ e)
  rw [hψ, hφ, dot, dot, he, mul_one] at h
  exact IsIdempotentElem.iff_eq_zero_or_one.1 h
```
:::
