---
title: Signaling games
---

In the games so far the players move at the same time, so nobody learns from the moves of the others before she acts. In a signaling game an informed player moves first, and the other player sees the move and draws conclusions about the type before she answers. The informed player knows this, and she may choose her move for what it reveals. The main example is Spence's model of the job market, in which education serves as a signal of ability [@spence1973]. The Nobel press release of 2001 names education as a productivity signal in job markets as his contribution [@nobel2001]. We did not open Spence's paper, and we treat the simplest version, with two types.

## The game and its equilibria

::: definition def:bayg-signaling-game (Signaling game) {lean="none: no Lean tie is planned"}
A **signaling game** has two players, a sender $S$ and a receiver $R$. It consists of

1. a finite set $T$ of types of the sender with a prior $p$ on $T$, where $p(t) > 0$ for all $t$;
2. a nonempty set $M$ of messages;
3. a nonempty set $A$ of actions of the receiver;
4. payoff functions $u_S, u_R : T \times M \times A \to \mathbb{R}$.

Nature draws the type $t$ with the law $p$ and tells it to the sender. The sender chooses a message $m \in M$. The receiver sees $m$, but not $t$, and chooses an action $a \in A$. The payoffs are $u_S(t, m, a)$ and $u_R(t, m, a)$.
:::

A pure strategy of the sender is a map $m : T \to M$, and a pure strategy of the receiver is a map $a : M \to A$: the receiver answers each message, including the messages that the sender does not use. What the receiver believes after a message is part of the equilibrium. A *belief system* is a map $\mu$ that gives each message $m$ a probability vector $\mu(\cdot \mid m)$ on $T$. A message is *on the path* of a sender strategy if some type sends it, and *off the path* otherwise.

::: definition def:bayg-perfect-bayesian-equilibrium (Perfect Bayesian equilibrium) {lean="none: no Lean tie is planned"}
A **perfect Bayesian equilibrium** in pure strategies of a signaling game is a triple $(m, a, \mu)$ of a sender strategy, a receiver strategy and a belief system such that:

