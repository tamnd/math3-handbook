---
title: Changing units
---

A road sign says that the next town is 2.4 km away. How many metres is that? A runner finishes a race in 2.4 hours. Is that 2 hours and 40 minutes? A double number line answers both questions, because two units of one quantity are in a fixed ratio.

## The conversion factor

There are 1000 m in 1 km. So a length in metres and the same length in kilometres are in the ratio $1000 : 1$, whatever the length is. @fig:dnl-km-m shows the two units on one double number line.

::: figure fig:dnl-km-m {fig=s9-dnl-km-m width=1}
Kilometres on the top line and metres on the bottom line. The tick at 1 km is over 1000 m. The same picture shows that 2.4 km are 2400 m and that 650 m are 0.65 km.
:::

Each pair on the picture is one length, written in two units. The pair 1 km over 1000 m gives the factor between the lines: the number on the bottom line is 1000 times the number on the top line. So 2.4 km are $2.4 \times 1000 = 2400$ m, and 650 m are $650 \div 1000 = 0.65$ km.

::: definition def:dnl-conversion-factor (Conversion factor) {lean="none: the name of a number in a computation; the proposition of this section states the fact"}
Two units measure the same kind of quantity, and 1 of the first unit equals $f$ of the second unit. The number $f$ is the **conversion factor** from the first unit to the second unit.
:::

The conversion factor from kilometres to metres is 1000. The conversion factor from hours to minutes is 60. The conversion factor from metres to kilometres is $\tfrac{1}{1000} = 0.001$, because 1 m is 0.001 km.

::: proposition prop:dnl-convert (Changing units with the conversion factor)
The conversion factor from unit A to unit B is $f$. Then a quantity of $x$ units A is $f \times x$ units B. A quantity of $y$ units B is $y \div f$ units A. The conversion factor from B to A is $\tfrac{1}{f}$.
:::

::: proof
Draw a double number line with unit A on the top line and unit B on the bottom line. A pair on it is one quantity measured in the two units, so 0 is over 0, and 1 over $f$ is the known pair. By @prop:dnl-same-ratio with $a = 1$ and $b = f$, the partner of $x$ on the bottom line is $\tfrac{f}{1} \times x = f \times x$. For the second claim, the partner $x$ of $y$ has $y = f \times x$, so $x = y \div f$. In particular $1$ unit B is $1 \div f = \tfrac{1}{f}$ units A, and that is the conversion factor from B to A.
:::

A short test tells you if you must multiply or divide. A big unit holds many small units. So a quantity in the small unit has the bigger number. 2.4 km are 2400 m: the number grows when you go to the smaller unit. 650 m are 0.65 km: the number shrinks when you go to the bigger unit.

## Hours and minutes

Time is the unit that causes the most errors, because an hour has 60 minutes and not 100. @fig:dnl-hours shows hours and minutes on one double number line.

::: figure fig:dnl-hours {fig=s9-dnl-hours width=1}
Hours on the top line and minutes on the bottom line, with 1 h over 60 min. A quarter of an hour, 0.25 h, is over 15 min. The time 0.4 h is over 24 min, and 2.4 h are over 144 min.
:::

The runner took 2.4 hours. The conversion factor from hours to minutes is 60, so 2.4 h are $2.4 \times 60 = 144$ min. That is 120 min and 24 min more, which is 2 hours and 24 minutes. The answer to the question of the section opening is no.

::: pitfall pit:dnl-decimal-hours (The digits after the point are not minutes)
The time 2.4 h is not 2 hours and 40 minutes. The digit 4 after the point means 4 tenths of an hour, and a tenth of an hour is $60 \div 10 = 6$ minutes. So 0.4 h are $4 \times 6 = 24$ minutes. In the same way, 1.5 h are 1 hour and 30 minutes, not 1 hour and 50 minutes. To check a time in hours, find the minutes with the factor 60.
:::

The other direction works the same way. To write 45 minutes in hours, divide by the factor: $45 \div 60 = 0.75$ h. You can also read it from the picture: 45 min are 3 steps of 15 min, and each step is 0.25 h.

## Units of a rate

A [[speed]] has two units, one for the distance and one for the time. A car at 36 km/h goes 36 km in each hour. How many metres does it go in each second? Change one unit at a time.

- 36 km are $36 \times 1000 = 36{,}000$ m.
- 1 h is $60 \times 60 = 3600$ s.
- So the car goes $36{,}000$ m in 3600 s, which is $36{,}000 \div 3600 = 10$ m in each second.

So 36 km/h are 10 m/s. @fig:dnl-speed shows more pairs of the two units.

::: figure fig:dnl-speed {fig=s9-dnl-speed width=1}
Speeds in km/h on the top line and in m/s on the bottom line. 36 km/h are over 10 m/s, and each step of 18 km/h is over a step of 5 m/s. So 72 km/h are 20 m/s and 90 km/h are 25 m/s.
:::

The steps show that 18 km/h are 5 m/s. Every speed in km/h is $18 \div 5 = 3.6$ times its value in m/s. So the conversion factor from m/s to km/h is 3.6, and the conversion factor from km/h to m/s is $\tfrac{1}{3.6}$.

::: example ex:dnl-sprinter (A sprinter)
A sprinter runs 100 m in 10 s. What is her speed in km/h?

Her speed is $100 \div 10 = 10$ m/s. The conversion factor from m/s to km/h is 3.6, so her speed is $10 \times 3.6 = 36$ km/h. Check with the units: in 1 hour she would run $10 \times 3600 = 36{,}000$ m, which is 36 km.
:::

::: example ex:dnl-fabric (A price for each metre)
A shop sells cloth at 6 for each metre. Mai needs 350 cm of cloth. What does she pay?

The price is for metres, so write the length in metres. The conversion factor from centimetres to metres is $\tfrac{1}{100}$, so 350 cm are $350 \div 100 = 3.5$ m. She pays $3.5 \times 6 = 21$.
:::

::: check chk:dnl-units
1. Write 3.75 km in metres, and 420 m in kilometres.
2. Write 0.2 h in minutes, and 50 minutes in hours as a fraction.
3. A train goes at 30 m/s. What is its speed in km/h?
4. What is the conversion factor from grams to kilograms?
:::
