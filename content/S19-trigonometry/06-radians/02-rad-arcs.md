---
title: "Arcs, sectors and turning wheels"
---

With degrees, the arc of a circle has the length $\frac{\pi a}{180}\, r$, and a sector has the area $\frac{a}{360}\pi r^2$. With radians both rules lose their awkward factors. In this section we use them for arcs on the Earth, for slices of a pizza and for wheels that turn.

## Arcs and sectors

::: proposition prop:rad-arc-sector (Arc and sector in radians)
Let a sector of a circle with the radius $r$ have the angle $\theta$ at the centre, in radians, with $0 < \theta \le 2\pi$. Then its arc has the length $s$ and the sector has the area $A$, where
$$ s = r\theta, \qquad A = \frac12 r^2 \theta = \frac12 r s . $$
:::

::: proof
Let the angle have $a$ degrees, so $\theta = \frac{\pi a}{180}$ by @prop:rad-convert. By @prop:rad-arc-degrees, $s = \frac{\pi a}{180}\, r = r\theta$. By @prop:disc-sector, with the exact value $\pi$ in place of 3.14, the area is $A = \frac{a}{360} \pi r^2 = \frac12 \cdot \frac{\pi a}{180} \cdot r^2 = \frac12 r^2\theta$. Last, $\frac12 r^2\theta = \frac12 r \cdot r\theta = \frac12 rs$.
:::

@fig:rad-sector shows the three numbers $r$, $\theta$ and $s$. The rule $A = \frac12 rs$ looks like the area of a triangle with the base $s$ and the height $r$. Cut the sector into many thin sectors. Each of them is almost a triangle with the height $r$, and their bases add up to the arc $s$.

::: figure fig:rad-sector {fig=s19-rad-sector width=0.4}
A sector with the radius $r$ and the angle $\theta$. The arc is $s = r\theta$ and the area is $A = \frac12 r^2\theta$.
:::

::: example ex:rad-pendulum (The pendulum)
The pendulum of @fig:rad-opening has $r = 1$ m and $\theta = 20^\circ = \frac{\pi}{9}$. The bob travels $s = 1 \cdot \frac{\pi}{9} \approx 0.349$ m from the lowest point to the right end. In one full swing, from the left end to the right end, it travels $2 \cdot 0.349 \approx 0.698$ m.
:::

::: example ex:rad-pizza (A slice of pizza)
A pizza has the radius 15 cm, and a slice has the angle 0.8 at the centre. The crust of the slice is $15 \cdot 0.8 = 12$ cm long. The area of the slice is $\frac12 \cdot 15^2 \cdot 0.8 = 90\ \text{cm}^2$.
:::

The rule also works backwards: an arc $s$ on a circle with the radius $r$ belongs to the angle $\theta = \frac{s}{r}$.

::: example ex:rad-earth (Distances on the Earth)
The Earth is close to a ball with the radius 6371 km. Hanoi lies at the latitude $21^\circ$ north. The angle at the centre of the Earth between Hanoi and the point of the equator on the same meridian is $21^\circ = \frac{21\pi}{180}$. So Hanoi is about $6371 \cdot \frac{21\pi}{180} \approx 2335$ km from the equator, along the meridian. One degree of latitude is about $6371 \cdot \frac{\pi}{180} \approx 111$ km.

A road has a curve that is an arc of a circle with the radius 200 m. The arc has the length 150 m. The road turns through the angle $\frac{150}{200} = 0.75$, which is about $42.97^\circ$.
:::

::: pitfall pit:rad-arc-degrees (Degrees in a radian formula)
The rules $s = r\theta$ and $A = \frac12 r^2\theta$ hold only for $\theta$ in radians. With $\theta = 20$ for an angle of $20^\circ$, the pendulum would travel 20 m on a string of 1 m. Change degrees into radians first.
:::

## Angular speed

A wheel that turns at a steady rate turns through equal angles in equal times. Every point of the wheel turns through the same angle, but the points far from the centre travel farther.

::: definition def:rad-angular-speed (Angular speed)
A wheel turns about its centre at a steady rate. If it turns through the angle $\theta$, in radians, in the time $t$, then its **angular speed** is $\omega = \frac{\theta}{t}$.
:::

The angular speed has the unit radians per second, or radians per minute, or radians per hour. A wheel that makes $n$ full turns per minute has the angular speed $2\pi n$ radians per minute.

::: proposition prop:rad-speed (Speed of a point on a wheel)
A point at the distance $r$ from the centre of a wheel with the angular speed $\omega$ moves along its circle with the speed $v = r\omega$.
:::

::: proof
In the time $t$ the wheel turns through the angle $\omega t$. By @prop:rad-arc-sector the point travels the arc $r \cdot \omega t$ along its circle. Its speed is the distance divided by the time, $\frac{r\omega t}{t} = r\omega$.
:::

::: example ex:rad-bicycle (A bicycle wheel)
The wheel of a bicycle has the radius 0.35 m and makes 3 turns per second. Its angular speed is $\omega = 3 \cdot 2\pi = 6\pi \approx 18.85$ radians per second. The tyre touches the road, so the bicycle moves with the speed of a point on the tyre: $v = 0.35 \cdot 6\pi \approx 6.60$ m per second, which is about 23.8 km per hour.
:::

::: example ex:rad-rotation (The turning Earth)
The Earth turns once about its axis in about 24 hours, so $\omega = \frac{2\pi}{24} \approx 0.262$ radians per hour. A point on the equator moves on a circle with the radius 6371 km, at the speed $6371 \cdot \frac{2\pi}{24} \approx 1668$ km per hour. Hanoi moves on a smaller circle. Its distance from the axis is $6371\cos 21^\circ$ by @prop:uci-point, so its speed is about $6371 \cos 21^\circ \cdot \frac{2\pi}{24} \approx 1557$ km per hour.
:::

A chain or a belt that joins two wheels, as in @fig:rad-gears, moves with one speed $v$. Each wheel turns so that the points on its rim move with this speed. So $r_1\omega_1 = r_2\omega_2 = v$, and the small wheel turns faster.

::: figure fig:rad-gears {fig=s19-rad-gears width=0.62}
The chain of a bicycle joins a front sprocket with the radius $r_1$ and a rear sprocket with the radius $r_2$. The chain moves with the speed $v = r_1\omega_1 = r_2\omega_2$.
:::

::: check chk:rad-arcs
1. A circle has the radius 6 cm. Find the arc and the area of the sector with the angle $\frac{2\pi}{3}$.
2. An arc of length 10 cm lies on a circle with the radius 4 cm. Find its angle in radians and in degrees.
3. A fan turns 900 times per minute, and its blades are 20 cm long. Find the angular speed in radians per second, and the speed of the tip of a blade.
:::
