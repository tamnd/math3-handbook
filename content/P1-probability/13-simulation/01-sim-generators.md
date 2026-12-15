---
title: Pseudorandom numbers
---

Each method of this chapter starts from a supply of uniform numbers. A computer follows a program, and a program gives the same output for the same input. So a computer cannot toss a coin. What it can do is to compute a long sequence of numbers that pass the tests that we can think of for independent uniform numbers. This section says what such a generator is, what it is not, and how Go provides one.

## Generators

::: definition def:pseudorandom-generator (Pseudorandom generator)
A **pseudorandom generator** consists of a finite set $\Sigma$ of states, a map $f : \Sigma \to \Sigma$, the step, and a map $g : \Sigma \to [0, 1)$, the output. From a state $s_0$, the seed, it computes the states $s_{k+1} = f(s_k)$ and returns the numbers $u_k = g(s_k)$ for $k = 1, 2, \dots$.
:::

The definition has no probability in it. The numbers $u_1, u_2, \dots$ are a fixed sequence, given by the seed. A generator is good when the sequence behaves like a sample of independent uniform variables for the questions that we ask. There is no theorem that a given generator is good in this sense. There are theorems that some generators are bad, and @sec:sim-testing proves one.

The finite set $\Sigma$ has a first consequence.

::: proposition prop:sim-period (Every generator repeats)
Let a generator have $|\Sigma| = N$ states. Then for each seed there are integers $0 \le \mu < \mu + \lambda \le N$ with $s_{k + \lambda} = s_k$ for all $k \ge \mu$. So the output is periodic from the time $\mu$ on, with a period $\lambda \le N$.
:::

::: proof
The $N + 1$ states $s_0, s_1, \dots, s_N$ lie in a set of $N$ elements, so two of them are equal by the pigeonhole principle: $s_\mu = s_{\mu + \lambda}$ for some $\mu \ge 0$ and $\lambda \ge 1$ with $\mu + \lambda \le N$. The step is a map, so $s_{\mu + 1} = f(s_\mu) = f(s_{\mu + \lambda}) = s_{\mu + \lambda + 1}$, and by induction $s_{k + \lambda} = s_k$ for all $k \ge \mu$. The outputs $u_k = g(s_k)$ repeat in the same way.
:::

The smallest such $\lambda$ is the [period]{.idx} of the generator from the seed. A simulation that uses more numbers than the period uses the same numbers twice, and its error bars are then false. A good generator has a period far beyond any use: the generators of Go below have periods of $2^{128}$ or more.

## Linear congruential generators

