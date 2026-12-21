package shrink

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// Sparse is the true vector of a simulated problem with p coefficients: (1, -1, 1, ...) on the first k
// coordinates and 0 on the others.
func Sparse(p, k int) []float64 {
	b := make([]float64, p)
	for j := range k {
		b[j] = 1 - 2*float64(j%2)
	}
	return b
}

// Simulate draws a simulated problem with n rows: the generator with the seed 1000 n + trial gives the n by p
// matrix X of independent standard normal numbers, row by row, and then the noise e of n independent normal numbers
// of standard deviation sigma. It returns the problem with y = X beta + e, and e.
func Simulate(n, trial int, beta []float64, sigma float64) (*Problem, []float64) {
	r := cluster.NewRng(uint64(1000*n + trial))
	p := len(beta)
	X := make([][]float64, n)
	for i := range X {
		X[i] = make([]float64, p)
		for j := range X[i] {
			X[i][j] = r.Normal()
		}
	}
	e := make([]float64, n)
	y := make([]float64, n)
	for i := range e {
		e[i] = sigma * r.Normal()
		y[i] = dot(X[i], beta) + e[i]
	}
	return NewProblem(X, y), e
}

// SimLam returns the weight 2 sigma sqrt(2 ln p / n) of the simulations.
func SimLam(n, p int, sigma float64) float64 {
	return 2 * sigma * math.Sqrt(2*math.Log(float64(p))/float64(n))
}

// Outcome is the result of the lasso on one simulated problem: whether the set of its nonzero coefficients is the
// support of beta, whether lam >= 2 ||X^T e||_inf / n, and the prediction error ||X (b - beta)||^2 / n.
type Outcome struct {
	Support, Event bool
	PredErr        float64
}

// Recover solves the lasso with the weight SimLam on the problem Simulate(n, trial, beta, sigma), by coordinate
// descent from 0 to the tolerance 1e-10.
func Recover(n, trial int, beta []float64, sigma float64) Outcome {
	q, e := Simulate(n, trial, beta, sigma)
	lam := SimLam(n, q.P, sigma)
	b := make([]float64, q.P)
	q.CD(b, lam, 1e-10, 100000, nil)
	o := Outcome{Support: true}
	for j := range b {
		if (b[j] != 0) != (beta[j] != 0) {
			o.Support = false
		}
	}
	m := 0.0
	for _, v := range q.Corr(e) {
		m = math.Max(m, math.Abs(v))
	}
	o.Event = lam >= 2*m
	d := make([]float64, q.P)
	for j := range d {
		d[j] = b[j] - beta[j]
	}
	for i := range q.N {
		s := 0.0
		for j := range d {
			s += q.Cols[j][i] * d[j]
		}
		o.PredErr += s * s / float64(q.N)
	}
	return o
}
