---
title: Pseudorandom numbers
---

Each method of this chapter starts from a supply of uniform numbers. A computer follows a program, and a program gives the same output for the same input. So a computer cannot toss a coin. What it can do is to compute a long sequence of numbers that pass the tests that we can think of for independent uniform numbers.

## Generators

::: definition def:pseudorandom-generator (Pseudorandom generator)
A **pseudorandom generator** consists of a finite set $\Sigma$ of states, a map $f : \Sigma \to \Sigma$, the step, and a map $g : \Sigma \to [0, 1)$, the output. From a state $s_0$, the seed, it computes the states $s_{k+1} = f(s_k)$ and returns the numbers $u_k = g(s_k)$ for $k = 1, 2, \dots$.
:::

::: lean def:pseudorandom-generator
:::

The definition has no probability in it. The numbers $u_1, u_2, \dots$ are a fixed sequence, given by the seed. A generator is good when the sequence behaves like a sample of independent uniform variables for the questions that we ask.

::: proposition prop:sim-period (Every generator repeats)
Let a generator have $|\Sigma| = N$ states. Then for each seed there are integers $0 \le \mu < \mu + \lambda \le N$ with $s_{k + \lambda} = s_k$ for all $k \ge \mu$. So the output is periodic from the time $\mu$ on, with a period $\lambda \le N$.
:::

::: proof
The $N + 1$ states $s_0, s_1, \dots, s_N$ lie in a set of $N$ elements, so two of them are equal by the pigeonhole principle: $s_\mu = s_{\mu + \lambda}$ for some $\mu \ge 0$ and $\lambda \ge 1$ with $\mu + \lambda \le N$. The step is a map, so $s_{\mu + 1} = f(s_\mu) = f(s_{\mu + \lambda}) = s_{\mu + \lambda + 1}$, and by induction $s_{k + \lambda} = s_k$ for all $k \ge \mu$. The outputs $u_k = g(s_k)$ repeat in the same way.
:::

::: lean prop:sim-period
:::

The smallest such $\lambda$ is the [period]{.idx} of the generator from the seed. A simulation that uses more numbers than the period uses the same numbers twice, and its error bars are then false.

## Linear congruential generators

The first generators on electronic computers were the middle-square method of John von Neumann and the linear congruential generators of Derrick Lehmer (1949) [@vonneumann1951; @lehmer1951]. Fix a modulus $m$, a multiplier $a$ and an increment $c$, and let
$$ x_{k+1} = (a x_k + c) \bmod m , \qquad u_k = \frac{x_k}{m} . $$ {#eq:sim-lcg}
The state is the integer $x_k \in \{0, 1, \dots, m - 1\}$, so the period is at most $m$.

## The generators of Go

The package `math/rand/v2` of Go, introduced in 2024, offers two generators. Both satisfy @def:pseudorandom-generator.

- `PCG` has a state of 128 bits and the step of a linear congruential generator with $m = 2^{128}$. This is the PCG family of Melissa O'Neill (2014) [@oneill2014]. The period is $2^{128}$.
- `ChaCha8` is built from the stream cipher ChaCha with 8 rounds. It is slower than PCG, but it is safe for keys and passwords.

In the examples of this book, `rand.New(rand.NewPCG(1, 2026))` makes a PCG generator with the two seed words 1 and 2026. Its first `Float64` is $0.864402$, and it is the same on each computer and in each run.

The method `Float64` returns each of the $2^{53}$ numbers $j / 2^{53}$, $0 \le j < 2^{53}$, with the same probability, if the bits are fair. The value 0 can come, and the value 1 cannot. The value 0 matters for formulas such as $-\ln U$, as @pit:cl-log-zero warned.

## Seeds and reproducibility

A simulation with a fixed seed is a deterministic program. A test can fix the seed and check exact numbers, and a reader can repeat a computation of this book and get the numbers in the text. All tests of the Go examples fix their seeds.

A fixed seed has a cost: one run is one sample. To see the variation of an estimate, run the simulation with several seeds, or use one long run and the error bars of @sec:sim-monte-carlo. Never choose the seed after looking at the result.

## What a generator is not

A pseudorandom sequence is not random, and the theorems of probability do not apply to it directly.

::: remark rem:sim-ideal (The ideal generator)
From now on we assume that a program can draw a sequence $U_1, U_2, \dots$ of independent random variables, each uniform on $(0, 1)$. Each theorem of this chapter is a theorem about this ideal sequence. It holds for a program as far as the generator imitates the ideal sequence, and @sec:sim-testing tests this.
:::

::: check chk:sim-generators
1. Run the generator $x_{k+1} = (5 x_k + 1) \bmod 8$ from the seed 0. What is its period?
2. A generator has a state of 32 bits. A simulation needs $10^{10}$ numbers. What goes wrong?
3. Why do the tests of the Go examples fix the seed, and what does a fixed seed not show?
:::
