---
title: Integer programs and their hull
---

Draw the 25 whole points of @ex:tuni-plane on squared paper and put a rubber band around them. What does it look like? @fig:tuni-hull shows the answer. The band has the corners $(0, 0)$, $(6, 0)$, $(3, 3)$ and $(0, 5)$. If we knew this polygon from the start, the simplex method would find the best whole point, because all corners are whole.

::: figure fig:tuni-hull {fig=c7-tuni-hull width=0.62}
The polygon of the workshop has a dashed border and a corner that is not whole. The dark polygon with the solid border is the hull of the 25 whole points. The value $5x + 8y$ is largest at the square for the light polygon, and at the point $(0, 5)$ for the dark one.
:::

## The definition

::: definition def:tuni-integer-program (Integer linear program) {lean="none: Mathlib has no linear programs over the integers"}
Let $A$ be a rational $m \times n$ matrix, $b$ a rational column and $c$ a rational row. An **integer linear program** is the problem
$$ \max cx \quad \text{subject to} \quad Ax \le b, \quad x \in \mathbb{Z}^n . $$ {#eq:tuni-ip}
If the unknowns may only have the values 0 and 1, it is a *0/1 program*. The [[linear-program]] without the condition $x \in \mathbb{Z}^n$ is its *linear relaxation*. We write $\operatorname{opt}$ for the value of @eq:tuni-ip and $\operatorname{lp}$ for the value of the relaxation, if they exist.
:::

A minimum, equations and bounds are allowed too, since we can rewrite them as such rows. A 0/1 program is an integer program with the extra rows $0 \le x_j \le 1$. If only some of the unknowns must be whole, one speaks of a *mixed* integer program. We do not need them here.

The linear relaxation is a relaxation in the sense of @def:gopt-relaxation, so $\operatorname{opt} \le \operatorname{lp}$. For the workshop this is $40 \le 41.25$. If $c$ has integer entries, then $\operatorname{opt}$ is an integer, and so $\operatorname{opt} \le \lfloor \operatorname{lp} \rfloor$. Here this gives 41.

Three cases show what can happen:

- The relaxation has no solution. Then the integer program has none.
- The relaxation has solutions, but none of them is whole. An example is $\frac14 \le x \le \frac34$.
- Both have solutions, and the two values can be far apart. @exr:tuni-ratio asks for a program whose ratio $\operatorname{lp} / \operatorname{opt}$ is as large as you want.

## The integer hull

::: definition def:tuni-integer-hull (Integer hull) {lean="none: Mathlib has convex hulls, but no integer hull of a polyhedron"}
Let $P \subseteq \mathbb{R}^n$ be a [[polyhedron]]. The **integer hull** of $P$ is the convex hull of its integer points,
$$ P_I = \operatorname{conv} (P \cap \mathbb{Z}^n) . $$
:::

::: proposition prop:tuni-integer-hull (The integer hull of a bounded polyhedron) {lean="none: a short consequence of the proposition on hulls of finite sets"}
Let $P \subseteq \mathbb{R}^n$ be a bounded polyhedron. Then $P_I$ is a polytope, and all its corners are integer points of $P$. If $P$ contains an integer point, then for each row $c$
$$ \max \{cx : x \in P \cap \mathbb{Z}^n\} = \max \{cx : x \in P_I\} . $$
Moreover $P$ is an integral polyhedron if and only if $P = P_I$.
:::

::: proof
A bounded set contains only finitely many integer points. So $P_I$ is the hull of a finite set, which is a polytope. A corner of the hull of a set is a point of this set. The equation is @prop:pldy-linear-over-hull.

A bounded polyhedron is the hull of its corners (@prop:cvxs-minkowski-weyl-bounded), and its minimal faces are its corners (@thm:pldy-faces). If $P$ is integral, all corners are integer points, so $P \subseteq P_I$. The other inclusion always holds, since $P$ is convex. If $P = P_I$, then the corners of $P$ are the corners of $P_I$, and these are integer points. If $P$ is empty, both sides of the claim are true.
:::

So an integer program over a bounded polyhedron *is* a linear program, over another polyhedron. The difficulty has moved: we need the inequalities of $P_I$. For the workshop one new inequality is enough. The line through $(0, 5)$ and $(3, 3)$ is $2x + 3y = 15$, and
$$ P_I = \{(x, y) : x, y \ge 0, \ x + y \le 6, \ 2x + 3y \le 15\} . $$
For other problems there are a great many inequalities. The hull of the matchings of a complete graph is of this kind (@thm:mpol-matching-polytope), and for that hull we know all inequalities. In most cases nobody knows them.

What happens without a bound? For a *rational* polyhedron, that is, with rational $A$ and $b$, the integer hull is always a polyhedron. We state this without proof [@meyer1974; @schrijver1986, Chapter 16]. For irrational data it can fail.

::: example ex:tuni-irrational (A hull that is not a polyhedron)
Let $P = \{(x, y) : x \ge 1, \ 0 \le y \le \sqrt2\, x\}$. The pairs $(x, y) = (1, 1)$, $(5, 7)$, $(29, 41)$ satisfy $y^2 = 2x^2 - 1$. If $(x, y)$ satisfies this equation, so does $(3x + 2y, 4x + 3y)$. Hence there are infinitely many such pairs. They are in $P$, and for them $\sqrt2\, x - y = 1/(\sqrt2\, x + y)$, which goes to 0. No integer point is on the line. Suppose that $P_I$ is a polyhedron, and consider the function $y - \sqrt2\, x$. It is negative at each integer point, so it is negative on $P_I$. But on the integer points it comes as close to 0 as we want. So it is bounded on $P_I$ and has no maximum there. By @cor:pldy-optimal-face this cannot happen for a polyhedron.
:::

We avoid this trouble in the whole chapter: the polyhedra are bounded or their data are rational.

## Hard already with zeros and ones

How hard is it to decide if an integer program has a solution at all? Take the formula
$$ (u \lor v \lor \lnot w) \land (\lnot u \lor w) . $$
Give each variable an unknown with the value 1 for "true" and 0 for "false". The first clause is true exactly if $x_u + x_v + (1 - x_w) \ge 1$, and the second one exactly if $(1 - x_u) + x_w \ge 1$. So a clause is an inequality.

::: proposition prop:tuni-binary-np-complete (0/1 programs are NP-complete) {lean="none: Mathlib has no NP-completeness"}
The input is a matrix $A$ with entries $0, 1, -1$ and an integer column $b$. The question "Is there a vector $x \in \{0, 1\}^n$ with $Ax \le b$?" is NP-complete.
:::

::: proof
*In NP.* The certificate is the vector $x$. It has $n$ entries 0 or 1. The test computes $Ax$ with at most $mn$ additions and compares it with $b$. So the time is polynomial in the size of the input (@def:npc-class-np).

*NP-hard.* We reduce CNF-SAT, which is NP-complete (@thm:ckl-cook-levin). Let a formula have the variables $u_1, \dots, u_n$ and the clauses $C_1, \dots, C_m$. Delete each second copy of a literal in a clause, and delete each clause that contains a variable and its negation. Such a clause is always true. For each clause $C_i$ that is left let $S_i$ be the set of the variables that occur without a negation, and $N_i$ the set of those that occur with it. The two sets are disjoint. Take the inequality
$$ \sum_{j \in S_i} x_j + \sum_{j \in N_i} (1 - x_j) \ge 1, \quad \text{that is,} \quad -\sum_{j \in S_i} x_j + \sum_{j \in N_i} x_j \le \lvert N_i \rvert - 1 . $$
All entries of the matrix are 0, 1 or $-1$, and the right sides are integers from $-1$ to $n - 1$. For $x \in \{0, 1\}^n$ the left side of the first form counts the true literals of $C_i$. So $x$ satisfies all inequalities if and only if the assignment satisfies the formula. An empty clause gives $0 \le -1$, and this is right, since no assignment satisfies it. If no clause is left, each $x$ is a solution. The construction takes polynomial time.
:::

So for general integer programs we expect no polynomial algorithm. The number of the unknowns is the reason. If $n$ is fixed, an algorithm of Lenstra solves the problem in polynomial time [@lenstra1983]. We state this without proof.

The same question for rational $x$ with $0 \le x \le 1$ is a linear program, and it has a good characterization (@prop:gopt-lp-certificate). For the formula above the relaxation always has the solution $x = (\frac12, \frac12, \frac12)$, because each clause has at least two literals. It tells us nothing about the formula.

::: pitfall pit:tuni-integer-hull (Whole points inside, corners outside)
The integer hull of $P$ is not what we get when we round the corners of $P$. The polygon of the workshop has the corners $(0, 0)$, $(6, 0)$, $(\frac94, \frac{15}{4})$ and $(0, 5)$. The corner $(3, 3)$ of the hull is on an edge of the polygon, but it is not close to a corner that has to be rounded.
:::

::: check chk:tuni-integer-program
1. Let $P = \{x \in \mathbb{R} : \frac12 \le x \le \frac{7}{2}\}$. What is $P_I$? For which $c$ are the values of $cx$ on $P$ and on $P_I$ equal?
2. Which inequalities does the clause $(\lnot u \lor \lnot v \lor \lnot w)$ give?
3. Why is $\operatorname{opt} \le \lfloor \operatorname{lp} \rfloor$ false for the row $c = (\frac12, 1)$?
4. For which clauses does the point with all entries $\frac12$ violate the inequality?
:::
