---
title: Networks and balances
---

Linear systems appear whenever a quantity is conserved: electric charge at the junction of wires, cars at a crossing, atoms in a chemical reaction. In each case a law says that what flows in equals what flows out, and each place where the law applies gives one linear equation. This section sets up three such systems and solves them with the methods of @sec:row-reduction. Each time, the rank tells us something about the network.

## Currents in a circuit

@fig:circuit shows an electric circuit with two batteries and three resistors. The unknowns are the currents $I_1$, $I_2$ and $I_3$, in amperes, in the three branches, with the directions of the arrows. A negative current flows against its arrow. Two laws determine the currents. Ohm's law says that a current $I$ through a resistance of $R$ ohms makes the voltage drop by $RI$ volts across the resistor. Kirchhoff stated the other two in 1845 [@kirchhoff1845]. The current law: at each junction, the currents that flow in add up to the currents that flow out. The voltage law: around each closed loop, the voltages of the batteries add up to the drops across the resistors.

::: figure fig:circuit {fig=a1-circuit width=0.55}
A circuit with two batteries. The currents $I_1$, $I_2$, $I_3$ flow in the directions of the arrows when they are positive. The junctions $A$ and $B$ give the current law, and the left and right loops give the voltage law.
:::

At junction $A$ the currents $I_1$ and $I_3$ flow in and $I_2$ flows out, so $I_1 + I_3 = I_2$. Around the left loop, the 14 volt battery pushes $I_1$ through 2 ohms and $I_2$ through 4 ohms, so $2I_1 + 4I_2 = 14$. Around the right loop, the 6 volt battery pushes $I_3$ through 2 ohms and $I_2$ through 4 ohms, so $2I_3 + 4I_2 = 6$. The system and its reduction are

$$ \left[\begin{array}{rrr|r} 1 & -1 & 1 & 0 \\ 2 & 4 & 0 & 14 \\ 0 & 4 & 2 & 6 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & -1 & 1 & 0 \\ 0 & 6 & -2 & 14 \\ 0 & 4 & 2 & 6 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & -1 & 1 & 0 \\ 0 & 6 & -2 & 14 \\ 0 & 0 & 10 & -10 \end{array}\right], $$

with $R_2 \to R_2 - 2R_1$ first and then $R_3 \to 3R_3 - 2R_2$, in the fraction-free style of @ex:nine-chapters. Back substitution gives $I_3 = -1$, then $6I_2 = 14 + 2I_3 = 12$, so $I_2 = 2$, then $I_1 = I_2 - I_3 = 3$. The currents are 3 A up the left branch, 2 A down the middle, and 1 A down the right branch. The minus sign says that the current in the right branch flows against its arrow, so the stronger battery on the left is charging the weaker one on the right.

There are more laws than we used. Junction $B$ gives $I_2 = I_1 + I_3$, the same equation as junction $A$. The outer loop, around both batteries, gives $2I_1 - 2I_3 = 14 - 6 = 8$, which is the left loop equation minus the right one. If we put all five equations into one augmented matrix, row reduction turns the extra rows into zero rows and the rank stays 3. Kirchhoff's laws always produce such dependent equations, and the rank counts how many of them carry information.

## Traffic in a grid of streets

@fig:traffic-network shows four one-way streets around a block, with junctions $A$, $B$, $C$, $D$. The numbers are counts of cars per hour that enter or leave the block, measured at its edges. The flows $x_1, x_2, x_3, x_4$ inside the block were not measured. At each junction the cars that arrive must leave, so each junction gives one equation:

$$ \begin{aligned} A&: & 500 + x_4 &= 300 + x_1 \\ B&: & 200 + x_1 &= 600 + x_2 \\ C&: & 400 + x_2 &= 300 + x_3 \\ D&: & 300 + x_3 &= 200 + x_4 \end{aligned} $$

::: figure fig:traffic-network {fig=a1-traffic-network width=0.55}
Four one-way streets around a block. The numbers outside are measured counts of cars per hour; the flows $x_1$ to $x_4$ inside the block are the unknowns. At each junction the cars that come in equal the cars that go out.
:::

Moving the unknowns to the left gives $x_1 - x_4 = 200$, $x_1 - x_2 = 400$, $-x_2 + x_3 = 100$ and $-x_3 + x_4 = 100$. Row reduction takes $R_2 \to R_2 - R_1$, $R_2 \to -R_2$, $R_3 \to R_3 + R_2$ and $R_4 \to R_4 + R_3$:

