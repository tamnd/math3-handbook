// Package distrib computes the examples of N7 Chapter 12: the bump function,
// the mollification of sampled functions, the pairing of a distribution with
// a test function, and the solution of the Poisson equation in the plane by
// convolution with the fundamental solution (alg:lcvx-mollify,
// alg:lcvx-pairing and alg:lcvx-poisson).
//
// Bump is psi(x) = e^(-1/(1-x^2)) for |x| < 1 and 0 otherwise.
//
// Mollify takes samples g_i at the points a + i h and returns the samples of
// the convolution with the discrete mollifier of width eps, whose weights
// psi(k h/eps) are scaled to have the sum 1.
//
// Pair applies a point mass c delta_a, a density g, or the principal value of
// 1/x to a test function with support in [-r, r], by the midpoint rule with n
// subintervals. For the principal value it uses the symmetric form
// sum (phi(x) - phi(-x))/x over x > 0, which has no singular point.
//
// Poisson computes u = E * f with E = log|x|/(2 pi) by the midpoint rule on
// the cells of side h = 2/n in [-1, 1]^2, at the nodes of step h in
// [-2, 2]^2. It then solves the five point difference equation with the
// values of u on the boundary by successive over-relaxation, and returns the
// largest difference between the two.
package distrib

import "math"

// Bump returns psi(x) = e^(-1/(1-x^2)) for |x| < 1, and 0 otherwise.
func Bump(x float64) float64 {
	if math.Abs(x) >= 1 {
		return 0
	}
	return math.Exp(-1 / (1 - x*x))
}

// Mollify returns the samples s_i = sum_k w_k g_(i-k) of the mollified
// function, for samples g of step h and a width eps >= h. Samples outside the
// grid count as 0.
func Mollify(g []float64, h, eps float64) []float64 {
	// region mollify
	m := int(eps / h)
	w := make([]float64, 2*m+1)
	sum := 0.0
	for k := -m; k <= m; k++ {
		w[k+m] = Bump(float64(k) * h / eps)
		sum += w[k+m]
	}
	s := make([]float64, len(g))
	for i := range g {
		for k := -m; k <= m; k++ {
			if j := i - k; j >= 0 && j < len(g) {
				s[i] += w[k+m] / sum * g[j]
			}
		}
	}
	return s
	// endregion
}

// Kind is the kind of a distribution in Pair.
type Kind int

// The kinds of distributions: a point mass C delta_A, a density G, and the
// principal value of 1/x.
const (
	Point Kind = iota
	Density
	PV
)

// Dist is a distribution on R of one of the three kinds.
type Dist struct {
	Kind Kind
	C, A float64
	G    func(float64) float64
}

// Pair returns <d, phi> for a test function phi with support in [-r, r],
// with n subintervals of [-r, r] for a density and of [0, r] for the
// principal value.
func Pair(d Dist, phi func(float64) float64, r float64, n int) float64 {
	// region pairing
	switch d.Kind {
	case Point:
		return d.C * phi(d.A)
	case Density:
		h := 2 * r / float64(n)
		s := 0.0
		for i := range n {
			x := -r + (float64(i)+0.5)*h
			s += d.G(x) * phi(x)
		}
		return h * s
	default:
		h := r / float64(n)
		s := 0.0
		for i := range n {
			x := (float64(i) + 0.5) * h
			s += (phi(x) - phi(-x)) / x
		}
		return h * s
	}
	// endregion
}

// Potential returns u = E * f at the nodes -2 + a h, -2 + b h of [-2, 2]^2,
// for h = 2/n with n even, by the midpoint rule on the n^2 cells of [-1, 1]^2.
func Potential(f func(x1, x2 float64) float64, n int) [][]float64 {
	h := 2 / float64(n)
	m := 2 * n
	// region poisson
	u := make([][]float64, m+1)
	for a := range m + 1 {
		u[a] = make([]float64, m+1)
		for b := range m + 1 {
			x1, x2 := -2+float64(a)*h, -2+float64(b)*h
			s := 0.0
			for i := range n {
				for j := range n {
					y1, y2 := -1+(float64(i)+0.5)*h, -1+(float64(j)+0.5)*h
					s += f(y1, y2) * math.Log(math.Hypot(x1-y1, x2-y2))
				}
			}
			u[a][b] = h * h / (2 * math.Pi) * s
		}
	}
	// endregion
	return u
}

// Difference solves v(x+h e1) + v(x-h e1) + v(x+h e2) + v(x-h e2) - 4 v(x) =
// h^2 f(x) at the interior nodes, with v = u on the boundary, by successive
// over-relaxation, and returns max |u - v| over the nodes.
func Difference(f func(x1, x2 float64) float64, u [][]float64, n int) float64 {
	h := 2 / float64(n)
	m := len(u) - 1
	v := make([][]float64, m+1)
	rhs := make([][]float64, m+1)
	for a := range m + 1 {
		v[a] = make([]float64, m+1)
		rhs[a] = make([]float64, m+1)
		for b := range m + 1 {
			if a == 0 || b == 0 || a == m || b == m {
				v[a][b] = u[a][b]
			}
			rhs[a][b] = h * h * f(-2+float64(a)*h, -2+float64(b)*h)
		}
	}
	omega := 2 / (1 + math.Sin(math.Pi/float64(m)))
	for range 100000 {
		change := 0.0
		for a := 1; a < m; a++ {
			for b := 1; b < m; b++ {
				gs := (v[a+1][b] + v[a-1][b] + v[a][b+1] + v[a][b-1] - rhs[a][b]) / 4
				d := omega * (gs - v[a][b])
				v[a][b] += d
				change = math.Max(change, math.Abs(d))
			}
		}
		if change < 1e-14 {
			break
		}
	}
	diff := 0.0
	for a := range m + 1 {
		for b := range m + 1 {
			diff = math.Max(diff, math.Abs(u[a][b]-v[a][b]))
		}
	}
	return diff
}

// Poisson runs alg:lcvx-poisson and returns max |u - v| for an even n.
func Poisson(f func(x1, x2 float64) float64, n int) float64 {
	return Difference(f, Potential(f, n), n)
}
