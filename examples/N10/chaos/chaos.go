// Package chaos computes three measures of chaos (N10 Chapter 10). Lyapunov
// and LyapunovFlow give the Lyapunov exponents of a map or a flow from
// products of Jacobian matrices with QR steps (alg:chao-lyapunov). Laps counts
// the laps of the iterates of a unimodal map, whose growth is the topological
// entropy (alg:chao-laps). BoxDimension estimates the box-counting dimension
// of a finite set of points in the plane (alg:chao-box).
package chaos

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// Map is a map of R^d to itself, and Jacobian gives its matrix of partial
// derivatives at a point, row by row.
type (
	Map      func(x []float64) []float64
	Jacobian func(x []float64) [][]float64
)

// qr orthonormalizes the columns cols in place by the modified Gram-Schmidt
// method and returns the diagonal of R, the lengths that each column had
// after the earlier columns were taken out.
func qr(cols [][]float64) []float64 {
	r := make([]float64, len(cols))
	for j, v := range cols {
		for _, q := range cols[:j] {
			c := dot(q, v)
			for i := range v {
				v[i] -= c * q[i]
			}
		}
		r[j] = math.Sqrt(dot(v, v))
		for i := range v {
			v[i] /= r[j]
		}
	}
	return r
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// Lyapunov returns the Lyapunov exponents of f along the orbit of x, in
// decreasing order. It discards transient steps, then multiplies n Jacobian
// matrices onto an orthonormal frame, takes a QR step after each product and
// averages the logarithms of the diagonal of R.
func Lyapunov(f Map, jac Jacobian, x []float64, transient, n int) []float64 {
	// region lyapunov
	d := len(x)
	for k := 0; k < transient; k++ {
		x = f(x)
	}
	q := make([][]float64, d) // the columns of Q, start from the identity
	for j := range q {
		q[j] = make([]float64, d)
		q[j][j] = 1
	}
	sum := make([]float64, d)
	for k := 0; k < n; k++ {
		J := jac(x)
		for j := range q { // replace each column v by J v
			v := make([]float64, d)
			for i := range v {
				v[i] = dot(J[i], q[j])
			}
			q[j] = v
		}
		for j, r := range qr(q) {
			sum[j] += math.Log(r)
		}
		x = f(x)
	}
	for j := range sum {
		sum[j] /= float64(n)
	}
	return sum
	// endregion
}

// LyapunovFlow returns the Lyapunov exponents of the flow of y' = field(y)
// along the solution from x. It solves the equation together with its
// variational equation by the Runge-Kutta method of order 4 with the step h,
// takes a QR step every tau steps, and averages over the time n*tau*h after a
// transient of transient steps.
func LyapunovFlow(field Map, jac Jacobian, x []float64, h float64, tau, transient, n int) []float64 {
	d := len(x)
	ext := func(_ float64, y []float64) []float64 { // the state and d tangent vectors
		out := make([]float64, 0, d*(d+1))
		out = append(out, field(y[:d])...)
		J := jac(y[:d])
		for j := 0; j < d; j++ {
			v := y[d*(j+1) : d*(j+2)]
			for i := 0; i < d; i++ {
				out = append(out, dot(J[i], v))
			}
		}
		return out
	}
	y := make([]float64, d*(d+1))
	copy(y, x)
	for k := 0; k < transient; k++ {
		y = rk.RK4(ext, 0, y, h)
	}
	for j := 0; j < d; j++ { // the frame starts as the identity after the transient
		for i := 0; i < d; i++ {
			y[d*(j+1)+i] = 0
		}
		y[d*(j+1)+j] = 1
	}
	sum := make([]float64, d)
	for k := 0; k < n; k++ {
		for s := 0; s < tau; s++ {
			y = rk.RK4(ext, 0, y, h)
		}
		cols := make([][]float64, d)
		for j := range cols {
			cols[j] = y[d*(j+1) : d*(j+2)] // QR works in place on y
		}
		for j, r := range qr(cols) {
			sum[j] += math.Log(r)
		}
	}
	T := float64(n*tau) * h
	for j := range sum {
		sum[j] /= T
	}
	return sum
}

// KaplanYorke returns the dimension of Kaplan and Yorke of exponents in
// decreasing order: j + (l_1 + ... + l_j)/|l_{j+1}| for the largest j with
// l_1 + ... + l_j >= 0. It returns len(l) if all partial sums are positive and
// 0 if l_1 < 0.
func KaplanYorke(l []float64) float64 {
	s := 0.0
	for j, v := range l {
		if s+v < 0 {
			return float64(j) + s/math.Abs(v)
		}
		s += v
	}
	return float64(len(l))
}

// ErrTooMany says that n is too large: a unimodal map has at most 2^n laps
// of f^n, and Laps keeps the counts in an int64.
var ErrTooMany = errors.New("chaos: more than 62 iterates")

// Laps returns the numbers of laps of f, f^2, ..., f^n for a unimodal map f
// of [0, 1] with its turning point at c. Each lap of f^k is stored by the
// interval that f^k maps it onto; a lap whose image contains c in its
// interior splits into two laps of f^(k+1), and any other lap gives one.
func Laps(f func(float64) float64, c float64, n int) ([]int64, error) {
	if n > 62 {
		return nil, ErrTooMany
	}
	// region laps
	type iv struct{ lo, hi float64 }
	mk := func(a, b float64) iv { return iv{math.Min(a, b), math.Max(a, b)} }
	count := map[iv]int64{{0, 1}: 1}
	out := make([]int64, n)
	for k := 0; k < n; k++ {
		next := map[iv]int64{}
		var total int64
		for j, m := range count {
			if j.lo < c && c < j.hi {
				next[mk(f(j.lo), f(c))] += m
				next[mk(f(j.hi), f(c))] += m
				total += 2 * m
			} else {
				next[mk(f(j.lo), f(j.hi))] += m
				total += m
			}
		}
		count, out[k] = next, total
	}
	return out, nil
	// endregion
}

// Entropy estimates the entropy from lap counts as log(l_n / l_(n-1)).
func Entropy(laps []int64) float64 {
	n := len(laps)
	return math.Log(float64(laps[n-1]) / float64(laps[n-2]))
}

// BoxCount returns the number of squares [i eps, (i+1) eps) x [j eps, (j+1) eps)
// that contain a point of pts.
func BoxCount(pts [][2]float64, eps float64) int {
	seen := map[[2]int64]bool{}
	for _, p := range pts {
		seen[[2]int64{int64(math.Floor(p[0] / eps)), int64(math.Floor(p[1] / eps))}] = true
	}
	return len(seen)
}

// BoxDimension fits a line to log N(eps) against log(1/eps) for the sizes
// eps in sizes, by least squares, and returns its slope.
func BoxDimension(pts [][2]float64, sizes []float64) float64 {
	// region box
	var sx, sy, sxx, sxy float64
	for _, eps := range sizes {
		x := math.Log(1 / eps)
		y := math.Log(float64(BoxCount(pts, eps)))
		sx, sy, sxx, sxy = sx+x, sy+y, sxx+x*x, sxy+x*y
	}
	m := float64(len(sizes))
	return (m*sxy - sx*sy) / (m*sxx - sx*sx)
	// endregion
}

// Dyadic returns the sizes 2^-k for k = k0, ..., k1.
func Dyadic(k0, k1 int) []float64 {
	var s []float64
	for k := k0; k <= k1; k++ {
		s = append(s, math.Ldexp(1, -k))
	}
	return s
}

// Henon returns the Hénon map (x, y) -> (1 - a x^2 + y, b x) and its Jacobian.
func Henon(a, b float64) (Map, Jacobian) {
	return func(x []float64) []float64 { return []float64{1 - a*x[0]*x[0] + x[1], b * x[0]} },
		func(x []float64) [][]float64 { return [][]float64{{-2 * a * x[0], 1}, {b, 0}} }
}

// Cat returns the cat map (x, y) -> (2x + y, x + y) mod 1 and its Jacobian.
func Cat() (Map, Jacobian) {
	return func(x []float64) []float64 {
			return []float64{math.Mod(2*x[0]+x[1], 1), math.Mod(x[0]+x[1], 1)}
		},
		func([]float64) [][]float64 { return [][]float64{{2, 1}, {1, 1}} }
}

// Lorenz returns the field of the Lorenz system with the parameters sigma,
// rho and beta, and its Jacobian.
func Lorenz(sigma, rho, beta float64) (Map, Jacobian) {
	return func(y []float64) []float64 {
			return []float64{sigma * (y[1] - y[0]), y[0]*(rho-y[2]) - y[1], y[0]*y[1] - beta*y[2]}
		},
		func(y []float64) [][]float64 {
			return [][]float64{{-sigma, sigma, 0}, {rho - y[2], -1, -y[0]}, {y[1], y[0], -beta}}
		}
}

// Orbit returns n points of the orbit of x under f after transient steps.
func Orbit(f Map, x []float64, transient, n int) [][2]float64 {
	for k := 0; k < transient; k++ {
		x = f(x)
	}
	pts := make([][2]float64, n)
	for k := range pts {
		x = f(x)
		pts[k] = [2]float64{x[0], x[1]}
	}
	return pts
}
