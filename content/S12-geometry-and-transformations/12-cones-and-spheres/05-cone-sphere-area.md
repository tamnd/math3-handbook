---
title: The area of a sphere
---

You cannot open the surface of a ball into a flat net, as you can for a cone. Try it with the peel of an orange: the pieces break and do not lie flat. So we find the area of a sphere in another way, from its volume.

## Thin pyramids

Cut a ball with the radius $r$ and the centre $O$ into many thin pieces. Each piece has its point at $O$ and a small piece of the surface as its base, as in @fig:cone-thin-pyramids. If the pieces are small, each base is nearly flat. Then each piece is nearly a pyramid with the apex $O$, and its height is nearly $r$.

::: figure fig:cone-thin-pyramids {fig=s12-cone-thin-pyramids width=0.45}
A ball cut into many thin pyramids. Each pyramid has its apex at the centre $O$ and a small piece of the surface as its base. Its side edges are radii, so its height is nearly $r$.
:::

::: theorem thm:cone-sphere-area (The surface area of a sphere)
The **surface area of a sphere** with the radius $r$ is
$$S = 4\pi r^2.$$
:::

::: proof (Why it works)
Let the pieces have the base areas $B_1, B_2, B_3$ and so on. These areas add up to the surface area $S$. Each piece is nearly a pyramid with the height $r$, so it has nearly the volume $\frac{1}{3}B_1 r$, $\frac{1}{3}B_2 r$, and so on. Together the pieces fill the ball, so
$$\frac{4}{3}\pi r^3 \approx \frac{1}{3}B_1 r + \frac{1}{3}B_2 r + \dots = \frac{1}{3}r\,(B_1 + B_2 + \dots) = \frac{1}{3}rS.$$
With smaller and smaller pieces, the error gets as small as we want. So $\frac{1}{3}rS = \frac{4}{3}\pi r^3$. Multiply both sides by 3 and divide by $r$: $S = 4\pi r^2$.
:::

This argument is not a full proof, because "nearly" needs care. Later books make it exact. Archimedes proved the rule in another way, with many careful steps.

The rule $4\pi r^2$ says that the surface of a ball is four times the area $\pi r^2$ of a disc through its centre. You can test this with an orange. Draw four circles with the radius of the orange on paper. Peel the orange, and cover the circles with the pieces of peel. The peel fills about four circles.

The rule also gives a fact that Archimedes was proud of. The cylinder round the ball in @fig:cone-in-cylinder has a curved side with the area $2\pi r \times 2r = 4\pi r^2$, by @prop:cyl-cylinder-surface. So the surface of the ball has exactly the area of the curved side of the cylinder round it.

For a ball with the radius 3 cm,
$$S = 4 \times \pi \times 3^2 = 36\pi \approx 113.1\ \text{cm}^2.$$
The number $36\pi$ is the same as the volume in Section 4, but the units are different: square centimetres here and cubic centimetres there. For other radii the two numbers differ.

::: example ex:cone-earth (The surface of the Earth)
The Earth is nearly a ball with the radius 6370 km. Its surface has the area
$$S = 4 \times \pi \times 6370^2 \approx 4 \times 3.14 \times 40\,580\,000 \approx 510\,000\,000\ \text{km}^2.$$
About seven tenths of it is sea.
:::

## The radius from the volume

Sometimes you know how much a ball holds, and you want its radius. Solve $V = \frac{4}{3}\pi r^3$ for $r^3$, and take the [[cube-root|cube root]] of Chapter 7.

::: example ex:cone-litre-ball (A ball of one litre)
A round glass lamp must hold 1 litre, which is $1000\ \text{cm}^3$. How large is its radius? From $\frac{4}{3}\pi r^3 = 1000$ we get
$$r^3 = \frac{3 \times 1000}{4\pi} \approx 238.7, \qquad r = \sqrt[3]{238.7} \approx 6.2\ \text{cm}.$$
Check: $6.2^3 \approx 238.3$, which is close to $238.7$. So the lamp is about 12.4 cm wide.
:::

## Bigger balls

Double the radius of a ball. All its lengths are doubled, so by S9 its surface area becomes $2 \times 2 = 4$ times as large, and its volume becomes $2 \times 2 \times 2 = 8$ times as large. The rules show the same: $4\pi (2r)^2 = 4 \times 4\pi r^2$ and $\frac{4}{3}\pi (2r)^3 = 8 \times \frac{4}{3}\pi r^3$.

So a large ball has less surface for each cubic centimetre than a small ball. This is why a large melon has less peel for its weight than a small one, and why small drops of water dry faster than a big puddle with the same water.

::: pitfall pit:cone-area-volume (Square for area, cube for volume)
Kim writes the surface area of a ball as $\frac{4}{3}\pi r^3$. She mixes up the two rules. An area is in square units, so its rule has $r^2$. A volume is in cubic units, so its rule has $r^3$.
:::

::: check chk:cone-sphere-area
1. Find the surface area of a ball with the radius 10 cm. Give the answer with $\pi$, and to the nearest whole number.
2. A ball has the volume $288\pi\ \text{cm}^3$. Find its radius.
3. The radius of a ball is multiplied by 3. How many times as large are its surface area and its volume?
:::
