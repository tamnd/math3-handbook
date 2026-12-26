package subspace

import (
	"math"
	"math/big"
	"sort"
)

// region minima

// Norm returns |G x|, the largest absolute value of a coordinate of G x. It
// is the norm of the body |(G x)_i| <= 1.
func Norm(g [][]float64, x []int64) float64 {
	m := 0.0
	for _, row := range g {
		s := 0.0
		for j, c := range row {
			s += c * float64(x[j])
		}
		m = max(m, math.Abs(s))
	}
	return m
}

// Minima returns the successive minima of the body |(G x)_i| <= 1 for the
// lattice Z^n, and integer vectors that attain them. First the columns of G
// are reduced by the LLL algorithm, which gives a unimodular U. The columns
// of G U are n independent lattice vectors, so lambda_n is at most the
// largest of their norms t. Every x with norm at most t is U y with y in a
// box that the inverse of G U gives, and the search in this box is complete.
func Minima(g [][]float64) ([]float64, [][]int64) {
	n := len(g)
	h, u := reduce(g)
	inv := inverse(h)
	t := 0.0
	for j := 0; j < n; j++ {
		t = max(t, Norm(g, column(u, j)))
	}
	t *= 1 + 1e-9
	bound := make([]int64, n)
	for j := range bound {
		s := 0.0
		for _, c := range inv[j] {
			s += math.Abs(c)
		}
		bound[j] = int64(math.Floor(t * s))
	}
	type point struct {
		x    []int64
		norm float64
	}
	var pts []point
	y := make([]int64, n)
	var walk func(i int)
	walk = func(i int) {
		if i == n {
			if !positive(y) {
				return
			}
			x := times(u, y)
			if !positive(x) {
				for i := range x {
					x[i] = -x[i]
				}
			}
			if v := Norm(g, x); v <= t {
				pts = append(pts, point{x, v})
			}
			return
		}
		for c := -bound[i]; c <= bound[i]; c++ {
			y[i] = c
			walk(i + 1)
		}
	}
	walk(0)
	sort.SliceStable(pts, func(a, b int) bool { return pts[a].norm < pts[b].norm })
	var lam []float64
	var vec [][]int64
	for _, p := range pts {
		if rank(append(vec, p.x)) > len(vec) {
			vec = append(vec, p.x)
			lam = append(lam, p.norm)
			if len(vec) == n {
				break
			}
		}
	}
	return lam, vec
}

// endregion

// reduce returns G U with LLL-reduced columns, for the parameter 3/4, and U.
func reduce(g [][]float64) ([][]float64, [][]int64) {
	n := len(g)
	b := make([][]float64, n) // b[j] is column j of G U
	u := make([][]int64, n)   // u[j] is column j of U
	for j := 0; j < n; j++ {
		b[j] = make([]float64, n)
		u[j] = make([]int64, n)
		for i := 0; i < n; i++ {
			b[j][i] = g[i][j]
		}
		u[j][j] = 1
	}
	for k := 1; k < n; {
		star, _ := gramSchmidt(b)
		for j := k - 1; j >= 0; j-- {
			r := math.Round(dot(b[k], star[j]) / dot(star[j], star[j]))
			if r != 0 {
				for i := 0; i < n; i++ {
					b[k][i] -= r * b[j][i]
					u[k][i] -= int64(r) * u[j][i]
				}
			}
		}
		star, mu := gramSchmidt(b)
		if dot(star[k], star[k]) >= (0.75-mu[k][k-1]*mu[k][k-1])*dot(star[k-1], star[k-1]) {
			k++
		} else {
			b[k], b[k-1] = b[k-1], b[k]
			u[k], u[k-1] = u[k-1], u[k]
			k = max(k-1, 1)
		}
	}
	h := make([][]float64, n)
	uu := make([][]int64, n)
	for i := 0; i < n; i++ {
		h[i] = make([]float64, n)
		uu[i] = make([]int64, n)
		for j := 0; j < n; j++ {
			h[i][j] = b[j][i]
			uu[i][j] = u[j][i]
		}
	}
	return h, uu
}

