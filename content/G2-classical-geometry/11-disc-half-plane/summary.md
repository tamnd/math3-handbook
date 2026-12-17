---
title: Summary
---

- Inversion in a circle maps generalized circles to generalized circles (@thm:pdh-inversion-circles), keeps angles and reverses the orientation (@thm:pdh-inversion-angles). In complex form it is $z \mapsto a + r^2/(\overline{z} - \overline{a})$ (@prop:pdh-inversion-complex), and it fixes each circle orthogonal to its circle (@thm:pdh-orthogonal-fixed).
- The inversive group consists of the Möbius maps $z \mapsto (az + b)/(cz + d)$ and their conjugates (@thm:pdh-inversive-mobius). Three points fix a Möbius map, and four points lie on a generalized circle when their cross ratio is real (@prop:pdh-three-points).
- Projection from $(0, 0, -1)$ carries the hyperboloid to the Poincaré disc (@def:pdh-disc), with true angles. Its lines are diameters and arcs orthogonal to the unit circle, its reflections are inversions (@thm:pdh-disc-isometric), and its isometries are $e^{i\theta}(z - a)/(1 - \overline{a} z)$ and their conjugates (@thm:pdh-disc-isometries).
- The Cayley map carries the disc to the half-plane (@prop:pdh-cayley-map), where $\cosh d = 1 + |z - w|^2/(2 \operatorname{Im} z \operatorname{Im} w)$ (@thm:pdh-distance-half-plane). The isometries are $\mathrm{PSL}_2(\mathbb{R})$ and the maps with negative determinant on $\overline{z}$ (@thm:pdh-half-plane-isometries), and the distance is $|\ln|$ of a cross ratio (@prop:pdh-distance-cross-ratio).
- The length element $|dz|/y$ makes the segments the shortest curves (@thm:pdh-geodesics-shortest). The area of a triangle is its defect (@thm:pdh-area-defect), and an ideal triangle has the area $\pi$ (@prop:pdh-ideal-area).
- Hyperbolic circles are Euclidean circles (@thm:pdh-circles), with the circumference $2\pi \sinh r$ (@prop:pdh-circumference). Horocycles and equidistant curves are circles that touch the boundary or meet it at the ends of a line (@def:pdh-horocycle, @def:pdh-equidistant).
- The regular tilings $\{p, q\}$ exist exactly when $1/p + 1/q < 1/2$ (@thm:pdh-tilings). @alg:pdh-geodesic and @alg:pdh-tiling draw them by reflections.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\iota_C$, $\iota_{a,r}$ | the inversion in the circle $C$, or in the circle with the centre $a$ and the radius $r$ | @sec:pdh-inversion |
| $(A, B, C)$ | the triple of the generalized circle $A\lvert z\rvert^2 + \overline{B} z + B \overline{z} + C = 0$ | @sec:pdh-inversion |
| $(z_1, z_2; z_3, z_4)$ | the cross ratio of four complex numbers | @sec:pdh-inversive-group |
| $\mathbb{D}$ | the Poincaré disc | @sec:pdh-disc |
| $\sigma$ | the projection of $\mathbf{H}^2$ to $\mathbb{D}$ | @sec:pdh-disc |
| $C_n$ | the triple of the line $\sigma(L_n)$ | @sec:pdh-disc |
| $\varphi_a$ | the isometry $z \mapsto (z - a)/(1 - \overline{a} z)$ of $\mathbb{D}$ | @sec:pdh-disc |
| $\mathbb{U}$ | the upper half-plane | @sec:pdh-half-plane |
| $\psi$ | the Cayley map $z \mapsto i(1 + z)/(1 - z)$ | @sec:pdh-half-plane |
