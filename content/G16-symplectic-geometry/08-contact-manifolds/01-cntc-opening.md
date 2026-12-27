---
title: Parking a car
---

The position of a skate on the ice has three coordinates: the point $(x, y)$ and the angle $\theta$ of the blade. So the space of positions is $\mathbb{R}^2 \times \mathbb{R}/2\pi\mathbb{Z}$. The skate can glide along the blade, and it can turn. It cannot slide sideways. Which positions can it reach?

## The planes

The sideways part of a velocity is its product with the unit vector $(\sin\theta, -\cos\theta)$, which points to the right of the blade. So the allowed velocities are the kernel of the 1-form
$$ \alpha = \sin\theta \, dx - \cos\theta \, dy . $$ {#eq:cntc-skate-form}
At each position the kernel $\xi$ is a plane. It is spanned by $V = \cos\theta \, \partial_x + \sin\theta \, \partial_y$, a glide with the speed $1$, and by the turn $S = \partial_\theta$.

If a surface were tangent to $\xi$ at each of its points, the skate would be a prisoner of this surface. The theorem of Frobenius decides whether there are such surfaces. They exist through each point only if $\alpha \wedge d\alpha = 0$ (@prop:frb-form-criterion). Here $d\alpha = \cos\theta \, d\theta \wedge dx + \sin\theta \, d\theta \wedge dy$, and
$$ \alpha \wedge d\alpha = -dx \wedge dy \wedge d\theta . $$ {#eq:cntc-skate-volume}
This is nowhere zero. So no piece of a surface is tangent to $\xi$. On such a piece both $\alpha$ and $d\alpha$ would restrict to $0$. But $S$ and $V$ would be tangent to it, and $d\alpha(S, V) = 1$.

## Reaching everything

One way to reach a position is plain. Turn the blade toward the goal, glide there, and turn again. All three parts are allowed. So the planes forbid many velocities and no position.

A driver who parks a car has less room. We ask for a move that stays near the start and turns the blade only a little. The field $[V, S]$ gives the idea. In coordinates $[V, S] = -\partial_\theta V = \sin\theta \, \partial_x - \cos\theta \, \partial_y$, the unit vector to the right, which is not in $\xi$. By @prop:vff-bracket-gap the flows of two fields, run forward and then backward, leave a gap in the direction of their bracket.

A skate that glides with the speed $1$ and turns with the speed $1$ moves on a circle of radius $1$. So we take the fields $V + S$ and $V - S$. Run the flows of
$$ V + S , \quad V - S , \quad -(V + S) , \quad -(V - S) $$
one after the other, each for the time $t$. The skate goes forward on a left arc and on a right arc, then backward on two more arcs. These are the four arcs in @fig:cntc-skate.

Let the skate start at the origin with $\theta = 0$. We write points of the plane as complex numbers. The first arc ends at $\sin t + i(1 - \cos t)$ with the angle $t$. By symmetry the second arc doubles this vector and brings the angle back to $0$. The two backward arcs add $-\sin t + i(1 - \cos t)$ each, and the angle runs from $0$ to $-t$ and back. So the skate ends with $\theta = 0$ at the point
$$ 2\big(\sin t + i(1 - \cos t)\big) + 2\big({-\sin t} + i(1 - \cos t)\big) = 4i(1 - \cos t) . $$ {#eq:cntc-sideways}
This is exactly sideways, by $4(1 - \cos t)$ to the left. For small $t$ it is about $2t^2$. This agrees with the bracket: $[V + S, V - S] = -2[V, S]$, twice the unit vector to the left.

```go file=examples/G16/contact/contact.go region=skate
// Skate is the position (X, Y) of a skate and the angle Theta of its blade with the x-axis.
type Skate struct{ X, Y, Theta float64 }

// Arc moves the skate for the time t. It glides with the speed v along the blade and turns with the speed w != 0.
func (s Skate) Arc(v, w, t float64) Skate {
    a, b := s.Theta, s.Theta+w*t
    return Skate{s.X + v/w*(math.Sin(b)-math.Sin(a)), s.Y - v/w*(math.Cos(b)-math.Cos(a)), b}
}

// Sideways does four arcs of the radius 1 and the angle t.
func (s Skate) Sideways(t float64) Skate {
    return s.Arc(1, 1, t).Arc(1, -1, t).Arc(-1, -1, t).Arc(-1, 1, t)
}
```

A shift by $\varepsilon^2$ needs arcs of a length of order $\varepsilon$: from $4(1 - \cos t) = \varepsilon^2$ we get $t \approx \varepsilon/\sqrt{2}$, and the four arcs together have the length $4t \approx 2\sqrt{2}\,\varepsilon$. For arcs of the radius $1$ m and a shift of $1$ cm, each arc has the angle $0.0707$, about $4$ degrees, and the total path is $28.3$ cm. A shift of $0.1$ mm still needs $2.83$ cm. The sideways direction is open, but it is expensive.

A car is not a skate, since it cannot turn in place. Its space of positions has a fourth coordinate, the angle of the front wheels. G4 finds its sideways motion from two brackets (@prop:frb-parking). That brackets are enough to reach everything is the theorem of Chow, which G4 states (@thm:frb-chow).

## What we keep

The numbers $x$, $y$ and $\theta$ came from the ice, but the condition $\alpha \wedge d\alpha \ne 0$ makes sense for each 1-form on a manifold of dimension $3$. It says that the planes turn along each line inside them. The rest of the chapter studies this condition in all odd dimensions.

::: check chk:cntc-opening
1. Verify $d\alpha(S, V) = 1$ and @eq:cntc-skate-volume.
2. The skate does the four arcs with $t = \pi/2$. Where does it end, and how long is the path?
3. The motion reverses after the second arc. Why does the path have a cusp there and not a corner?
:::