func gramSchmidt(b [][]float64) ([][]float64, [][]float64) {
	n := len(b)
	star := make([][]float64, n)
	mu := make([][]float64, n)
	for k := 0; k < n; k++ {
		star[k] = append([]float64(nil), b[k]...)
		mu[k] = make([]float64, n)
		for j := 0; j < k; j++ {
			mu[k][j] = dot(b[k], star[j]) / dot(star[j], star[j])
			for i := range star[k] {
				star[k][i] -= mu[k][j] * star[j][i]
			}
		}
	}
	return star, mu
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// inverse returns the inverse of a by Gaussian elimination with pivoting.
func inverse(a [][]float64) [][]float64 {
	n := len(a)
	m := make([][]float64, n)
	for i := range m {
		m[i] = make([]float64, 2*n)
		copy(m[i], a[i])
		m[i][n+i] = 1
	}
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		m[c], m[p] = m[p], m[c]
		for r := 0; r < n; r++ {
			if r != c {
				f := m[r][c] / m[c][c]
				for k := c; k < 2*n; k++ {
					m[r][k] -= f * m[c][k]
				}
			}
		}
	}
	inv := make([][]float64, n)
	for i := range inv {
		inv[i] = make([]float64, n)
		for j := range inv[i] {
			inv[i][j] = m[i][n+j] / m[i][i]
		}
	}
	return inv
}

func column(u [][]int64, j int) []int64 {
	c := make([]int64, len(u))
	for i := range u {
		c[i] = u[i][j]
	}
	return c
}

func times(u [][]int64, y []int64) []int64 {
	x := make([]int64, len(u))
	for i := range u {
		for j, c := range u[i] {
			x[i] += c * y[j]
		}
	}
	return x
}

// positive reports whether the first nonzero coordinate of y is positive. It
// keeps one of y and -y and leaves out 0, and it fixes the sign of x.
func positive(y []int64) bool {
	for _, c := range y {
		if c != 0 {
			return c > 0
		}
	}
	return false
}

// rank returns the rank of the integer vectors, by exact elimination.
func rank(vs [][]int64) int {
	rows := make([][]*big.Rat, len(vs))
	for i, v := range vs {
		rows[i] = make([]*big.Rat, len(v))
		for j, c := range v {
			rows[i][j] = new(big.Rat).SetInt64(c)
		}
	}
	r := 0
	for c := 0; len(rows) > 0 && c < len(rows[0]) && r < len(rows); c++ {
		p := -1
		for i := r; i < len(rows); i++ {
			if rows[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		rows[r], rows[p] = rows[p], rows[r]
		for i := r + 1; i < len(rows); i++ {
			if rows[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(rows[i][c], rows[r][c])
			for k := c; k < len(rows[i]); k++ {
				rows[i][k].Sub(rows[i][k], new(big.Rat).Mul(f, rows[r][k]))
			}
		}
		r++
	}
	return r
}

// region parametric

// Parametric returns the matrix G of the body Pi_c(Q), the rows of M divided
// by Q^c_i, so that |x| for this body is |G x|.
func Parametric(m [][]float64, c []float64, q float64) [][]float64 {
	g := make([][]float64, len(m))
	for i, row := range m {
		g[i] = make([]float64, len(row))
		for j, a := range row {
			g[i][j] = a * math.Pow(q, -c[i])
		}
	}
	return g
}

// TwoRoots returns the matrix of the forms x_0, √2 x_0 - x_1 and
// √3 x_0 - x_2 of the example in Section 9.3.
func TwoRoots() [][]float64 {
	return [][]float64{{1, 0, 0}, {math.Sqrt2, -1, 0}, {sqrt3, 0, -1}}
}

// endregion

// region davenport

// Davenport takes the body |(G x)_i| <= 1, a vector v_1 that attains
// lambda_1 and k with |(G v_1)_k| = lambda_1. It divides the bound of the
// k-th form by R, that is, it multiplies row k of G by R, and returns the
// minima lambda of the first body and nu of the new one.
func Davenport(g [][]float64, r float64) (lam, nu []float64) {
	lam, v := Minima(g)
	k, best := 0, -1.0
	for i, row := range g {
		s := 0.0
		for j, c := range row {
			s += c * float64(v[0][j])
		}
		if math.Abs(s) > best {
			k, best = i, math.Abs(s)
		}
	}
	h := make([][]float64, len(g))
	for i, row := range g {
		h[i] = append([]float64(nil), row...)
		if i == k {
			for j := range h[i] {
				h[i][j] *= r
			}
		}
	}
	nu, _ = Minima(h)
	return lam, nu
}

// endregion
