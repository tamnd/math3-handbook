package nystrom

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N24/layers"
)

// LogWeight returns the weight R_j(t) for t - t_j = d and the 2n nodes
// t_j = pi j/n. The sum of R_j(t) f(t_j) is the integral over s of
// log(4 sin^2((t-s)/2)) f(s), for each trigonometric polynomial f in the span
// of 1, cos ms, sin ms for m < n, and cos ns.
func LogWeight(n int, d float64) float64 {
	// region weight
	sum := 0.0
	for m := 1; m < n; m++ {
		sum += math.Cos(float64(m)*d) / float64(m)
	}
	N := float64(n)
	return -2*math.Pi/N*sum - math.Pi/(N*N)*math.Cos(N*d)
	// endregion
}

// logWeights returns R_j(t_i), which depends on i - j only.
func logWeights(n int) []float64 {
	r := make([]float64, 2*n)
	for l := range r {
		r[l] = LogWeight(n, math.Pi*float64(l)/float64(n))
	}
	return r
}

// SymmMatrix returns the matrix of Symm's equation S_0 psi = f on a curve with
// 2n nodes, for the unknown numbers g_j = psi(gamma(t_j)) |gamma'(t_j)|.
func SymmMatrix(c layers.Curve, n int) [][]float64 {
	// region symm
	q := c.Nodes(2 * n)
	r := logWeights(n)
	a := make([][]float64, 2*n)
	for i := range a {
		a[i] = make([]float64, 2*n)
		for j := range a[i] {
			smooth := q.Speed[i]
			if i != j {
				s := math.Sin(math.Pi * float64(i-j) / float64(2*n))
				smooth = math.Hypot(q.X[i]-q.X[j], q.Y[i]-q.Y[j]) / math.Abs(2*s)
			}
			l := (i - j + 2*n) % (2 * n)
			a[i][j] = -r[l]/(4*math.Pi) - math.Log(smooth)/float64(2*n)
		}
	}
	// endregion
	return a
}

// Symm solves Symm's equation and returns the values of psi |gamma'| at the
// 2n nodes.
func Symm(c layers.Curve, n int, f func(x, y float64) float64) []float64 {
	q := c.Nodes(2 * n)
	b := make([]float64, 2*n)
	for i := range b {
		b[i] = f(q.X[i], q.Y[i])
	}
	return layers.Solve(SymmMatrix(c, n), b)
}

// SecondKind returns the matrix of K - 1/2 on a curve with n nodes, the
// equation of the double layer potential.
func SecondKind(c layers.Curve, n int) [][]float64 {
	q := c.Nodes(n)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = q.Kernel(i, j) * q.W[j]
		}
		a[i][i] -= 0.5
	}
	return a
}
