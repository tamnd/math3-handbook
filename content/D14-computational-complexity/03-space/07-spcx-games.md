---
title: Games
---

A quantified formula is a game. Two players, E and A, give values to the variables, in the order $x_1, x_2, \dots, x_n$. The player E chooses the value of each variable with $\exists$, and A chooses the value of each variable with $\forall$. At the end E wins if $\varphi$ is true, and A wins if $\varphi$ is false.

A player *has a winning plan* if the player can win for all moves of the other one. E has a winning plan exactly if the formula is true. For $n = 0$ this is the rule of the game. For $\exists x_1$, E can win exactly if some value of $x_1$ leaves a game that E can win. For $\forall x_1$, both values must leave such a game. So the claim follows by induction on $n$. In the same way, A has a winning plan exactly if the formula is false.

In $\forall x \, \exists y \, (x \neq y)$ the player A moves first, and E answers with the other value and wins. In $\exists y \, \forall x \, (x \neq y)$ the player E must move first, and then A wins with $x = y$.

So the question who can win such a game is PSPACE-complete, by @thm:spcx-tqbf. Many games of a different kind are as hard as this one.

## Geography

In a game for children, one player says the name of a place. The next name must start with the last letter of the name before: Hanoi, Istanbul, London, Nairobi. No name can be used twice. The first player who finds no name loses.

::: definition def:spcx-geography (Generalized geography) {lean="none: Mathlib has no such game"}
Let $G$ be a finite directed graph and $s$ a vertex. A token stands on $s$, and $s$ is *visited*. Two players, I and II, move in turn, and I begins. A move takes the token along an edge to a vertex that is not yet visited, and this vertex is then visited. A player who cannot move loses. [[generalized-geography|**Generalized geography**]] is the set of all $\langle G, s \rangle$ for which I has a winning plan.
:::

::: theorem thm:spcx-geography (Geography is PSPACE-complete) {lean="none: Mathlib has no space classes"}
Generalized geography is PSPACE-complete.
:::

The proof changes a formula into a graph. For each variable there is a diamond, and the choice of a side is the choice of a value. Look at @fig:spcx-geography first.

::: figure fig:spcx-geography {fig=d14-spcx-geography width=1}
The graph for $\exists z \, \forall x \, \exists y \, (x \vee y) \wedge (\neg x \vee \neg y)$. In each diamond, the upper way gives the value $1$ and the lower way the value $0$. At a white vertex I moves, and at a gray vertex II moves. From each literal an edge leads back to the vertex for its truth. The dark edges are a game in which II takes $x = 1$ and I answers $y = 0$.
:::

::: proof
*It is in $\mathrm{PSPACE}$.* A machine finds by recursion if the player whose turn it is has a winning plan. It tries each vertex to which the token can move. For each one it asks the same question for the other player. The answer is yes if the other player has no winning plan after some move. A game has at most as many moves as $G$ has vertices. So the machine keeps the list of the vertices of the present game, and this list is no longer than the input, up to a constant factor. The same cells are used for one move after the other.

*The graph of a formula.* By @cor:spcx-tqbf-cnf we start from $\exists x_1 \, \forall x_2 \dots \exists x_n \, \varphi$ with $n$ odd and clauses $K_1, \dots, K_r$ of one to three literals. The graph has these vertices and edges.

- For each variable $x_i$ a *diamond*: the vertices $a_i, t_i, f_i, b_i$ and the edges $a_i \to t_i$, $a_i \to f_i$, $t_i \to b_i$, $f_i \to b_i$. For $i < n$ there is an edge $b_i \to a_{i+1}$.
- A vertex $c$ with the edge $b_n \to c$, and for each clause $K_j$ a vertex $c_j$ with the edge $c \to c_j$.
- For each literal in each clause $K_j$ a vertex $\ell$ of its own, with the edge $c_j \to \ell$. If the literal is $x_i$, there is an edge $\ell \to t_i$. If it is $\neg x_i$, there is an edge $\ell \to f_i$.