1. every type best-responds: for every $t \in T$ and every $m' \in M$, $u_S(t, m(t), a(m(t))) \ge u_S(t, m', a(m'))$;
2. the receiver best-responds to her belief after every message: for every $m' \in M$, the action $a(m')$ maximizes $\sum_{t \in T} \mu(t \mid m') \, u_R(t, m', a')$ over $a' \in A$;
3. the beliefs on the path come from Bayes's rule: if $m'$ is on the path, then $\mu(t \mid m') = p(t) / \sum_{t' : \, m(t') = m'} p(t')$ for the types with $m(t) = m'$, and $\mu(t \mid m') = 0$ for the others.
:::

Part 3 is Bayes's rule (@thm:bayes) for the event that the message $m'$ was sent. Off the path the rule gives no answer, since the event has probability $0$, and the definition allows every belief there. Part 2 asks the receiver to best-respond also off the path, to some belief: without it she could threaten an answer that she would never carry out. Chapter 5 treats the general notions for games in extensive form; the definition above is all this section needs. An equilibrium is a **separating equilibrium** if different types send different messages, and a **pooling equilibrium** if all types send the same message. With two types every pure sender strategy is one of the two.

## Education as a signal

A worker has the ability $\theta \in \{1, 2\}$, with $\mathbb{P}(\theta = 2) = \frac12$, and she knows it. She chooses an education level $e \ge 0$, which costs her $e/\theta$: education is cheaper for the able type. Education does not change her productivity, which is $\theta$. An employer sees $e$, not $\theta$, and pays a wage $w$. The worker gets $w - e/\theta$, and the employer gets $-(w - \theta)^2$, so she wants to pay as close to the productivity as she can. This is a signaling game with the types $\{1, 2\}$, the messages $e \in [0, \infty)$ and the actions $w \in \mathbb{R}$. If the employer believes after $e$ that $\theta = 2$ with the probability $\mu(e) = \mu(2 \mid e)$, her expected payoff $-\mathbb{E}[(w - \theta)^2]$ is largest at the mean
$$ w(e) = 1 + \mu(e) , $$ {#eq:bayg-spence-wage}
so part 2 of the definition fixes the wage from the belief. We write $e_1$ and $e_2$ for the education levels of the two types.

The indifference curves of the type $\theta$ in the plane of $(e, w)$ are the lines $w = c + e/\theta$. Their slope $1/\theta$ is smaller for the able type: to accept one more unit of education, she asks for a smaller rise of the wage. So an indifference line of the type $1$ and one of the type $2$ cross at most once. This single crossing property is what lets education separate the types.

::: proposition prop:bayg-spence (Equilibria of the job market) {lean="none: no Lean tie is planned"}
In this game the perfect Bayesian equilibria in pure strategies are as follows.

1. Separating: $e_1 = 0$ and $e_2 = e^*$ for some $e^* \in [1, 2]$, with the wages $1$ and $2$. For each such $e^*$ the off-path beliefs $\mu(e) = 0$ complete an equilibrium. In general, beliefs off the path complete an equilibrium if and only if $\mu(e) \le e$ and $\mu(e) \le 1 + (e - e^*)/2$ for every $e$ off the path.
2. Pooling: $e_1 = e_2 = e_p$ for some $e_p \in [0, \frac12]$, with the wage $\frac32$. For each such $e_p$ the off-path beliefs $\mu(e) = 0$ complete an equilibrium.
:::

::: proof
In every equilibrium the wage after each $e$ is @eq:bayg-spence-wage, so it lies in $[1, 2]$.

Part 1. Let $e_1 \ne e_2$. By Bayes's rule $\mu(e_1) = 0$ and $\mu(e_2) = 1$, so the wages are $1$ and $2$. If $e_1 > 0$, the type $1$ could choose $e = 0$ and get at least $1 - 0 > 1 - e_1$; so $e_1 = 0$. The type $1$ must not prefer $e_2$: $1 \ge 2 - e_2$, so $e_2 \ge 1$. The type $2$ must not prefer $0$: $2 - e_2/2 \ge 1$, so $e_2 \le 2$. Conversely, let $e^* \in [1, 2]$, $e_1 = 0$, $e_2 = e^*$, and let the beliefs off the path be given. The type $1$ gets $1$; at an off-path $e$ she would get $1 + \mu(e) - e$, which is at most $1$ exactly when $\mu(e) \le e$, and at $e^*$ she would get $2 - e^* \le 1$. The type $2$ gets $2 - e^*/2$; at an off-path $e$ she would get $1 + \mu(e) - e/2$, which is at most $2 - e^*/2$ exactly when $\mu(e) \le 1 + (e - e^*)/2$, and at $0$ she would get $1 \le 2 - e^*/2$. So these inequalities are exactly the conditions for part 1 of the definition; parts 2 and 3 hold by construction. The beliefs $\mu = 0$ satisfy both inequalities, since $e \ge 0$ and $e^* \le 2$.

Part 2. Let $e_1 = e_2 = e_p$. By Bayes's rule $\mu(e_p) = \frac12$, so the wage is $\frac32$. If $e_p > \frac12$, the type $1$ could choose $0$ and get at least $1 > \frac32 - e_p$; so $e_p \le \frac12$. Conversely, let $e_p \in [0, \frac12]$ and $\mu(e) = 0$ off the path. A type $\theta$ that deviates to $e \ne e_p$ gets $1 - e/\theta \le 1$, while it gets $\frac32 - e_p/\theta \ge \frac32 - e_p \ge 1$ in the equilibrium. So no type gains, and the triple is an equilibrium.
:::

So the game has a continuum of equilibria, and @fig:bayg-signaling draws both families. In the separating equilibria the able worker spends on education only to show her type: she pays $e^*/2 \ge \frac12$ for a signal that does not raise her productivity. The pooling equilibria are supported by pessimistic beliefs: an employer who sees an unexpected level of education assumes the worker is of the type $1$.

::: figure fig:bayg-signaling {fig=c21-bayg-signaling width=0.9}
The job market in the plane of education $e$ and wage $w$. The wage levels $1$, $\frac32$ and $2$ are dashed. Left: the separating equilibria. The indifference lines of the type $1$ through $(0, 1)$ and of the type $2$ through $(0, 1)$ meet the wage $2$ at $e = 1$ and $e = 2$, and the segment between them holds the possible levels $e^*$. Right: the pooling equilibria, with the levels $e_p \in [0, \frac12]$ on the wage $\frac32$, cut off by the indifference line of the type $1$ through $(0, 1)$.
:::

## Beliefs off the path

The beliefs $\mu = 0$ off the path can be unreasonable. Take the separating equilibrium with $e^* = 2$ and a level $e \in (1, 2)$. Even with the best wage $2$, the type $1$ would get $2 - e < 1$ from $e$, less than her equilibrium payoff. So the type $1$ never gains from $e$, whatever the employer believes, and an employer who sees $e$ should conclude that the worker is of the type $2$. Cho and Kreps turned this argument into a test [@chokreps1987]; we did not open their paper, and we give the test in the form for two types that we use.

A message $e$ off the path is *equilibrium-dominated* for a type if the type gets less from $e$ than in the equilibrium for every belief of the receiver. An equilibrium with two types passes the *intuitive criterion* if no off-path message $e$ has the following two properties. First, $e$ is equilibrium-dominated for one type and not for the other. Second, the type for which $e$ is not equilibrium-dominated gains from $e$ when the receiver puts the probability $1$ on this type.

::: proposition prop:bayg-intuitive (The intuitive criterion selects one equilibrium) {lean="none: no Lean tie is planned"}
Among the separating equilibria of @prop:bayg-spence, only the one with $e^* = 1$ passes the intuitive criterion, with any off-path beliefs that complete it.
:::

::: proof
Let $e^* > 1$, and take any $e \in (1, e^*)$; it is off the path. For the type $1$, the message $e$ gives at most $2 - e < 1$, her equilibrium payoff, so it is equilibrium-dominated for her. For the type $2$ it is not, since with the belief $\mu(e) = 1$ it gives $2 - e/2 > 2 - e^*/2$, her equilibrium payoff. So the equilibrium fails the test.

Let $e^* = 1$. The type $1$ gets $1$ in the equilibrium, and the type $2$ gets $\frac32$. An off-path $e$ is equilibrium-dominated for the type $1$ exactly when $2 - e < 1$, that is $e > 1$. For such $e$ the type $2$ gets at most $2 - e/2 < \frac32$, so she does not gain even when the receiver believes she is of the type $2$. An $e$ that is equilibrium-dominated for the type $2$ has $2 - e/2 < \frac32$, so again $e > 1$; the type $1$ then gets at most $2 - e < 1$, and does not gain. So no message fails the test, and the equilibrium passes it.
:::

The selected equilibrium is the cheapest separation: the able type takes exactly the education at which the other type no longer wants to copy her. @exr:bayg-intuitive-pooling shows that no pooling equilibrium passes the test.

::: check chk:bayg-signaling
1. In the separating equilibrium with $e^* = \frac32$ and $\mu = 0$ off the path, what do the two types get?
2. Is $e_p = \frac34$ possible in a pooling equilibrium? Why?
3. Which wage does the employer pay after a message $e$ with $\mu(e) = \frac14$?
:::
