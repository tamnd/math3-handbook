---
title: Exercises
---

::: exercise exr:cnq-type-ellipse {level=1}
Show that $3x^2 + 2xy + 3y^2 = 1$ is an ellipse. Find its axes and the lengths of its semi-axes.
:::

::: exercise exr:cnq-ecc-axes {level=1}
An ellipse has the semi-axes $a = 13$ and $b = 5$. Find its eccentricity and the distance between its foci. Which ellipses have $e = 1/2$?
:::

::: exercise exr:cnq-parabola-matrix {level=1}
Write the matrices $A$ and $\hat A$ of the parabola $y = x^2 + 2x$. Compute $\det A$ and $\det \hat A$, and check the type with the table of @thm:cnq-affine-classification.
:::

::: exercise exr:cnq-degenerate-family {level=1}
For which $t$ is the conic $x^2 - y^2 + 2x + t$ degenerate? Find its lines for this $t$.
:::

::: exercise exr:cnq-normal-form {level=2}
Find the centre, the axes and the Euclidean normal form of the conic $x^2 + 4xy + y^2 - 6x - 6y + 8$. Check your answer with the invariants of @prop:cnq-invariants.
:::

::: exercise exr:cnq-five-concrete {level=2}
Find the conic through $(0, 0)$, $(1, 0)$, $(0, 1)$, $(2, 1)$, $(1, 2)$, and its type.
:::

::: exercise exr:cnq-hyperboloid-lines {level=2}
Find the two lines of the hyperboloid $x^2 + y^2 - z^2 = 1$ through the point $(1, 1, 1)$, with the formula for $u_\pm$ in the proof of @thm:cnq-rulings. Check that each lies in the surface.
:::

::: exercise exr:cnq-hyperbola-reflect {level=2}
Let $P$ be a point of a hyperbola with the foci $F_1$ and $F_2$. Prove that the tangent at $P$ bisects the angle $F_1 P F_2$. Follow the proof of part 1 of @prop:cnq-reflective.
:::

::: exercise exr:cnq-three-models {level=2}
Prove that each nondegenerate conic with a real point can be moved by an affine map, after a factor, to the circle $x^2 + y^2 = 1$, the hyperbola $xy = 1$ or the parabola $y = x^2$.
:::

::: exercise exr:cnq-two-spheres {level=3}
Let $\Pi$ cut one half of the cone $K$ in an ellipse, as in @thm:cnq-dandelin. Show that there are two Dandelin spheres, one on each side of $\Pi$, touching $\Pi$ at $F_1$ and $F_2$. Prove that $|PF_1| + |PF_2|$ is the same for each point $P$ of the ellipse, the length of a segment of a line of the cone between the two circles of contact.
:::

::: exercise exr:cnq-invariant-shape {level=3}
Prove that the area of the ellipse $q = 0$ is
$$ \frac{\pi \, |\det \hat A|}{(\det A)^{3/2}} . $$
Show first that the right side does not change under $q \mapsto \lambda q$ or under an isometry. Check the formula on @ex:cnq-euclidean.
:::

::: exercise exr:cnq-ruling-meet {level=3}
Prove that two different lines of the same ruling of the hyperboloid $x^2 + y^2 - z^2 = 1$ are skew, and that two lines of different rulings meet or are parallel. Which pairs are parallel?
:::

::: exercise exr:cnq-no-lines {level=3}
Prove that the hyperboloid of two sheets $x^2 + y^2 - z^2 + 1 = 0$ and the elliptic paraboloid $z = x^2 + y^2$ contain no line.
:::

::: exercise exr:cnq-compute-five {level=3 compute=true}
Choose five points with random integer coordinates in $[-10, 10]$, ten thousand times. Use the package examples/G2/conic to find the conic through them and its type. What fraction of the conics are ellipses, hyperbolas and parabolas? For each nondegenerate conic, check with `Meets` that the tangent line at $P_1$ meets it once.
:::

::: exercise exr:cnq-cylinder {level=4 source=dandelin1822}
Dandelin's method works for a cylinder too. Let a plane make the angle $\beta \in (0, \pi/2)$ with the axis of the cylinder $x^2 + y^2 = r^2$. Prove with two spheres of radius $r$ that the section is an ellipse with its foci at the points of contact, the semi-axes $r$ and $r / \sin\beta$ and the eccentricity $\cos\beta$. Compare with the eccentricity $\cos\beta / \cos\alpha$ of the cone.
:::

::: exercise exr:cnq-apollonius {level=4 source=heath1896}
Put the origin at a vertex of a conic, with the $x$-axis along its axis. Show that the parabola $y^2 = 2px$ has the form $y^2 = \ell x$, and the ellipse and the hyperbola of @sec:cnq-conics have the forms $y^2 = \ell x - (\ell / d) x^2$ and $y^2 = \ell x + (\ell / d) x^2$, with $\ell = 2b^2/a$ and $d = 2a$. So $y^2$ equals the area $\ell x$ of the rectangle with the sides $\ell$ and $x$ for the parabola, falls short of it for the ellipse and exceeds it for the hyperbola. Read in Heath's edition how Apollonius takes the names of the three curves from this.
:::

::: exercise exr:cnq-sylvester {level=4 source=sylvester1852}
Sylvester's title speaks of real orthogonal substitutions. Show that an orthogonal substitution makes a quadratic form diagonal, but that only the signs of the diagonal entries are fixed. Prove that two diagonal forms $\sum_i d_i y_i^2$ and $\sum_i e_i z_i^2$, related by an invertible linear substitution, have the same numbers of positive and of negative coefficients. Compare your proof with Sylvester's.
:::

## Talk about it

- The Greeks defined conics as sections of a cone, school defines them by foci, and this chapter by quadratic equations. What does each definition make easy, and what does it hide?
- Why do five points fix a conic but nine points fix a cubic curve? Count the coefficients.
- Project: write a program that draws a conic from its six coefficients. What goes wrong near a degenerate conic?
