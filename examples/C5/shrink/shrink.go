// Package shrink has the programs of Chapter 4 of C5: ridge regression by the SVD, the lasso by coordinate descent
// with warm starts along a grid of penalty weights, the lasso path by least angle regression with the lasso
// modification, the optimality conditions of the lasso, and the simulated sparse problems of the last section. It
// reads the red wines of examples/C5/data with the loader of examples/C5/dataset, and the SVD is the Golub-Reinsch
// program of examples/C3/svd.
//
// The lasso here minimizes ||y - X b||^2 / (2n) + lam ||b||_1, and ridge regression minimizes ||y - X b||^2 +
// lam ||b||^2, as in P2. Random numbers come from the generator SplitMix64 of examples/C5/cluster, which
// figs/C5/_rgl.py implements bit for bit, so that the Go tests and the figure programs use the same test wines
// and the same simulated problems.
package shrink

import (
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

// Problem is a regression problem with n rows and p columns. The columns of X are stored as the rows of Cols, and
// Sq[j] is ||x_j||^2 / n.
type Problem struct {
	N, P int
	Cols [][]float64
	Y    []float64
	Sq   []float64
}

// NewProblem returns the problem with the n by p matrix X, given by its rows, and the response y.
func NewProblem(X [][]float64, y []float64) *Problem {
	n, p := len(X), len(X[0])
	q := &Problem{N: n, P: p, Cols: make([][]float64, p), Y: append([]float64(nil), y...), Sq: make([]float64, p)}
	for j := range p {
		q.Cols[j] = make([]float64, n)
		for i := range n {
			q.Cols[j][i] = X[i][j]
		}
		q.Sq[j] = dot(q.Cols[j], q.Cols[j]) / float64(n)
	}
	return q
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Soft returns the soft thresholding sign(z) max(|z| - t, 0).
func Soft(z, t float64) float64 {
	switch {
	case z > t:
		return z - t
	case z < -t:
		return z + t
	}
	return 0
}

// Residual returns y - X b.
func (q *Problem) Residual(b []float64) []float64 {
	r := append([]float64(nil), q.Y...)
	for j, c := range q.Cols {
		if b[j] != 0 {
			for i := range r {
				r[i] -= c[i] * b[j]
			}
		}
	}
	return r
}

// Corr returns the vector X^T r / n.
func (q *Problem) Corr(r []float64) []float64 {
	c := make([]float64, q.P)
	for j, col := range q.Cols {
		c[j] = dot(col, r) / float64(q.N)
	}
	return c
}

// Objective returns ||y - X b||^2 / (2n) + lam ||b||_1.
func (q *Problem) Objective(b []float64, lam float64) float64 {
	r := q.Residual(b)
	l1 := 0.0
	for _, v := range b {
		l1 += math.Abs(v)
	}
	return dot(r, r)/(2*float64(q.N)) + lam*l1
}

// LamMax returns ||X^T y||_inf / n, the smallest weight at which b = 0 solves the lasso.
func (q *Problem) LamMax() float64 {
	m := 0.0
	for _, v := range q.Corr(q.Y) {
		m = math.Max(m, math.Abs(v))
	}
	return m
}

// KKT returns how far b is from the optimality conditions of the lasso at lam: the largest of |c_j - lam sign(b_j)|
// over b_j != 0 and of |c_j| - lam over b_j = 0, where c = X^T (y - X b) / n. It is at most 0 at a solution, up to
// rounding.
func (q *Problem) KKT(b []float64, lam float64) float64 {
	c := q.Corr(q.Residual(b))
	worst := math.Inf(-1)
	for j, v := range b {
		var e float64
		if v != 0 {
			e = math.Abs(c[j] - lam*math.Copysign(1, v))
		} else {
			e = math.Abs(c[j]) - lam
		}
		worst = math.Max(worst, e)
	}
	return worst
}

// Grid returns m weights from hi down to hi * ratio, equally spaced on the log scale.
func Grid(hi, ratio float64, m int) []float64 {
	g := make([]float64, m)
	for k := range m {
		g[k] = hi * math.Pow(ratio, float64(k)/float64(m-1))
	}
	return g
}

// Wines is the split of the red wines into a training set and a test set. The measurements of both are
// standardized with the means and the scales of the training wines, the scale of a column being the square root
// of the mean of its squared deviations, so that each training column has the mean 0 and ||x_j||^2 = n. The
// response of the training problem is the quality minus its training mean Ybar.
type Wines struct {
	Names       []string
	Train, Test []int // the rows of the file, counted from 0
	Fit         *Problem
	ZTest       [][]float64
	YTest       []float64
	Ybar        float64
	Mean, Scale []float64
}

// TestRows returns the m rows of a test set out of n: a uniform number is drawn for each row in the order of the
// file by the generator with the given seed, and the m rows with the smallest numbers form the test set. Both
// sets are returned in the order of the file.
func TestRows(n, m int, seed uint64) (train, test []int) {
	r := cluster.NewRng(seed)
	u := make([]float64, n)
	for i := range u {
		u[i] = r.Float()
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return u[idx[a]] < u[idx[b]] })
	test = append(test, idx[:m]...)
	train = append(train, idx[m:]...)
	sort.Ints(test)
	sort.Ints(train)
	return train, test
}

// Seed is the seed of the test set of the wines, and TestSize its size.
const (
	Seed     = 4
	TestSize = 400
)

// LoadWines reads the wines from dir and splits them with TestRows(1599, TestSize, Seed).
func LoadWines(dir string) (*Wines, error) { return LoadSplit(dir, Seed) }

// LoadSplit is LoadWines with the test set of TestRows for another seed.
func LoadSplit(dir string, seed uint64) (*Wines, error) {
	t, err := dataset.Wine(dir)
	if err != nil {
		return nil, err
	}
	y := make([]float64, len(t.Label))
	for i, s := range t.Label {
		y[i] = float64(s[0] - '0')
	}
	train, test := TestRows(len(y), TestSize, seed)
	p := len(t.Names)
	w := &Wines{Names: t.Names, Train: train, Test: test, Mean: make([]float64, p), Scale: make([]float64, p)}
	n := float64(len(train))
	for _, i := range train {
		w.Ybar += y[i] / n
		for j := range p {
			w.Mean[j] += t.X[i][j] / n
		}
	}
	for _, i := range train {
		for j := range p {
			d := t.X[i][j] - w.Mean[j]
			w.Scale[j] += d * d / n
		}
	}
	for j := range p {
		w.Scale[j] = math.Sqrt(w.Scale[j])
	}
	z := func(x []float64) []float64 {
		v := make([]float64, p)
		for j := range p {
			v[j] = (x[j] - w.Mean[j]) / w.Scale[j]
		}
		return v
	}
	var Z [][]float64
	var yc []float64
	for _, i := range train {
		Z = append(Z, z(t.X[i]))
		yc = append(yc, y[i]-w.Ybar)
	}
	w.Fit = NewProblem(Z, yc)
	for _, i := range test {
		w.ZTest = append(w.ZTest, z(t.X[i]))
		w.YTest = append(w.YTest, y[i])
	}
	return w, nil
}

// TestError returns the mean squared error of the prediction Ybar + z^T b over the test wines.
func (w *Wines) TestError(b []float64) float64 {
	s := 0.0
	for i, z := range w.ZTest {
		e := w.YTest[i] - w.Ybar - dot(z, b)
		s += e * e
	}
	return s / float64(len(w.ZTest))
}