The start is $s = a_1$. No two edges have the same start and the same end, since each literal in each clause has its own vertex.

*Whose turn is it?* From $a_i$ to $a_{i+1}$ there are three edges. So I moves at $a_1$, II at $a_2$, I at $a_3$, and so on: I moves at $a_i$ if $x_i$ has the quantifier $\exists$, and II if it has $\forall$. At $t_i$ and $f_i$ it is the turn of the other player, who has only one move, to $b_i$. At $b_i$ it is again the turn of the player of $a_i$, and there is again only one move. Since $n$ is odd, I moves at $a_n$ and $b_n$, and II moves at $c$. Then I moves at each $c_j$, and II moves at each literal $\ell$.

*The end of the game.* The first part of the game fixes values: put $x_i = 1$ if the token goes through $t_i$, and $x_i = 0$ if it goes through $f_i$. All vertices up to $c$ in this part are new, so nobody loses there. Then II chooses a clause $K_j$, and I chooses a literal $\ell$ of $K_j$. Suppose that $\ell$ is $x_i$. The case of $\neg x_i$ is the same with $f_i$ in place of $t_i$.

- If $\ell$ is true, then $x_i = 1$, and $t_i$ is visited. This is the only vertex to which an edge from $\ell$ leads. So II cannot move, and I wins.
- If $\ell$ is false, then $t_i$ is not visited, and II moves to it. The only edge from $t_i$ goes to $b_i$, which is visited. So I cannot move, and II wins.

So after the values are fixed, I can win exactly if each clause has a true literal, which means that $\varphi$ is true. By the first part of this section, I has a winning plan exactly if the formula is true.

The graph has at most $4n + 1 + 4r$ vertices, and a machine writes it in polynomial time.
:::

::: example ex:spcx-geography (The formula with two variables)
To give $\forall x \, \exists y \, (x \neq y)$ the right shape, we put $\exists z$ in front, with a variable $z$ that occurs in no clause. The two clauses are $x \vee y$ and $\neg x \vee \neg y$. So the graph of @fig:spcx-geography has $3$ diamonds with $12$ vertices, then $c$, two clauses and four literals, together $19$ vertices. It has $25$ edges.

Suppose that II chooses $x = 1$. Then I chooses $y = 0$. At $c$ II can take the clause $x \vee y$. I takes the literal $x$, its edge goes to the vertex $t$ of $x$, which is visited, and II loses. If II takes $\neg x \vee \neg y$, then I takes $\neg y$. A program that searches all games confirms that I has a winning plan. For the formula $\exists y \, \forall x \, \exists z \, (x \neq y)$ the same program finds that II has one.
:::

For board games on a board of fixed size there are only finitely many positions, and complexity theory has nothing to say. So one looks at boards with $n \times n$ fields and asks who can win from a given position. D. Lichtenstein and M. Sipser proved that this problem is PSPACE-hard for the game of Go [@lichtensteinsipser1980]. For chess on large boards a game can be exponentially long. A. S. Fraenkel and D. Lichtenstein proved that the problem is EXP-complete [@fraenkellichtenstein1981]. So by @cor:tihi-p-exp no algorithm solves it in polynomial time. We do not prove these two results.

Why do games lead to $\mathrm{PSPACE}$ and formulas like those of SAT to $\mathrm{NP}$? A solution of a puzzle is one list of moves. A winning plan must have an answer to each move of the other player, so it is a tree, and a tree can be exponentially large. Chapter 4 studies what lies between: games with a fixed number of moves.

::: check chk:spcx-games
1. A graph has only the edges $s \to u$, $u \to v$ and $s \to v$. Who wins?
2. In the proof, what goes wrong if a literal $x_i$ in $K_j$ gives an edge from $c_j$ directly to $t_i$?
3. Why must the players in the proof be in the right order at $c$, and which part of the normal form makes sure of it?
:::
