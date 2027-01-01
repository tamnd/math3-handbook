---
title: Where clones go
---

The polymorphisms of a finite structure decide how hard its constraint problems are. This section explains the statement in words, with the theorems of Bulatov and of Zhuk. It proves two small facts on the way: polymorphisms combine solutions, and cyclic and Siggers operations are Taylor operations.

## Constraint problems

Let $A$ be a finite set. A *constraint language* on $A$ is a finite set $\Gamma$ of relations on $A$. An *instance* of the problem $\operatorname{CSP}(\Gamma)$ consists of a finite set $V$ of variables and a finite set of constraints. A constraint is a pair $(x, \rho)$ with $\rho \in \Gamma$ of arity $k$ and $x = (x_1, \dots, x_k) \in V^k$. A *solution* is a map $s \colon V \to A$ with $(s(x_1), \dots, s(x_k)) \in \rho$ for each constraint $(x, \rho)$. The problem $\operatorname{CSP}(\Gamma)$ asks whether a given instance has a solution. Barto, Krokhin and Willard give these definitions [@bartokrokhinwillard2017, Definitions 1 and 2, p. 3].

For example, let $\Gamma = \{\neq\}$ on $A = \{0, 1, 2\}$. An instance is a graph: the variables are its vertices, and each constraint $((u, v), \neq)$ is an edge. A solution colours the vertices with three colours so that the ends of each edge differ. So $\operatorname{CSP}(\{\neq\})$ on three elements is the problem of $3$-colouring a graph. On $\{0, 1\}$, it is the problem of $2$-colouring.

::: lemma lem:cln-solutions (Polymorphisms combine solutions) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $\Gamma$ be a constraint language on $A$, and let $f \in \operatorname{Pol} \Gamma$ be $n$-ary. Let $s_1, \dots, s_n$ be solutions of one instance of $\operatorname{CSP}(\Gamma)$. Then the map $s(v) = f(s_1(v), \dots, s_n(v))$ is a solution of the instance.
:::

::: proof
Let $(x, \rho)$ be a constraint, with $x = (x_1, \dots, x_k)$. Write the $n$ tuples $(s_i(x_1), \dots, s_i(x_k)) \in \rho$ as the rows of a matrix. By @eq:cln-columns, $f$ applied to these rows gives $(s(x_1), \dots, s(x_k))$. This tuple lies in $\rho$, since $f$ preserves $\rho$.
:::

So the polymorphisms of $\Gamma$ act on the set of solutions of each instance. Barto, Krokhin and Willard describe how much of the problem they control. The complexity of $\operatorname{CSP}(\Gamma)$, up to logspace reductions, depends only on the finite sets of height-one identities that hold in $\operatorname{Pol} \Gamma$ [@bartokrokhinwillard2017, p. 17]. Here the height-one identities of @def:cln-height-one and the minion homomorphisms of @def:cln-minion-hom enter the study of algorithms.

Barto, Krokhin and Willard call an operation of arity at least $2$ a Taylor operation when it satisfies the identities of @def:cln-taylor-term other than idempotency [@bartokrokhinwillard2017, Definition 39, p. 17]. If $\operatorname{Pol} \Gamma$ contains no such operation, then $\operatorname{CSP}(\Gamma)$ is NP-complete [@bartokrokhinwillard2017, Corollary 42, p. 18]. Their Conjecture 43, the algebraic dichotomy conjecture, says that otherwise $\operatorname{CSP}(\Gamma)$ can be solved in polynomial time [@bartokrokhinwillard2017, p. 18]. In their text it was still a conjecture. Barto and Kozik state the hardness half for finite cores, with idempotent polymorphisms, as a theorem of Bulatov, Jeavons and Krokhin [@bartokozik2012, Theorem 1.4, p. 6]. This book did not open the paper of Bulatov, Jeavons and Krokhin.

