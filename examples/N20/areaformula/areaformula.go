// Package areaformula computes areas with the area formula and the coarea
// formula: areas of parametrized surfaces, of polyhedra in a cylinder, of level
// sets on a grid, and mean shadows. It belongs to N20, Chapter 3.
package areaformula

import (
	"math"
	"sort"
)

func sub(a, b [3]float64) [3]float64 {
	return [3]float64{a[0] - b[0], a[1] - b[1], a[2] - b[2]}
}

func dot(a, b [3]float64) float64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }

// Jacobian2 is the Jacobian of the linear map from the plane to space whose
// matrix has the columns a and b.
func Jacobian2(a, b [3]float64) float64 {
	return math.Sqrt(math.Max(dot(a, a)*dot(b, b)-dot(a, b)*dot(a, b), 0))
}

// Lantern adds the areas of the 2*m*n triangles of the lantern of Schwarz in
// the cylinder of radius 1 and height 1, with m points on each circle and n
// bands.
func Lantern(m, n int) float64 {
	at := func(i, j int) [3]float64 {
		s := math.Pi * float64(2*i+j) / float64(m)
		return [3]float64{math.Cos(s), math.Sin(s), float64(j) / float64(n)}
	}
	sum := 0.0
	for j := range n {
		for i := range m {
			p, q, r := at(i, j), at(i+1, j), at(i, j+1)
			sum += Jacobian2(sub(q, p), sub(r, p)) / 2
			s := at(i+1, j+1)
			sum += Jacobian2(sub(s, r), sub(q, r)) / 2
		}
	}
	return sum
}

// region area

// Area integrates the Jacobian of f over the rectangle [a, b] x [c, d] by the
// midpoint rule with n x n cells. Difference quotients replace the derivative.
func Area(f func(s, t float64) [3]float64, a, b, c, d float64, n int) float64 {
	h, k := (b-a)/float64(n), (d-c)/float64(n)
	sum := 0.0
	for i := range n {
		for j := range n {
			s, t := a+(float64(i)+0.5)*h, c+(float64(j)+0.5)*k
			u := sub(f(s+h/2, t), f(s-h/2, t))
			v := sub(f(s, t+k/2), f(s, t-k/2))
			sum += Jacobian2(u, v)
		}
	}
	return sum
}

// endregion

// region level

// LevelArea estimates the area of the level set {u = t} in the cube [-r, r]^n
// from the values of u on a grid with N cells on each edge. The weight of a
// cell is a hat function of the width delta.
func LevelArea(u func(x []float64) float64, n int, r, t, delta float64, N int) float64 {
	h := 2 * r / float64(N)
	x, cell := make([]float64, n), make([]int, n)
	val := make([]float64, 1<<n)
	sum := 0.0
	for {
		mean := 0.0
		for c := range val {
			for i := range x {
				x[i] = -r + h*float64(cell[i]+c>>i&1)
			}
			val[c] = u(x)
			mean += val[c] / float64(len(val))
		}
		if w := 1 - math.Abs(mean-t)/delta; w > 0 {
			grad := 0.0
			for i := range n {
				g := 0.0
				for c := range val {
					g += val[c] * float64(2*(c>>i&1)-1)
				}
				grad += g * g
			}
			sum += w * math.Sqrt(grad) / (h * float64(len(val)/2))
		}
		i := 0
		for ; i < n; i++ {
			if cell[i]++; cell[i] < N {
				break
			}
			cell[i] = 0
		}
		if i == n {
			return sum * math.Pow(h, float64(n)) / delta
		}
	}
}

// endregion