$$ \left[\begin{array}{rrrr|r} 1 & 0 & 0 & -1 & 200 \\ 1 & -1 & 0 & 0 & 400 \\ 0 & -1 & 1 & 0 & 100 \\ 0 & 0 & -1 & 1 & 100 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 0 & 0 & -1 & 200 \\ 0 & 1 & 0 & -1 & -200 \\ 0 & 0 & 1 & -1 & -100 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]. $$

The rank is 3 and $x_4$ is free. With $x_4 = t$ the general solution is

$$ \mathbf{x} = \begin{bmatrix} 200 \\ -200 \\ -100 \\ 0 \end{bmatrix} + t \begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \end{bmatrix}. $$

The special solution $(1, 1, 1, 1)$ is a stream of cars that goes round and round the block. Adding it to a flow changes no junction, so the counts at the edges cannot see it, and the four equations cannot determine the flows. The zero row has a meaning too: the four equations add up to $0 = 0$, because the 1400 cars per hour that enter the block equal the 1400 that leave it. If the counts at the edges did not balance, the last row would read $(0, 0, 0, 0 \mid c)$ with $c \ne 0$ and the system would be inconsistent, a sign of a counting error.

The streets are one-way, so the flows cannot be negative. The second entry $t - 200$ forces $t \ge 200$: at least 200 cars per hour must use the street from $D$ to $A$, whatever the drivers decide. Linear algebra gives the general solution, and the conditions of the problem cut out the part of it that makes sense. Solving with inequalities of this kind is the subject of linear programming, in the volume C4 Optimization.

## Balancing a chemical equation

Propane burns in oxygen to carbon dioxide and water. A balanced equation has the same number of atoms of each element on both sides:

$$ x_1\,\mathrm{C_3H_8} + x_2\,\mathrm{O_2} \longrightarrow x_3\,\mathrm{CO_2} + x_4\,\mathrm{H_2O}. $$

Count each element. Carbon: $3x_1 = x_3$. Hydrogen: $8x_1 = 2x_4$. Oxygen: $2x_2 = 2x_3 + x_4$. This is a homogeneous system of three equations in four unknowns,

$$ \begin{bmatrix} 3 & 0 & -1 & 0 \\ 8 & 0 & 0 & -2 \\ 0 & 2 & -2 & -1 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \mathbf{0}, $$

and @cor:more-unknowns promises a solution other than $\mathbf{0}$ before we compute anything. To find it, take $R_2 \to 3R_2 - 8R_1$, which gives $(0, 0, 8, -6)$, and swap rows 2 and 3:

$$ \begin{bmatrix} 3 & 0 & -1 & 0 \\ 0 & 2 & -2 & -1 \\ 0 & 0 & 8 & -6 \end{bmatrix}. $$

This is an echelon form with pivots in columns 1, 2, 3, so $x_4$ is free. Put $x_4 = t$. Then $8x_3 = 6t$, $2x_2 = 2x_3 + t$ and $3x_1 = x_3$ give $x_3 = \frac{3}{4}t$, $x_2 = \frac{5}{4}t$ and $x_1 = \frac{1}{4}t$. Chemists want the smallest whole numbers, so $t = 4$:

$$ \mathrm{C_3H_8} + 5\,\mathrm{O_2} \longrightarrow 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}. $$

Check the atoms: 3 carbon, 8 hydrogen and 10 oxygen on each side. Every balanced form of the equation is a multiple of this one, because the rank is 3 and there is one special solution. A reaction whose matrix had two free variables would be two reactions mixed together, and its balance would not be fixed by the atoms.

The test of the Go package checks the reduced forms of all three systems of this section, in exact arithmetic and in floating point.

::: pitfall pit:sign-convention
The direction of each arrow in a circuit or a network is a choice made before solving, and the equations must follow it. A current that comes out negative is not an error; it flows the other way. Changing an arrow halfway through, in one equation and not the others, is an error.
:::

::: pitfall pit:negative-balance
A solution of the balancing system can have negative entries if $t$ is negative, and a negative number of molecules makes no sense. Choose $t$ so that all entries are positive whole numbers. If no choice of $t$ does that, the reaction as written cannot happen.
:::

::: check chk:networks
1. Which equation does the outer loop of @fig:circuit give, and why does it not change the solution?
2. The street from $D$ to $A$ in @fig:traffic-network is closed, so $x_4 = 0$. Can the measured counts still be right?
3. Balance $x_1\,\mathrm{H_2} + x_2\,\mathrm{O_2} \to x_3\,\mathrm{H_2O}$.
4. A reaction involves 5 substances made of 3 elements. Why does its balancing system have a nonzero solution?
:::