Two proofs of the conjecture appeared. Bulatov proved the dichotomy: for each finite constraint language $\Gamma$ on a finite set, $\operatorname{CSP}(\Gamma)$ is solvable in polynomial time or NP-complete [@bulatov2017, Theorem 1, p. 4]. Zhuk proved it in a form with an explicit criterion [@zhuk2020, Theorem 1.4, p. 3]. Let $\Gamma$ be a finite set of relations on a finite set $A$. Then $\operatorname{CSP}(\Gamma)$ can be solved in polynomial time if some weak near-unanimity operation preserves $\Gamma$, and it is NP-complete otherwise. Zhuk defines a weak near-unanimity operation $w$ by the identities
$$ w(y, x, \dots, x) \approx w(x, y, x, \dots, x) \approx \dots \approx w(x, \dots, x, y) $$ {#eq:cln-wnu}
[@zhuk2020, p. 2]. As in the proof of @thm:cln-bjk, we read them for arities $k \geq 2$. This book states these theorems without proofs.

::: example ex:cln-two-colouring (Two colours)
Let $A = \{0, 1\}$ and $\Gamma = \{\neq\}$. The majority operation preserves $\neq$: if $b_i = 1 - a_i$ for $i = 1, 2, 3$, then $\operatorname{maj}(b_1, b_2, b_3) = 1 - \operatorname{maj}(a_1, a_2, a_3)$. It satisfies @eq:cln-wnu for $k = 3$, since each side has the value $x$. So Zhuk's theorem puts $2$-colouring in polynomial time. A direct algorithm is also easy: give one vertex of each connected component the colour $0$, spread the colours along the edges, and check each edge at the end. By @lem:cln-solutions, the majority of three $2$-colourings of a graph is again a $2$-colouring.
:::

## Weak near-unanimity, cyclic and Siggers operations

Three kinds of height-one identities appear in these theorems. Let $k \geq 2$. An operation $c$ of arity $k$ is *cyclic* when
$$ c(x_1, x_2, \dots, x_k) \approx c(x_2, \dots, x_k, x_1) . $$
A $4$-ary operation $s$ is a *Siggers operation* when $s(y, x, y, z) \approx s(x, y, z, x)$. Barto, Krokhin and Willard list these identities with @eq:cln-wnu [@bartokrokhinwillard2017, p. 18]. Their Theorem 41 says this. Let $\Gamma$ be a finite constraint language. Then $\operatorname{Pol} \Gamma$ has a Taylor operation exactly when it has a weak near-unanimity operation, exactly when it has a cyclic operation, and exactly when it has a Siggers operation [@bartokrokhinwillard2017, Theorem 41, p. 18]. Barto and Kozik prove a sharper form for cyclic terms [@bartokozik2012, Theorem 4.1, p. 19]. Let $\mathcal{V}$ be an idempotent variety generated by a finite algebra $A$. Then $\mathcal{V}$ has a Taylor term exactly when it has a cyclic term, exactly when it has a cyclic term of arity $p$ for each prime $p > |A|$. Here a cyclic term is idempotent, by their definition [@bartokozik2012, p. 5]. This book states both theorems without proofs. One direction of each is easy, and we prove it now.

::: proposition prop:cln-cyclic-taylor (These operations are Taylor operations) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $f$ be an idempotent operation on $A$ that is a weak near-unanimity operation of arity $k \geq 2$, a cyclic operation of arity $k \geq 2$, or a Siggers operation. Then $f$ is a Taylor operation.
:::

::: proof
We use @def:cln-taylor-term with the variables $x$ and $y$. For each place $i$, we need an identity of $f$ with $x$ at the place $i$ on one side and $y$ at the place $i$ on the other. Then $f$ is a Taylor operation, since it is idempotent.

Let $f$ be a weak near-unanimity operation, and let $i \in [k]$. Pick $j \neq i$. Let $u$ have $y$ at the place $j$, and $v$ have $y$ at the place $i$, with $x$ elsewhere. Then $f(u) \approx f(v)$ is one of the identities @eq:cln-wnu, and $u_i = x$, $v_i = y$.

Let $f$ be cyclic, and let $i \in [k]$. Let $u$ have $y$ at the place $i + 1$, or at the place $1$ when $i = k$, and $x$ elsewhere. Substitute $u_1, \dots, u_k$ for $x_1, \dots, x_k$ in the cyclic identity. The right side becomes $f(u_2, \dots, u_k, u_1)$. Its argument has $y$ at the place $i$ and $x$ elsewhere; call it $v$. Then $f(u) \approx f(v)$ holds, and $u_i = x$ and $v_i = y$, since $k \geq 2$.

Let $f$ be a Siggers operation. Substitute $x$ for $z$ and then $y$ for $z$ in its identity:
$$ f(y, x, y, x) \approx f(x, y, x, x) , \qquad f(y, x, y, y) \approx f(x, y, y, x) . $$
The first identity has different variables at the places $1$, $2$ and $3$, and the second at the place $4$.
:::

For example, on $\mathbb{Z}/3$ the operation $x_1 + x_2 + x_3 + x_4$ is idempotent and cyclic, since $1 + 1 + 1 + 1 = 1$ in $\mathbb{Z}/3$. So it is a Taylor operation. For each prime $p > 3$, let $e$ be the inverse of $p$ modulo $3$. Then $e (x_1 + \dots + x_p)$ is an idempotent cyclic operation of arity $p$, as Barto and Kozik's theorem predicts.

## Absorption and the proofs of the dichotomy

The title of the paper of Barto and Kozik names a further tool, *absorbing subalgebras* [@bartokozik2012]. Zhuk's proof shows that each algebra with a weak near-unanimity operation has a subuniverse of one of four types. He calls them absorbing, central, PC and linear subuniverses [@zhuk2020, p. 3]. These are the main tools of his algorithm. A22 develops the algebra of these proofs: cores, Siggers and cyclic terms, absorption and few subpowers.

## The next chapters

Chapter 11 goes from operations to relations and back. On a finite set it proves that each clone is $\operatorname{Pol} \Gamma$ for a set $\Gamma$ of relations. It also shows that the relational clones are the sets of relations closed under definitions by primitive positive formulas. @lem:cln-solutions is a first step. The set of solutions of an instance is a relation on $A$, with one coordinate for each variable, and the lemma shows that $\operatorname{Pol} \Gamma$ preserves it.

Chapter 12 uses the connection for all clones on $\{0, 1\}$. There are countably many of them, a fact of Post that Goldstern and Pinsker recall [@goldsternpinsker2008, p. 3]. Among them are the five maximal clones of @ex:cln-two-maximal and the seven minimal clones of @sec:cln-finite-sets. On a finite set with at least three elements there are $2^{\aleph_0}$ clones [@goldsternpinsker2008, p. 3].

::: check chk:cln-next

1. Let $f$ be an idempotent binary operation. Is $f$ cyclic exactly when it is commutative?
2. Is the operation $x - y + z$ on $\mathbb{Z}/3$ cyclic?
:::
