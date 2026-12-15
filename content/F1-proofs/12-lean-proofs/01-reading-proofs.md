---
title: How to read a proof
---

A proof is not read like a story. A story can be read once, from the first line to the last, at the speed of talk. A proof is read with a pencil, more than once, and often not in the order in which it is printed. This section gives a method in four steps: find the goal, find the plan, check each step, and test the steps on an example. We apply it to the proof that there are infinitely many prime numbers. Chapter 9 proved this on paper with a product of primes, and @exr:pc-lean-euclid gave a Lean proof that uses $n! + 1$ in place of the product. Here we read the proof on paper that this Lean proof follows.

Here is the proof as a book might print it. Recall that a natural number $p \geq 2$ is prime if its only divisors in $\mathbb{N}$ are 1 and $p$, and that $n! = 1 \cdot 2 \cdots n$.

::: example ex:lp-euclid (A proof to read)
*Claim.* For each natural number $n$, there is a prime number $p$ with $p > n$.

*Proof.* Let $n \in \mathbb{N}$, and let $m = n! + 1$. Then $m \geq 2$, so $m$ has a prime divisor $p$. Suppose that $p \leq n$. Then $p$ is one of the factors of $n!$, so $p \mid n!$. Since also $p \mid m$, we get $p \mid m - n! = 1$, which is impossible for a prime. Hence $p > n$.
:::

The claim says that there are infinitely many primes, and @thm:infinitely-many-primes proves it as a theorem of Euclid. The proof has five sentences, and each one hides some work. Read it with the four steps.

## Step 1: find the goal

Before you read the proof, write the statement in the language of Chapter 2. Which objects are given, what is assumed, and what must be shown? Here the statement is
$$ \forall n \in \mathbb{N} \; \exists p \; (p \text{ is prime} \wedge p > n) . $$
So the proof must start with an arbitrary $n$, and it must produce a $p$ that depends on $n$, with two properties. The goal is an existence statement, so the proof must construct something or find something. Look for the place where $p$ is chosen, and look for the two properties of $p$ to be checked.

Also note what the statement does not say. It does not say that $n! + 1$ is prime, and it does not say how large $p$ is. A reader who expects more than the statement says will look in vain for it in the proof.

## Step 2: find the plan

The plan is the shape of the proof: which method of Chapter 3 it uses, and which object or idea does the work. Many proofs announce the plan in their first words. "Let $n \in \mathbb{N}$" announces a direct proof of a statement for all $n$. "Suppose that $p \leq n$" announces a proof by contradiction of the claim $p > n$, inside the larger proof. The idea is the number $m = n! + 1$: it is chosen so that no number from 2 to $n$ divides it.

It helps to draw the plan as a tree of goals, as in @fig:proof-outline. The root is the statement. Each step of the proof replaces a goal by smaller goals, until each leaf is a fact that you know. The tree shows which part of the proof proves which claim, and which facts the proof uses from earlier.

::: figure fig:proof-outline {fig=f1-proof-outline width=1.0}
The proof of @ex:lp-euclid as a tree of goals. The root is the statement. Each arrow is a step of the proof, and two arrows carry the words of the proof that make the step. The shaded leaves are facts that the proof uses, and the box marked with a cross is the contradiction.
:::

## Step 3: check each step

Now read each sentence, and for each one ask: why is this true? The answer is a definition, an earlier result, or an earlier line of the same proof. Write the reason in the margin. For the proof above:

1. "$m \geq 2$": since $n! \geq 1$, by induction on $n$.
2. "$m$ has a prime divisor $p$": this is a result about all numbers $m \geq 2$. It is proved by strong induction (@thm:strong-induction): either $m$ is prime, or $m = ab$ with $2 \leq a < m$, and $a$ has a prime divisor, which then divides $m$.
3. "$p$ is one of the factors of $n!$": since $2 \leq p \leq n$.
4. "$p \mid m - n!$": if $p \mid a$ and $p \mid b$, then $p \mid a - b$, since $a = pk$ and $b = pl$ give $a - b = p(k - l)$.
5. "impossible for a prime": a divisor of 1 is 1, and a prime is at least 2.

The step 2 is the one that a careful reader stops at. The proof uses it as known, and a reader who does not know it must look it up or prove it. In a textbook, such a step should name its source, here Chapter 9 with @def:prime. In your own proofs, each step at which a classmate would stop needs a reason.

## Step 4: test on an example

Run the proof with small numbers. For $n = 3$: $m = 3! + 1 = 7$, which is prime, so $p = 7 > 3$. For $n = 4$: $m = 25$, and its only prime divisor is $p = 5 > 4$. For $n = 5$: $m = 121 = 11^2$, and $p = 11 > 5$.

The example $n = 4$ shows why the proof takes a prime divisor of $m$, and not $m$ itself: $n! + 1$ need not be prime. A reader who skips this test may remember the proof as "$n! + 1$ is a new prime", which is false. Testing a proof is also the best way to find a fault in it. If a step fails for one example, the step is wrong, even if the claim is true.

::: check chk:lp-read
1. Write the goal of @prop:comp-surjective with quantifiers, as in step 1.
2. In the proof of @ex:lp-euclid, which sentence starts the proof by contradiction, and which sentence ends it?
3. Run the proof for $n = 6$. Which prime $p$ does it give?
:::
