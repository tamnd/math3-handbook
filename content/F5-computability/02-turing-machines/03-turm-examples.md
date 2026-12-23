---
title: Examples and space-time diagrams
---

A Turing machine is written as a table, but its runs are easier to see as pictures. This section runs three machines, one that adds $1$ in binary, one that copies a word and one that decides the palindromes. It draws their runs as space-time diagrams, and it counts their steps.

## The successor in binary

The machine Succ has the states $\mathit{right}$, $\mathit{carry}$, $\mathit{back}$ and $h$, the start state $\mathit{right}$, and nine rows:

$$ \begin{array}{lll} \mathit{right}, 0 \mapsto 0, \mathrm{R}, \mathit{right} & \mathit{carry}, 1 \mapsto 0, \mathrm{L}, \mathit{carry} & \mathit{back}, 0 \mapsto 0, \mathrm{L}, \mathit{back} \\ \mathit{right}, 1 \mapsto 1, \mathrm{R}, \mathit{right} & \mathit{carry}, 0 \mapsto 1, \mathrm{L}, \mathit{back} & \mathit{back}, 1 \mapsto 1, \mathrm{L}, \mathit{back} \\ \mathit{right}, \sqcup \mapsto \sqcup, \mathrm{L}, \mathit{carry} & \mathit{carry}, \sqcup \mapsto 1, \mathrm{L}, \mathit{back} & \mathit{back}, \sqcup \mapsto \sqcup, \mathrm{R}, h \end{array} $$ {#eq:turm-succ}

::: proposition prop:turm-binary-successor (Successor in binary) {lean="none: the proof follows the runs of the machine on every input, and it is long"}
Let $w$ be a word of length $n \ge 1$ over $\{ 0, 1 \}$, the binary numeral of a number $x$, perhaps with leading zeros. The run of Succ on $w$ halts with the head on the first symbol of the binary numeral of $x + 1$, of length $n$, or of length $n + 1$ when $w = 1^n$, and with every other cell blank. It takes $2n + 2$ steps, or $2n + 3$ when $w = 1^n$.
:::

::: proof
Write $w = u\,0\,1^s$ with $0 \le s < n$, or $w = 1^n$. In the state $\mathit{right}$ the machine passes the $n$ symbols in $n$ steps and turns on the blank in one more, so after $n + 1$ steps it is in $\mathit{carry}$ on the last symbol. In $\mathit{carry}$ each $1$ becomes $0$, one step each, which is the carry of school addition: $x$ ends in $s$ ones, and $x + 1$ ends in $s$ zeros. If $w = u\,0\,1^s$, the next step turns the $0$ into $1$, and the numeral is now $u\,1\,0^s$, the numeral of $x + 1$. The head is then on the last symbol of $u$, and $\mathit{back}$ walks over the $|u| = n - s - 1$ symbols of $u$ and turns on the blank, $n - s$ steps. The total is $(n + 1) + (s + 1) + (n - s) = 2n + 2$. If $w = 1^n$, the $n$ ones become zeros, the blank left of them becomes $1$, the numeral is $1\,0^n$, and $\mathit{back}$ turns at once on the next blank: $(n + 1) + (n + 1) + 1 = 2n + 3$ steps.
:::

On $1011$, eleven, the run takes $2 \cdot 4 + 2 = 10$ steps and leaves $1100$, twelve, as @fig:turm-opening shows. Its configurations are
$$ \mathit{right}\,1011,\ 1\,\mathit{right}\,011,\ 10\,\mathit{right}\,11,\ \dots,\ 1011\,\mathit{right}\,\sqcup,\ 101\,\mathit{carry}\,1,\ \dots,\ \mathit{back}\,\sqcup 1100,\ h\,1100 . $$
The test `TestPrint` of the package prints the whole trace and the diagram. The steps of Succ grow linearly with the length of the input, that is, linear in $\log x$. A machine that adds $1$ in unary needs only one walk to the end, but the word for $x$ in unary has length $x$, exponentially longer than its numeral.

## Space-time diagrams

A configuration is a row of cells with a head over one of them, so a run is a list of rows. Drawing them one under the other, with time going down the page, gives a **space-time diagram**. Row $t$ is the tape after $t$ steps, with the cell under the head marked and the state beside the row. @fig:turm-opening is the space-time diagram of Succ on $1011$. The path of the head through the diagram shows the plan of the machine at a glance: right to the end, left with the carry, left to the start.

A diagram also shows the cost of a run. Its height is the number of steps, and its width is the number of cells that the run visits. @fig:turm-copy is the diagram of the machine Copy, which turns a word $w$ over $\{ 0, 1 \}$ into $w \sqcup w$. In each round it marks the next symbol of $w$ by $X$ for $0$ or $Y$ for $1$, and carries the symbol in its state to the end of the copy. It writes the symbol there and walks back to the mark, which it restores. Each round crosses the gap between the word and its copy twice, so the head zigzags across the diagram, and each round on a word of length $n$ costs $2n + 3$ steps. With $n$ rounds and a walk back at the end, the run takes $2(n + 1)^2$ steps (@exr:turm-copy-count).

::: figure fig:turm-copy {fig=f5-turm-copy width=1.0}
The space-time diagram of Copy on $011$, in two columns: steps $0$ to $16$ and $17$ to $32$. Each round starts in $q_0$, at rows $0$, $9$ and $18$, marks a symbol of $w$ with $X$ or $Y$ and carries it right past the gap. It writes the symbol at the end of the copy, walks back and restores the mark. The run halts after $32 = 2 (3 + 1)^2$ steps with $011 \sqcup 011$, the head on the first symbol.
:::

## The palindromes

A palindrome is a word that reads the same backwards, as $0110$ or $10101$. To decide whether a word is one, the machine Pal compares its first and last symbols, erases both, and goes on with the word that is left. @fig:turm-state-diagram draws its table as a state diagram: a circle for each state and an arrow for each row, labelled $a / b, D$ for "read $a$, write $b$, move $D$".

::: figure fig:turm-state-diagram {fig=f5-turm-state-diagram width=1.0}
The state diagram of Pal. In $q_0$ the machine erases the first symbol and remembers it in the state $r_0$ or $r_1$, which walk right to the end. In $t_0$ or $t_1$ it compares the last symbol: on a match it erases it and walks back in $b$, and on a mismatch it erases the rest in $x$ and writes $0$. When no symbol is left, it writes $1$. The state $f$ moves the head onto the answer and enters the halting state $h$.
:::

::: proposition prop:turm-palindromes (The palindromes are decidable) {lean="none: the proof follows the runs of the machine on every input, and it is long"}
On every word $w$ over $\{ 0, 1 \}$ the machine Pal halts with $1$ under the head if $w$ is a palindrome, with $0$ if it is not, and with every other cell blank. On a word of length $n$ the run takes at most $\frac{(n + 1)(n + 2)}{2} + 1$ steps, with equality when $w$ is a palindrome.
:::

::: proof
Let $T(m)$ be the number of steps from the state $q_0$ on the first symbol of a word of length $m$, with blanks on both sides, until the halt. If $m = 0$, the machine writes $1$ and halts in $2$ steps. If $m = 1$, it erases the symbol, turns, writes $1$ on the blank and halts, in $4$ steps. A palindrome of length $0$ or $1$ is accepted.

Let $m \ge 2$ and $w = a\,u\,c$. The machine erases $a$, walks over the $m - 1$ symbols $u\,c$, turns on the blank, and reads $c$ in the state $t_a$, $m + 1$ steps. If $c = a$, it erases $c$, walks left over $u$ and turns on the blank, $m$ more steps, and it is in $q_0$ on the first symbol of $u$. So $T(m) = 2m + 1 + T(m - 2)$, and $w$ is accepted exactly when $u$ is, which is right, since $w$ is a palindrome exactly when $a = c$ and $u$ is a palindrome. If $c \ne a$, the machine erases $c$ and the $m - 2$ symbols of $u$ in the state $x$, writes $0$ on the blank and halts, in $m + 1$ more steps, and $w$ is rejected, rightly. Then $T(m) = 2m + 2 \le 2m + 1 + T(m - 2)$.

The values $T(0) = 2$, $T(1) = 4$ and $T(m) = 2m + 1 + T(m - 2)$ for palindromes give $T(n) = \frac{(n + 1)(n + 2)}{2} + 1$ by induction, since $\frac{(n + 1)(n + 2)}{2} - \frac{(n - 1) n}{2} = 2n + 1$. The other words take fewer steps.
:::

So Pal decides the palindromes in about $n^2/2$ steps: on $0^{40}$ it takes $862$ steps. The square comes from the walks: each round crosses what is left of the word twice. One cannot do much better with one tape. Hennie proved that every machine with one tape that decides the palindromes takes of the order of $n^2$ steps on some words of length $n$ [@hennie1965]. With a second tape the square goes away, as @sec:turm-variants shows.

::: check chk:turm-examples
1. How many steps does Succ take on $0111$ and on $111$? What does it leave on the tape?
2. Draw the first six rows of the space-time diagram of Pal on $0110$.
3. On which words of length $5$ does Pal take the fewest steps, and how many?
:::
