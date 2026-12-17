// Package manifold computes the invariant manifolds of N10 Chapter 3.
// Unstable grows a branch of the unstable manifold of a saddle fixed point of
// a planar map from a fundamental segment along the unstable eigenvector,
// bisecting the segment wherever the images of neighbouring points drift
// apart (alg:stm-unstable). Melnikov evaluates the Melnikov integral of a
// periodically forced planar system along a homoclinic orbit of the
// unforced one, by Simpson's rule (alg:stm-melnikov).
package manifold

import (
	"errors"
	"math"
)

// Vec is a point of the plane.
type Vec [2]float64

// Map is a map of the plane.
type Map func(Vec) Vec

// Dist returns the Euclidean distance between a and b.
func Dist(a, b Vec) float64 { return math.Hypot(a[0]-b[0], a[1]-b[1]) }

// ErrNotSaddle reports an eigenvalue that does not expand.
var ErrNotSaddle = errors.New("manifold: need an unstable eigenvalue with |mu| > 1")

// Jacobian returns the derivative of f at p by central differences.
func Jacobian(f Map, p Vec) [2][2]float64 {
	var J [2][2]float64
	for j := 0; j < 2; j++ {
		h := 1e-6 * (1 + math.Abs(p[j]))
		a, b := p, p
		a[j] += h
		b[j] -= h
		fa, fb := f(a), f(b)
		for i := 0; i < 2; i++ {
			J[i][j] = (fa[i] - fb[i]) / (2 * h)
		}
	}
	return J
}

// Eigen returns the real eigenvalues l1, l2 of the 2 by 2 matrix J with
// |l1| >= |l2| and a unit eigenvector for each, and ok = false when the
// eigenvalues are not real.
func Eigen(J [2][2]float64) (l1, l2 float64, v1, v2 Vec, ok bool) {
	tr, det := J[0][0]+J[1][1], J[0][0]*J[1][1]-J[0][1]*J[1][0]
	disc := tr*tr/4 - det
	if disc < 0 {
		return 0, 0, Vec{}, Vec{}, false
	}
	s := math.Sqrt(disc)
	l1, l2 = tr/2+s, tr/2-s
	if math.Abs(l2) > math.Abs(l1) {
		l1, l2 = l2, l1
	}
	vec := func(l float64) Vec {
		// (J - l I) v = 0: take the row with the larger entries.
		a, b := J[0][0]-l, J[0][1]
		if math.Hypot(J[1][0], J[1][1]-l) > math.Hypot(a, b) {
			a, b = J[1][0], J[1][1]-l
		}
		v := Vec{-b, a}
		if a == 0 && b == 0 {
			v = Vec{1, 0}
		}
		n := math.Hypot(v[0], v[1])
		return Vec{v[0] / n, v[1] / n}
	}
	return l1, l2, vec(l1), vec(l2), true
}

// Unstable returns a branch of the unstable manifold of the fixed point p of
// f as a polyline. The unstable eigenvalue is mu, with |mu| > 1, and v is a
// unit eigenvector; the branch starts on the side of p + s0 v. When mu < 0,
// f swaps the two branches, and the branch is grown with f∘f. The fundamental
// segment from a = p + s0 v to its image b is cut into points, and the
// pieces g^k([a, b]) for k = 0, ..., pieces-1 are joined, where g is f or
// f∘f. A piece is bisected, in the parameter of [a, b], wherever two of its
// neighbouring points lie more than h apart, down to 2^-maxDepth.
func Unstable(f Map, p, v Vec, mu, s0, h float64, pieces, maxDepth int) ([]Vec, error) {
	if math.Abs(mu) <= 1 {
		return nil, ErrNotSaddle
	}
	g := f
	if mu < 0 {
		g = func(z Vec) Vec { return f(f(z)) }
	}
	// region unstable
	a := Vec{p[0] + s0*v[0], p[1] + s0*v[1]}
	b := g(a)
	seg := func(t float64) Vec { return Vec{a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1])} }
	iter := func(z Vec, k int) Vec {
		for i := 0; i < k; i++ {
			z = g(z)
		}
		return z
	}
	curve := []Vec{a}
	for k := 0; k < pieces; k++ {
		// stack of parameter intervals, processed left to right
		type item struct {
			t0, t1 float64
			z0, z1 Vec
			depth  int
		}
		z0, z1 := iter(seg(0), k), iter(seg(1), k)
		stack := []item{{0, 1, z0, z1, 0}}
		for len(stack) > 0 {
			it := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			if Dist(it.z0, it.z1) > h && it.depth < maxDepth {
				tm := (it.t0 + it.t1) / 2
				zm := iter(seg(tm), k)
				stack = append(stack, item{tm, it.t1, zm, it.z1, it.depth + 1},
					item{it.t0, tm, it.z0, zm, it.depth + 1})
				continue
			}
			curve = append(curve, it.z1)
		}
	}
	return curve, nil
	// endregion unstable
}

