---
title: "Orbits, echoes and telescopes"
---

The reflection properties and the eccentricity are not only facts about curves on paper. The planets move on ellipses, comets on ellipses, parabolas and hyperbolas, and engineers build rooms, mirrors and medical machines around the foci. This section collects some of these uses.

## Kepler's first law

In 1609 Johannes Kepler published the result of years of work on the observations of Mars [@oconnor1999ke]. The orbit of Mars is not a circle, as everyone since the Greeks had assumed. It is an ellipse, with the Sun at one focus. Kepler stated the same for every planet, and this is his first law. Isaac Newton showed in 1687 that it follows from his law of gravity [@oconnor2000n]. A body that moves under the pull of the Sun, and of nothing else, travels on a conic with the Sun at a focus. The proof needs calculus, but the result can be used now.

Which conic it is depends on the speed of the body. A planet or a returning comet moves on an ellipse. A body that is fast enough to escape the Sun forever moves on a hyperbola, and the parabola is the boundary case between the two. The table lists some eccentricities.

| body | Venus | Earth | Moon (around the Earth) | Mars | Mercury | Pluto | Halley's comet |
|---|---|---|---|---|---|---|---|
| $e$ | 0.007 | 0.017 | 0.055 | 0.093 | 0.206 | 0.249 | 0.967 |

The orbits of the planets are nearly round. By the table in @sec:fdx-ellipse-hyperbola, even the orbit of Mercury has $\frac{b}{a} = \sqrt{1 - 0.206^2} \approx 0.979$. What makes the ellipse visible is the position of the Sun, which sits at the distance $c = ae$ from the centre.

## Nearest and farthest

::: proposition prop:fdx-perihelion (Nearest and farthest points)
A body moves on an ellipse with the semi-major axis $a$ and the eccentricity $e$, with the Sun at a focus. Its distance from the Sun is smallest at one end of the major axis, where it equals $a(1 - e)$, and largest at the other end, where it equals $a(1 + e)$.
:::

::: proof
Put the ellipse in the standard position with the Sun at $F_2 = (c, 0)$. By @thm:con-ellipse-equation, a point $(x, y)$ of the ellipse is at the distance $a - ex$ from $F_2$. On the ellipse, $x$ runs from $-a$ to $a$, so this distance runs from $a - ea$ at the vertex $(a, 0)$ to $a + ea$ at the vertex $(-a, 0)$.
:::

For a planet these points are the perihelion and the aphelion, from the Greek for "near the Sun" and "away from the Sun". Their sum is $2a$, the length of the major axis.

::: example ex:fdx-earth (The orbit of the Earth)
The Earth has $a = 149.6$ million km and $e = 0.0167$. At perihelion it is $149.6 \times 0.9833 \approx 147.1$ million km from the Sun, and at aphelion $149.6 \times 1.0167 \approx 152.1$ million km. The perihelion falls in early January, in the northern winter. So the seasons do not come from the change of distance, which is only about 3%; they come from the tilt of the axis of the Earth.
:::

::: example ex:fdx-halley (Halley's comet)
Halley's comet has $a = 17.8$ astronomical units (au), where 1 au is the mean distance from the Earth to the Sun, and $e = 0.967$. Its nearest distance is $17.8 \times 0.033 \approx 0.59$ au, inside the orbit of Venus. Its farthest distance is $17.8 \times 1.967 \approx 35$ au, beyond the orbit of Neptune. Kepler's third law says that the period in years is $a^{3/2}$ when $a$ is in au, and $17.8^{3/2} \approx 75$ years. @fig:fdx-orbits draws the orbit to scale.
:::

::: figure fig:fdx-orbits {fig=s24-fdx-orbits width=0.55}
The orbit of Halley's comet to scale, with the Sun $S$ at a focus. The circles are the nearly round orbits of the Earth, Jupiter, Saturn and Neptune (radii 1, 5.2, 9.5 and 30.1 au). The comet comes in closer than the Earth and goes out beyond Neptune.
:::

Edmond Halley used Newton's theory to show that the comets of 1531, 1607 and 1682 were one body on one ellipse, and he predicted its return. It came back in 1758, after his death, as he had said.

In 2017 a telescope in Hawaii found an object, now called 'Oumuamua, that moved past the Sun on a hyperbola with $e \approx 1.2$. A body on a hyperbola passes the Sun once and leaves for good. 'Oumuamua was the first object known to come from outside the solar system.

## Whispering galleries

A room with an elliptical floor and smooth walls has a strange property. A whisper at one focus can be heard at the other focus, many metres away, while people in between hear nothing. @prop:fdx-ellipse-reflection explains half of it: every sound ray from $F_1$ that hits the wall is reflected to $F_2$, as in @fig:fdx-gallery. The definition of the ellipse explains the other half. Every such path has the length $PF_1 + PF_2 = 2a$, so all the echoes take the same time and arrive together, and they add up to a clear sound.

::: figure fig:fdx-gallery {fig=s24-fdx-gallery width=0.6}
An elliptical room with the foci $F_1$ and $F_2$. Sound from $F_1$ hits the wall at many points, and every echo goes to $F_2$. All the paths have the same length $2a$.
:::

::: example ex:fdx-gallery-room (Where to stand)
An elliptical room is 30 m long and 18 m wide. Then $a = 15$ and $b = 9$, so $c = \sqrt{225 - 81} = 12$. The two speakers should stand on the long axis, 12 m from the centre, which is 3 m from the end walls. Every echo travels $2a = 30$ m. At 340 m per second this takes about $0.09$ seconds, the same for all of them.
:::

The same idea is used in medicine. A lithotripter breaks kidney stones without surgery. It makes a shock wave at one focus of a reflector shaped like half an ellipse turned about its axis. The patient lies so that the stone sits at the other focus, where all the reflected waves meet, while the tissue on the way receives only a weak part of the wave.

## Dishes and telescopes

A satellite for television is about 36,000 km away. Over the width of a dish, the rays from it are parallel, so a parabolic dish with its axis aimed at the satellite gathers them at the focus, by @thm:fdx-reflection. A radio telescope works in the same way, with a dish up to hundreds of metres across. A solar cooker uses a parabolic mirror to bring sunlight to a pot at the focus. A torch or a headlamp uses it backwards, with the bulb at the focus.

A large optical telescope often uses two mirrors. In the design of Laurent Cassegrain, from 1672, the light from a star falls on a large parabolic mirror and heads for its focus $F$. Before it gets there, it hits a small convex mirror in the shape of a hyperbola, which has one focus at $F$. A ray aimed at one focus of a hyperbola is reflected toward the other focus. That point is placed behind a hole in the middle of the large mirror, where the eye or the camera sits. The two mirrors fold a long telescope into a short tube.

::: check chk:fdx-orbits
1. Mercury has $a = 57.9$ million km and $e = 0.206$. Find its nearest and farthest distances from the Sun.
2. A whispering gallery is 26 m long and 10 m wide. Where should the two people stand?
3. A comet moves on a parabola around the Sun. Will it come back?
:::