The first generators on electronic computers were the middle-square method of John von Neumann and the linear congruential generators of Derrick Lehmer (1949) [@vonneumann1951; @lehmer1951]. The second kind is a model for many later ones. Fix a modulus $m$, a multiplier $a$ and an increment $c$, and let
$$ x_{k+1} = (a x_k + c) \bmod m , \qquad u_k = \frac{x_k}{m} . $$ {#eq:sim-lcg}
The state is the integer $x_k \in \{0, 1, \dots, m - 1\}$, so the period is at most $m$.

::: example ex:sim-lcg-small (A worked example: a toy generator)
Take $m = 16$, $a = 5$, $c = 3$ and the seed $x_0 = 0$. Then $x_1 = 3$, $x_2 = 18 \bmod 16 = 2$, $x_3 = 13$, and the sequence goes on as
$$ 0, 3, 2, 13, 4, 7, 6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, \dots $$
It visits all 16 states before it comes back to 0, so the period is 16, the largest possible. The outputs $u_k = x_k / 16$ fill the grid $\{0, \frac1{16}, \dots, \frac{15}{16}\}$ once per period. With $c = 0$ and the seed 1 the sequence is $1, 5, 9, 13, 1, \dots$, of the period 4 only.
:::

Look at the last binary digit in the example: $0, 1, 0, 1, \dots$. It alternates. This is not chance. For an odd $a$ and an odd $c$, $x_{k+1} \equiv x_k + 1 \pmod 2$, and in the same way the last $r$ binary digits of $x_k$ have a period of at most $2^r$. So the low digits of a linear congruential generator with $m = 2^e$ are far from random, and a program that uses them, for example by $x_k \bmod 6$ for a die, gets a bad die. The high digits are better, and $u_k = x_k / m$ is mainly given by them.

Linear congruential generators have a deeper problem. Consecutive outputs are tied by a linear relation, and so the points $(u_k, u_{k+1}, u_{k+2})$ lie on a small number of planes. George Marsaglia proved this in 1968 [@marsaglia1968]. For the generator RANDU, which IBM computers used in the 1960s, there are only 15 planes. @sec:sim-testing proves this and shows the planes.

## The generators of Go

The package `math/rand/v2` of Go, introduced in 2024, offers two generators. Both satisfy @def:pseudorandom-generator.

- `PCG` has a state of 128 bits and the step of a linear congruential generator with $m = 2^{128}$. Its output does not return the state directly: it mixes the high bits into the low bits with shifts and multiplications. This is the PCG family of Melissa O'Neill (2014) [@oneill2014]. The period is $2^{128}$.
- `ChaCha8` is built from the stream cipher ChaCha with 8 rounds. Its output is believed to be unpredictable: nobody knows how to tell it from true random bits without the seed. It is slower than PCG, but it is safe for keys and passwords. The functions of the package that need no generator, such as `rand.Float64()`, use a `ChaCha8` generator with a seed from the operating system.

A program makes a generator from a seed and asks it for numbers. In the examples of this book, `rand.New(rand.NewPCG(1, 2026))` makes a PCG generator with the two seed words 1 and 2026. Its first `Float64` is $0.864402$, and it is the same on each computer and in each run. A `ChaCha8` generator with the seed of 32 bytes $1, 0, 0, \dots, 0$ gives the first number $0.304359$.

The method `Float64` returns a number in $[0, 1)$. It takes 53 random bits $b$ and returns $b / 2^{53}$. So it returns each of the $2^{53}$ numbers $j / 2^{53}$, $0 \le j < 2^{53}$, with the same probability, if the bits are fair. The value 0 can come, and the value 1 cannot. The difference from the uniform law on $[0, 1)$ is at most $2^{-53}$ in each probability $\mathbb{P}(U \le x)$, far below any effect that a simulation can see. But the value 0 matters for formulas such as $-\ln U$, as @pit:cl-log-zero warned.

## Seeds and reproducibility

A simulation with a fixed seed is a deterministic program. Run it again, and it gives the same numbers, the same estimates and the same failures. This is a large advantage. A test can fix the seed and check exact numbers, and a reader can repeat a computation of this book and get the numbers in the text. All tests of the Go examples fix their seeds.

A fixed seed has a cost: one run is one sample. To see the variation of an estimate, run the simulation with several seeds, or use one long run and the error bars of @sec:sim-monte-carlo. Never choose the seed after looking at the result. A seed that gives a nice answer is a biased sample of one.

Two parts of a program that need independent numbers should not use generators with nearby seeds of a weak generator, because their sequences can be related. With PCG or ChaCha8, different seeds give sequences with no relation that a test can find.

## What a generator is not

A pseudorandom sequence is not random, and the theorems of probability do not apply to it directly. The chapter works with an idealization.

::: remark rem:sim-ideal (The ideal generator)
From now on we assume that a program can draw a sequence $U_1, U_2, \dots$ of independent random variables, each uniform on $(0, 1)$. Each theorem of this chapter is a theorem about this ideal sequence. It holds for a program as far as the generator imitates the ideal sequence, and @sec:sim-testing tests this.
:::

So a simulation has two kinds of error. The first is the random error of a finite sample, which @thm:monte-carlo-error measures. The second is the error of the model: a bad generator, or a sampler with a bug. The second kind does not get smaller with more samples, and only tests find it.

Physical sources of randomness exist: the noise of a resistor, the time between the decays of a radioactive source, the timing of keys on a keyboard. Operating systems mix such noise into the seeds of their generators. They are slow and hard to repeat, so simulations use them, if at all, only for the seed.

::: check chk:sim-generators
1. Run the generator $x_{k+1} = (5 x_k + 1) \bmod 8$ from the seed 0. What is its period?
2. A generator has a state of 32 bits. A simulation needs $10^{10}$ numbers. What goes wrong?
3. Why do the tests of the Go examples fix the seed, and what does a fixed seed not show?
:::