// Hull is the area of the convex hull of points of the plane.
func Hull(p [][2]float64) float64 {
	q := append([][2]float64(nil), p...)
	sort.Slice(q, func(i, j int) bool {
		return q[i][0] < q[j][0] || q[i][0] == q[j][0] && q[i][1] < q[j][1]
	})
	half := func(q [][2]float64) float64 {
		var c [][2]float64
		for _, z := range q {
			for len(c) > 1 {
				a, b := c[len(c)-2], c[len(c)-1]
				if (b[0]-a[0])*(z[1]-a[1])-(b[1]-a[1])*(z[0]-a[0]) > 0 {
					break
				}
				c = c[:len(c)-1]
			}
			c = append(c, z)
		}
		s := 0.0
		for i := 1; i < len(c); i++ {
			s += (c[i-1][0]*c[i][1] - c[i-1][1]*c[i][0]) / 2
		}
		return s
	}
	lower := half(q)
	for i, j := 0, len(q)-1; i < j; i, j = i+1, j-1 {
		q[i], q[j] = q[j], q[i]
	}
	return lower + half(q)
}

// Shadow is the area of the projection of the convex hull of the points p
// along the unit vector with the height z and the angle s.
func Shadow(p [][3]float64, z, s float64) float64 {
	c, w := math.Sqrt(1-z*z), [3]float64{-math.Sin(s), math.Cos(s), 0}
	v := [3]float64{-z * math.Cos(s), -z * math.Sin(s), c}
	q := make([][2]float64, len(p))
	for i := range p {
		q[i] = [2]float64{dot(p[i], w), dot(p[i], v)}
	}
	return Hull(q)
}

// MeanShadow is the mean of the shadows over the sphere. The height and the
// angle of the direction run over the midpoints of a grid, because the map
// from the cylinder to the sphere keeps areas.
func MeanShadow(p [][3]float64, n int) float64 {
	sum := 0.0
	for i := range n {
		for j := range 2 * n {
			z := -1 + (2*float64(i)+1)/float64(n)
			sum += Shadow(p, z, math.Pi*(float64(j)+0.5)/float64(n))
		}
	}
	return sum / float64(2*n*n)
}

// Quartic is the function (x^2 - 1)^2 + y^2 of the plane.
func Quartic(x []float64) float64 {
	a := x[0]*x[0] - 1
	return a*a + x[1]*x[1]
}

// QuarticLength is the length of the level line {Quartic = t} for t > 0. On the
// line x*x = 1 + sqrt(t) cos s and y = sqrt(t) sin s. For t > 1 the angle stops
// where x = 0, and the substitution s = end * sin(v) removes the singularity.
// There x*x = 2 sqrt(t) sin((end+s)/2) sin((end-s)/2) avoids a cancellation.
func QuarticLength(t float64, n int) float64 {
	q, end := math.Sqrt(t), math.Pi
	if t >= 1 {
		end = math.Acos(-1 / q)
	}
	sum := 0.0
	for i := range n {
		v := (float64(i) + 0.5) * math.Pi / 2 / float64(n)
		s := end * math.Sin(v)
		x := math.Sqrt(1 + q*math.Cos(s))
		if t >= 1 {
			c := math.Sin((math.Pi/2 - v) / 2)
			x = math.Sqrt(2 * q * math.Sin((end+s)/2) * math.Sin(end*c*c))
		}
		dx, dy := q*math.Sin(s)/(2*x), q*math.Cos(s)
		sum += math.Hypot(dx, dy) * end * math.Cos(v)
	}
	return 4 * sum * math.Pi / 2 / float64(n)
}

// Slot is the U-shaped region [0, 3] x [0, 2] without (1, 2) x (1/2, 2].
// SlotDist is the distance of (x, y) from it.
func SlotDist(x, y float64) float64 {
	box := func(a, b, c, d float64) float64 {
		return math.Hypot(math.Max(0, math.Max(a-x, x-b)), math.Max(0, math.Max(c-y, y-d)))
	}
	return math.Min(box(0, 3, 0, 0.5), math.Min(box(0, 1, 0, 2), box(2, 3, 0, 2)))
}

// SlotLength is the length of the level line {SlotDist = r}, r > 0.
func SlotLength(r float64) float64 {
	switch {
	case r < 0.5:
		return 13 + (3*math.Pi-4)*r
	case r == 0.5:
		return 10 + 1.5*math.Pi
	}
	return 9 + 2*math.Pi*r + 2*r*math.Asin(1/(2*r))
}