// DistToCurve returns the distance from z to the polyline c.
func DistToCurve(z Vec, c []Vec) float64 {
	best := math.Inf(1)
	for i := 0; i+1 < len(c); i++ {
		a, b := c[i], c[i+1]
		dx, dy := b[0]-a[0], b[1]-a[1]
		t := 0.0
		if l2 := dx*dx + dy*dy; l2 > 0 {
			t = ((z[0]-a[0])*dx + (z[1]-a[1])*dy) / l2
			t = math.Max(0, math.Min(1, t))
		}
		best = math.Min(best, Dist(z, Vec{a[0] + t*dx, a[1] + t*dy}))
	}
	return best
}

// Length returns the length of the polyline c.
func Length(c []Vec) float64 {
	s := 0.0
	for i := 0; i+1 < len(c); i++ {
		s += Dist(c[i], c[i+1])
	}
	return s
}

// Melnikov returns M(t0), the integral over [-T, T] of f(q(t)) ∧ g(q(t), t+t0),
// with a ∧ b = a0 b1 - a1 b0, by Simpson's rule with 2n panels. Here f is the
// unforced vector field, q its homoclinic orbit and g the forcing.
func Melnikov(f func(Vec) Vec, g func(Vec, float64) Vec, q func(float64) Vec, t0, T float64, n int) float64 {
	// region melnikov
	wedge := func(t float64) float64 {
		z := q(t)
		a, b := f(z), g(z, t+t0)
		return a[0]*b[1] - a[1]*b[0]
	}
	h := T / float64(n)
	s := wedge(-T) + wedge(T)
	for i := 1; i < 2*n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * wedge(-T+float64(i)*h)
	}
	return s * h / 3
	// endregion melnikov
}

// Zeros returns the points of [a, b] where m changes sign, located by
// bisection on a grid of n cells.
func Zeros(m func(float64) float64, a, b float64, n int) []float64 {
	var out []float64
	x0, m0 := a, m(a)
	for i := 1; i <= n; i++ {
		x1 := a + (b-a)*float64(i)/float64(n)
		m1 := m(x1)
		if m0 == 0 {
			out = append(out, x0)
		} else if m0*m1 < 0 {
			lo, hi, mlo := x0, x1, m0
			for k := 0; k < 60; k++ {
				mid := (lo + hi) / 2
				mm := m(mid)
				if mm*mlo <= 0 {
					hi = mid
				} else {
					lo, mlo = mid, mm
				}
			}
			out = append(out, (lo+hi)/2)
		}
		x0, m0 = x1, m1
	}
	return out
}

// Duffing returns the Melnikov function of x” = x - x^3 + ε(γ cos ωt - δx')
// in closed form: -4δ/3 + √2 π γ ω sech(πω/2) sin(ω t0).
func Duffing(gamma, delta, omega, t0 float64) float64 {
	return -4*delta/3 + math.Sqrt2*math.Pi*gamma*omega/math.Cosh(math.Pi*omega/2)*math.Sin(omega*t0)
}

// DuffingLoop returns the homoclinic orbit (√2 sech t, -√2 sech t tanh t) of
// x” = x - x^3.
func DuffingLoop(t float64) Vec {
	s := 1 / math.Cosh(t)
	return Vec{math.Sqrt2 * s, -math.Sqrt2 * s * math.Tanh(t)}
}

// Henon returns the Hénon map (x, y) ↦ (1 - a x^2 + y, b x).
func Henon(a, b float64) Map {
	return func(z Vec) Vec { return Vec{1 - a*z[0]*z[0] + z[1], b * z[0]} }
}

// HenonFixed returns the fixed point of the Hénon map with x > 0.
func HenonFixed(a, b float64) Vec {
	x := (-(1 - b) + math.Sqrt((1-b)*(1-b)+4*a)) / (2 * a)
	return Vec{x, b * x}
}
