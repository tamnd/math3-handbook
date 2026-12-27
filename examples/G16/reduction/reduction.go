// Package reduction computes areas and volumes of reduced spaces: spaces of
// quadrilaterals with their bending flow, levels of a circle action on the
// complex projective plane, and integrals that come from fixed points.
package reduction

import (
	"math"
	"math/rand/v2"
)

// Vec is a vector of R^3.
type Vec [3]float64

func add(u, v Vec) Vec { return Vec{u[0] + v[0], u[1] + v[1], u[2] + v[2]} }

func scale(s float64, v Vec) Vec { return Vec{s * v[0], s * v[1], s * v[2]} }

func dot(u, v Vec) float64 { return u[0]*v[0] + u[1]*v[1] + u[2]*v[2] }

func norm(v Vec) float64 { return math.Sqrt(dot(v, v)) }

func cross(u, v Vec) Vec {
	return Vec{u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]}
}

// Rotate turns v by the angle t around the unit vector w.
func Rotate(w Vec, t float64, v Vec) Vec {
	c, s := math.Cos(t), math.Sin(t)
	return add(add(scale(c, v), scale(s, cross(w, v))), scale((1-c)*dot(w, v), w))
}

// DiagonalRange returns the least and the largest length of the diagonal
// u1 + u2 of a closed quadrilateral with the side lengths l. The space of the
// quadrilaterals is empty if a > b.
func DiagonalRange(l [4]float64) (a, b float64) {
	a = max(math.Abs(l[0]-l[1]), math.Abs(l[2]-l[3]))
	b = min(l[0]+l[1], l[2]+l[3])
	return a, b
}

// Area returns the area of the space of the quadrilaterals with the sides l.
func Area(l [4]float64) float64 {
	a, b := DiagonalRange(l)
	return max(0, 2*math.Pi*(b-a))
}

// Quadrilateral returns the four side vectors of a closed quadrilateral with
// the side lengths l, the diagonal d along the first axis and the angle t
// between the planes of the two triangles.
func Quadrilateral(l [4]float64, d, t float64) [4]Vec {
	// side returns the vector of length p with first coordinate x such that
	// the rest of the way to (d, 0, 0) has the length q.
	side := func(p, q float64) Vec {
		x := (d*d + p*p - q*q) / (2 * d)
		return Vec{x, math.Sqrt(max(0, p*p-x*x)), 0}
	}
	axis, diag := Vec{1, 0, 0}, Vec{d, 0, 0}
	u1 := Rotate(axis, t, side(l[0], l[1]))
	v3 := side(l[2], l[3])
	u3 := scale(-1, v3)
	return [4]Vec{u1, add(diag, scale(-1, u1)), u3, add(scale(-1, diag), v3)}
}

// Bend applies the flow of the diagonal length for the time t: it turns the
// first two sides around their sum.
func Bend(u [4]Vec, t float64) [4]Vec {
	m := add(u[0], u[1])
	w := scale(1/norm(m), m)
	return [4]Vec{Rotate(w, t, u[0]), Rotate(w, t, u[1]), u[2], u[3]}
}

// region sampling

// SampleArea estimates the area of the space of the quadrilaterals
// with the sides l from n random points of the four spheres. It also
// returns the number of the samples whose sum is shorter than eps.
func SampleArea(rng *rand.Rand, l [4]float64, eps float64, n int) (float64, int) {
	hits, volume := 0, 1.0
	for _, r := range l {
		volume *= 4 * math.Pi * r
	}
	for range n {
		var x, y, z float64
		for _, r := range l {
			h, a := 2*rng.Float64()-1, 2*math.Pi*rng.Float64()
			s := r * math.Sqrt(1-h*h)
			x, y, z = x+s*math.Cos(a), y+s*math.Sin(a), z+r*h
		}
		if x*x+y*y+z*z < eps*eps {
			hits++
		}
	}
	ball := 4 * math.Pi / 3 * eps * eps * eps
	share := float64(hits) / float64(n)
	return share * volume / (8 * math.Pi * math.Pi * ball), hits
}

// endregion

// region levels

// LevelVolumes cuts the image [0, pi] of mu into k equal parts. It returns
// the volume over each part, divided by its length, from n random points.
func LevelVolumes(rng *rand.Rand, n, k int) []float64 {
	v := make([]float64, k)
	weight := math.Pi * float64(k) / (2 * float64(n))
	for range n {
		a, b, c := rng.ExpFloat64(), rng.ExpFloat64(), rng.ExpFloat64()
		mu := (b + c) / (a + b + c) // the moment map, divided by pi
		v[min(k-1, int(mu*float64(k)))] += weight
	}
	return v
}

// endregion

// SphereIntegral computes the integral of e^(th) over the unit sphere with
// the midpoint rule for the height h.
func SphereIntegral(t float64, n int) float64 {
	sum := 0.0
	for i := range n {
		h := -1 + (2*float64(i)+1)/float64(n)
		sum += math.Exp(t * h)
	}
	return 2 * math.Pi * sum * 2 / float64(n)
}

// FixedPoint is an isolated fixed point of a circle action with the value H
// of the moment map and the weights K.
type FixedPoint struct {
	H float64
	K []float64
}

// FixedPointSum returns the right side of the formula of Duistermaat and
// Heckman for the integral of e^(tH).
func FixedPointSum(points []FixedPoint, t float64) float64 {
	sum := 0.0
	for _, p := range points {
		term := math.Exp(t * p.H)
		for _, k := range p.K {
			term /= -t * k
		}
		sum += term
	}
	return sum
}

// PlaneIntegral computes the integral of e^(tH) over CP^2 for the function
// H = pi (|z1|^2 + 2 |z2|^2) with |z| = 1. The torus coordinates reduce it to
// pi^2 times an integral over the triangle s1, s2 >= 0, s1 + s2 <= 1.
func PlaneIntegral(t float64, n int) float64 {
	h, sum := 1/float64(n), 0.0
	f := func(s1, s2 float64) float64 { return math.Exp(t * math.Pi * (s1 + 2*s2)) }
	for i := range n {
		for j := range n - i {
			x, y := float64(i)*h, float64(j)*h
			sum += f(x+h/3, y+h/3)
			if i+j < n-1 {
				sum += f(x+2*h/3, y+2*h/3)
			}
		}
	}
	return math.Pi * math.Pi * sum * h * h / 2
}
