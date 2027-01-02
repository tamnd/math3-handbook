---
title: A ring of eight clauses
---

Take $16$ Boolean variables $x_1, \dots, x_{16}$ and put $x_{17} = x_1$. For $i = 1, \dots, 8$ let

$$
C_i = \neg x_{2i-1} \vee x_{2i} \vee x_{2i+1}.
$$

The formula $\varphi = C_1 \wedge \dots \wedge C_8$ is the ring formula of this chapter. @fig:alll-clauses shows how its clauses meet.

::: example ex:alll-ring (The ring formula)
The clause $C_i$ is false exactly when $x_{2i-1} = 1$, $x_{2i} = 0$ and $x_{2i+1} = 0$. Under uniform random values this has the probability $1/8$. The clause $C_i$ shares the variable $x_{2i+1}$ with $C_{i+1}$, and it shares no variable with any other clause. So the dependency graph of the clauses is the cycle on $8$ vertices, as in @ex:lll-ring.

Two clauses that meet can never be false together. The clause $C_i$ needs $x_{2i+1} = 0$ to be false, and $C_{i+1}$ needs $x_{2i+1} = 1$. The program `TestNumbersRing` in `examples/D15/lll` tests all $2^{16} = 65536$ assignments, and $18464$ of them satisfy $\varphi$. @sec:alll-prs gets this number again from the dependency graph. So the formula is true with the probability

$$
\frac{18464}{65536} = \frac{577}{2048} \approx 0.2817.
$$
:::

Now run the resampling algorithm of D4 Chapter 5 (@alg:lll-ksat) on $\varphi$. Draw all $16$ values with fair coins. While some clause is false, take the first false clause and draw new values for its three variables.

::: example ex:alll-ring-run (A run by hand)
We draw the bits with the generator `rand.NewPCG(2026, 50)` of Go. The values are written as a string $x_1 x_2 \dots x_{16}$.

| step | values | false clauses | resampled |
| --- | --- | --- | --- |
| $0$ | `1000000110000100` | $C_1$, $C_5$ | $C_1$ |
| $1$ | `1110000110000100` | $C_2$, $C_5$ | $C_2$ |
| $2$ | `1111000110000100` | $C_5$ | $C_5$ |
| $3$ | `1111000110000100` | $C_5$ | $C_5$ |
| $4$ | `1111000111000100` | none | |

The new values of the four steps were $111$ for $(x_1, x_2, x_3)$, $110$ for $(x_3, x_4, x_5)$, $100$ and then $110$ for $(x_9, x_{10}, x_{11})$. The step for $C_1$ set $x_3 = 1$, and this made $C_2$ false. The third step drew the old values of $C_5$ again, so $C_5$ stayed false. After four resamplings all clauses are true.
:::

The algorithm is Las Vegas: when it stops, its output satisfies $\varphi$, and only its running time is random. How long is a run on average? The program `TestNumbersRing` makes $10^5$ runs with the generator `rand.NewPCG(2026, 81)`. The mean number of resamplings is $1.6541 \pm 0.0104$, with a 95% interval of the form mean $\pm 1.96\, s/\sqrt{\text{runs}}$, where $s$ is the sample standard deviation. In $28243$ of the runs the first values satisfy $\varphi$ and no resampling is necessary.

This chapter explains these numbers in three ways. @sec:alll-resampling recalls the bound of Moser and Tardos, which gives at most $4$. @sec:alll-incompressible and @sec:alll-entropy give a second proof that the mean is finite, by counting bits. @sec:alll-beyond gives the sharper bound of Kolipaka and Szegedy, $956/577 \approx 1.657$ (@thm:alll-kolipaka-szegedy). The ring is extremal, so this is the exact mean (@thm:alll-prs-time). And @sec:alll-prs shows that, because clauses that meet are never false together, a small change of the algorithm gives a uniform random satisfying assignment.

::: check chk:alll-opening

1. Can the clauses $C_1$ and $C_3$ of the ring formula be false together? Why can $C_1$ and $C_2$ not be false together?
:::
