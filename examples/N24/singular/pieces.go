package singular

import "math"

// A Piece is the interval with the center C and the half length H.
type Piece struct{ C, H float64 }

// Pieces solves -1/pi times the integral of log|x-t| phi(t) dt = f(x) on some
// intervals without common points. On the piece i the density is
// d[i].At(u)/H for x = C + H u, with n coefficients.
//
// On the diagonal blocks the integral of a Chebyshev polynomial is known. In
// the other blocks the kernel is smooth, and the rule with the zeros of T_n
// is used.
func Pieces(p []Piece, f func(x float64) float64, n int) []Density {
	m := n * len(p)
	a, b := make([][]float64, m), make([]float64, m)
	node := make([]float64, n)
	for j := range node {
		node[j] = math.Cos(math.Pi * (float64(j) + 0.5) / float64(n))
	}
	for i := range p {
		for r, u := range node {
			x := p[i].C + p[i].H*u
			row := make([]float64, m)
			for q := range p {
				for k := 0; k < n; k++ {
					if q == i {
						row[q*n+k] = math.Log(2 / p[i].H)
						if k > 0 {
							row[q*n+k] = First(k, u) / float64(k)
						}
						continue
					}
					for _, v := range node {
						row[q*n+k] -= math.Log(math.Abs(x-p[q].C-p[q].H*v)) * First(k, v) / float64(n)
					}
				}
			}
			a[i*n+r], b[i*n+r] = row, f(x)
		}
	}
	c := solve(a, b)
	out := make([]Density, len(p))
	for i := range out {
		out[i] = c[i*n : (i+1)*n]
	}
	return out
}

// solve returns the solution of a x = b by elimination with row exchanges.
func solve(a [][]float64, b []float64) []float64 {
	n := len(b)
	for k := 0; k < n; k++ {
		best := k
		for i := k + 1; i < n; i++ {
			if math.Abs(a[i][k]) > math.Abs(a[best][k]) {
				best = i
			}
		}
		a[k], a[best] = a[best], a[k]
		b[k], b[best] = b[best], b[k]
		for i := k + 1; i < n; i++ {
			m := a[i][k] / a[k][k]
			for j := k; j < n; j++ {
				a[i][j] -= m * a[k][j]
			}
			b[i] -= m * b[k]
		}
	}
	x := make([]float64, n)
	for k := n - 1; k >= 0; k-- {
		x[k] = b[k]
		for j := k + 1; j < n; j++ {
			x[k] -= a[k][j] * x[j]
		}
		x[k] /= a[k][k]
	}
	return x
}
