// Package nondivergence has the two algorithms of Chapter 10 of N11: a scheme
// with weights that are not negative for an equation without divergence form in
// the plane, and the upper contact set of a function with its slopes.
package nondivergence

import (
	"math"
	"math/rand"
)

// Matrix is a symmetric 2 x 2 matrix.
type Matrix struct{ A11, A12, A22 float64 }

// region scheme

// Weights returns the weights of the nine-point scheme for m in the directions
// (1,0), (0,1), (1,1), (1,-1), and false if one of them is negative.
func Weights(m Matrix) (w [4]float64, ok bool) {
	d := math.Abs(m.A12)
	w = [4]float64{m.A11 - d, m.A22 - d, math.Max(m.A12, 0), math.Max(-m.A12, 0)}
	return w, w[0] >= 0 && w[1] >= 0
}

// Solve finds the solution of -a:D^2 u = f at the points (i/n, j/n) of the unit
// square, with u = g on the boundary, by sweeps until no value changes by more
// than tol. It returns false if a weight is negative.
func Solve(n int, a func(i, j int) Matrix, f, g func(i, j int) float64, tol float64) ([][]float64, bool) {
	u, w := make([][]float64, n+1), make([][][4]float64, n+1)
	for i := range u {
		u[i], w[i] = make([]float64, n+1), make([][4]float64, n+1)
		for j := range u[i] {
			if i == 0 || j == 0 || i == n || j == n {
				u[i][j] = g(i, j)
				continue
			}
			var ok bool
			if w[i][j], ok = Weights(a(i, j)); !ok {
				return nil, false
			}
		}
	}
	h2 := 1 / float64(n*n)
	for change := math.Inf(1); change > tol; {
		change = 0
		for i := 1; i < n; i++ {
			for j := 1; j < n; j++ {
				c := w[i][j]
				s := h2*f(i, j) + c[0]*(u[i+1][j]+u[i-1][j]) + c[1]*(u[i][j+1]+u[i][j-1]) +
					c[2]*(u[i+1][j+1]+u[i-1][j-1]) + c[3]*(u[i+1][j-1]+u[i-1][j+1])
				v := s / (2 * (c[0] + c[1] + c[2] + c[3]))
				change = math.Max(change, math.Abs(v-u[i][j]))
				u[i][j] = v
			}
		}
	}
	return u, true
}

// endregion

// region contact

// Point is a point of the plane with the value of a function there.
type Point struct{ X, Y, U float64 }

// Contact takes the values u[i][j] at the points (xs[i], ys[j]), with NaN
// outside the domain, values on the boundary, and lists of slopes. It returns
// the smallest function env[i][j] >= u[i][j] that is a minimum of planes with
// these slopes, and the number of slopes for which the maximum of u(x) - p x is
// larger inside than on the boundary.
func Contact(xs, ys []float64, u [][]float64, edge []Point, ps, qs []float64) (env [][]float64, inner int) {
	env = make([][]float64, len(xs))
	for i := range env {
		env[i] = make([]float64, len(ys))
		for j := range env[i] {
			env[i][j] = math.Inf(1)
		}
	}
	row, low := make([]float64, len(ys)), make([]float64, len(ys))
	for _, p := range ps {
		for j := range ys { // the maximum over x for each y
			row[j], low[j] = math.Inf(-1), math.Inf(1)
			for i, x := range xs {
				if v := u[i][j] - p*x; v > row[j] {
					row[j] = v
				}
			}
		}
		for _, q := range qs {
			in, out := math.Inf(-1), math.Inf(-1)
			for j, y := range ys {
				if v := row[j] - q*y; v > in {
					in = v
				}
			}
			for _, e := range edge {
				if v := e.U - p*e.X - q*e.Y; v > out {
					out = v
				}
			}
			if in > out {
				inner++
			}
			top := math.Max(in, out) // the plane top + p x + q y lies above u
			for j, y := range ys {
				if v := top + q*y; v < low[j] {
					low[j] = v
				}
			}
		}
		for i, x := range xs {
			for j := range ys {
				env[i][j] = math.Min(env[i][j], low[j]+p*x)
			}
		}
	}
	return env, inner
}

// endregion

// region field

// Field returns a matrix for each point: the eigenvalues are lo and hi, and the
// direction of hi is random.
func Field(n int, lo, hi float64, seed int64) func(i, j int) Matrix {
	r := rand.New(rand.NewSource(seed))
	m := make([]Matrix, (n+1)*(n+1))
	for k := range m {
		s, c := math.Sincos(math.Pi * r.Float64())
		m[k] = Matrix{hi*c*c + lo*s*s, (hi - lo) * s * c, hi*s*s + lo*c*c}
	}
	return func(i, j int) Matrix { return m[i*(n+1)+j] }
}

// Oscillation returns the largest minus the smallest value of u at the points
// at distance at most r from the point (i0, j0), in units of the grid.
func Oscillation(u [][]float64, i0, j0, r int) float64 {
	low, high := math.Inf(1), math.Inf(-1)
	for i := i0 - r; i <= i0+r; i++ {
		for j := j0 - r; j <= j0+r; j++ {
			if (i-i0)*(i-i0)+(j-j0)*(j-j0) <= r*r {
				low, high = math.Min(low, u[i][j]), math.Max(high, u[i][j])
			}
		}
	}
	return high - low
}

// endregion
