// Package linmodel tests linear hypotheses in the normal linear model, an
// example of P2 Chapter 12 (the normal linear model: Gauss-Markov and
// Cochran).
//
// FTest compares two nested designs by the F statistic of their residual
// sums of squares, from two QR fits of the package regress, and WaldF
// computes the same statistic from one fit and a matrix C of the hypothesis
// C beta = 0. GLS fits a model with a known covariance shape V by whitening
// with the Cholesky factor of V, and WLS is the case of a diagonal V. The
// package also gives the points of a joint confidence ellipse, Scheffe
// intervals, the Working-Hotelling band of a line, the sandwich covariance,
// the noncentral chi-squared and F laws, the power of the F test, and a
// simulation of the F statistic.
package linmodel

import (
	"errors"
	"math"
	"math/rand/v2"
	"sort"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
	"github.com/tamnd/math3-handbook/examples/P2/regress"
)

// ErrShape reports designs, responses or matrices of the wrong sizes.
var ErrShape = errors.New("linmodel: bad shape")

// ErrNotNested reports a reduced design with at least as many columns as
// the full design.
var ErrNotNested = errors.New("linmodel: the reduced design is not smaller")

// ErrNotPD reports a matrix that is not positive definite.
var ErrNotPD = errors.New("linmodel: the matrix is not positive definite")

// An FResult is the F test of a reduced model against a full model.
type FResult struct {
	F    float64 // the statistic ((RSS0 - RSS)/q) / (RSS/(n - p))
	Q    int     // the number of constraints, the first degrees of freedom
	DF   int     // n - p, the second degrees of freedom
	RSS0 float64 // the residual sum of squares of the reduced model
	RSS  float64 // the residual sum of squares of the full model
	P    float64 // the p-value P(F(q, n - p) > F)
}

// FTest fits y on the reduced design X0 and on the full design X and
// returns the F test of the reduced model. The column space of X0 must lie
// in that of X; the function checks only that X0 has fewer columns.
func FTest(X0, X [][]float64, y []float64) (*FResult, error) {
	full, err := regress.Fit(X, y)
	if err != nil {
		return nil, err
	}
	red, err := regress.Fit(X0, y)
	if err != nil {
		return nil, err
	}
	if red.P >= full.P {
		return nil, ErrNotNested
	}
	// region ftest
	q := full.P - red.P   // the number of constraints
	df := full.N - full.P // the degrees of freedom of the residual
	num := (red.RSS - full.RSS) / float64(q)
	F := num / (full.RSS / float64(df))
	p := dist.FSF(F, float64(q), float64(df))
	// endregion
	return &FResult{F: F, Q: q, DF: df, RSS0: red.RSS, RSS: full.RSS, P: p}, nil
}

// WaldF returns the F test of C beta = 0 from the fit m alone:
// F = (C b)^T [C (X^T X)^{-1} C^T]^{-1} (C b) / (q s^2). The q rows of C
// must be linearly independent. RSS0 - RSS is the numerator q F s^2.
func WaldF(m *regress.Model, C [][]float64) (*FResult, error) {
	q := len(C)
	if q == 0 || q > m.P {
		return nil, ErrShape
	}
	Cb := make([]float64, q)
	CG := make([][]float64, q) // C (X^T X)^{-1}
	for i, row := range C {
		if len(row) != m.P {
			return nil, ErrShape
		}
		Cb[i] = dot(row, m.Coef)
		CG[i] = make([]float64, m.P)
		for j := 0; j < m.P; j++ {
			for k := 0; k < m.P; k++ {
				CG[i][j] += row[k] * m.XtXInv[k][j]
			}
		}
	}
	M := make([][]float64, q) // C (X^T X)^{-1} C^T
	for i := range M {
		M[i] = make([]float64, q)
		for j := range M[i] {
			M[i][j] = dot(CG[i], C[j])
		}
	}
	L, err := Cholesky(M)
	if err != nil {
		return nil, err
	}
	z := forward(L, Cb) // z^T z = (Cb)^T M^{-1} (Cb)
	extra := dot(z, z)  // RSS0 - RSS
	df := m.N - m.P
	F := extra / float64(q) / m.S2
	return &FResult{F: F, Q: q, DF: df, RSS0: m.RSS + extra, RSS: m.RSS,
		P: dist.FSF(F, float64(q), float64(df))}, nil
}

// Cholesky returns the lower triangular L with V = L L^T, or ErrNotPD.
func Cholesky(V [][]float64) ([][]float64, error) {
	n := len(V)
	L := make([][]float64, n)
	for i := range L {
		if len(V[i]) != n {
			return nil, ErrShape
		}
		L[i] = make([]float64, n)
	}
	for j := 0; j < n; j++ {
		s := V[j][j]
		for k := 0; k < j; k++ {
			s -= L[j][k] * L[j][k]
		}
		if s <= 0 {
			return nil, ErrNotPD
		}
		L[j][j] = math.Sqrt(s)
		for i := j + 1; i < n; i++ {
			t := V[i][j]
			for k := 0; k < j; k++ {
				t -= L[i][k] * L[j][k]
			}
			L[i][j] = t / L[j][j]
		}
	}
	return L, nil
}

// GLS fits y on X when Cov Y = sigma^2 V with V positive definite. It
// factors V = L L^T, solves L X* = X and L y* = y, and fits y* on X* by
// QR. Coef, SE, T, S2 and XtXInv of the result belong to the GLS fit;
// Fitted, Resid and Hat are those of the whitened data.
func GLS(X [][]float64, y []float64, V [][]float64) (*regress.Model, error) {
	n := len(X)
	if len(y) != n || len(V) != n {
		return nil, ErrShape
	}
	L, err := Cholesky(V)
	if err != nil {
		return nil, err
	}
	// region whiten
	p := len(X[0])
	Xw := make([][]float64, n)
	for i := range Xw {
		Xw[i] = make([]float64, p)
	}
	col := make([]float64, n)
	for j := 0; j < p; j++ { // solve L x* = x for each column x of X
		for i := range col {
			col[i] = X[i][j]
		}
		for i, v := range forward(L, col) {
			Xw[i][j] = v
		}
	}
	yw := forward(L, y) // Cov(L^{-1} Y) = sigma^2 L^{-1} V L^{-T} = sigma^2 I
	// endregion
	return regress.Fit(Xw, yw)
}

// WLS fits y on X with the weights w_i > 0, that is GLS with
// V = diag(1/w_i): it multiplies row i of X and y_i by sqrt(w_i).
func WLS(X [][]float64, y, w []float64) (*regress.Model, error) {
	n := len(X)
	if len(y) != n || len(w) != n {
		return nil, ErrShape
	}
	Xw := make([][]float64, n)
	yw := make([]float64, n)
	for i := range X {
		if w[i] <= 0 {
			return nil, ErrNotPD
		}
		r := math.Sqrt(w[i])
		Xw[i] = make([]float64, len(X[i]))
		for j, v := range X[i] {
			Xw[i][j] = r * v
		}
		yw[i] = r * y[i]
	}
	return regress.Fit(Xw, yw)
}

// Ellipse returns k points on the boundary of the joint 1 - alpha
// confidence region of the coefficients i and j,
// {b : (b - bhat)^T S^{-1} (b - bhat) <= 2 F_{2, n-p, alpha}}, where S is
// the 2 by 2 block of s^2 (X^T X)^{-1} for the rows and columns i and j.
func Ellipse(m *regress.Model, i, j int, alpha float64, k int) [][2]float64 {
	// region ellipse
	a := m.S2 * m.XtXInv[i][i]
	b := m.S2 * m.XtXInv[i][j]
	c := m.S2 * m.XtXInv[j][j]
	l11 := math.Sqrt(a) // S = L L^T with L = [[l11, 0], [l21, l22]]
	l21 := b / l11
	l22 := math.Sqrt(c - l21*l21)
	r := math.Sqrt(2 * dist.UpperF(alpha, 2, float64(m.N-m.P)))
	pts := make([][2]float64, k)
	for t := range pts {
		th := 2 * math.Pi * float64(t) / float64(k)
		u, v := r*math.Cos(th), r*math.Sin(th) // a point of the circle of radius r
		pts[t] = [2]float64{m.Coef[i] + l11*u, m.Coef[j] + l21*u + l22*v}
	}
	// endregion
	return pts
}

// Scheffe returns the simultaneous interval for a^T beta,
// a^T bhat +- sqrt(d F_{d, n-p, alpha}) s sqrt(a^T (X^T X)^{-1} a). With
// d = p the intervals hold together for all a with the probability 1 - alpha.
func Scheffe(m *regress.Model, a []float64, d int, alpha float64) (lo, hi float64) {
	est := dot(a, m.Coef)
	q := 0.0
	for j := range a {
		for k := range a {
			q += a[j] * m.XtXInv[j][k] * a[k]
		}
	}
	h := math.Sqrt(float64(d)*dist.UpperF(alpha, float64(d), float64(m.N-m.P))) * math.Sqrt(m.S2*q)
	return est - h, est + h
}

// WorkingHotelling returns the Working-Hotelling band of a fitted line at
// x: the Scheffe interval for beta_0 + beta_1 x with d = 2.
func WorkingHotelling(m *regress.Model, x, alpha float64) (lo, hi float64) {
	return Scheffe(m, []float64{1, x}, 2, alpha)
}

// Sandwich returns the sandwich estimate of the covariance of the
// coefficients, (X^T X)^{-1} X^T diag(e_i^2) X (X^T X)^{-1}.
func Sandwich(m *regress.Model) [][]float64 {
	// region sandwich
	p := m.P
	meat := make([][]float64, p) // X^T diag(e_i^2) X
	for j := range meat {
		meat[j] = make([]float64, p)
	}
	for i, row := range m.X {
		e2 := m.Resid[i] * m.Resid[i]
		for j := 0; j < p; j++ {
			for k := 0; k < p; k++ {
				meat[j][k] += e2 * row[j] * row[k]
			}
		}
	}
	return mul(mul(m.XtXInv, meat), m.XtXInv)
	// endregion
}

// SandwichSE returns the square roots of the diagonal of Sandwich(m).
func SandwichSE(m *regress.Model) []float64 {
	S := Sandwich(m)
	se := make([]float64, m.P)
	for j := range se {
		se[j] = math.Sqrt(S[j][j])
	}
	return se
}

// poisson calls f(j) with the weights of the Poisson law of the mean mu,
// from j = 0 until the remaining weight is below 1e-15, and sums w_j f(j).
// It is accurate for mu up to about 1400.
func poisson(mu float64, f func(j int) float64) float64 {
	w := math.Exp(-mu)
	sum, total := 0.0, 0.0
	for j := 0; j < 100000; j++ {
		if j > 0 {
			w *= mu / float64(j)
		}
		sum += w * f(j)
		total += w
		if float64(j) > mu && 1-total < 1e-15 {
			break
		}
	}
	return sum
}

// NoncentralChiSquaredCDF returns P(W <= x) for W ~ chi^2(r, lambda), as
// the Poisson mixture of the laws chi^2(r + 2j) with the weights of the
// Poisson law of the mean lambda/2.
func NoncentralChiSquaredCDF(x, r, lambda float64) float64 {
	if x <= 0 {
		return 0
	}
	return poisson(lambda/2, func(j int) float64 { return dist.ChiSquaredCDF(x, r+2*float64(j)) })
}

// NoncentralFSF returns P(F > x) for F ~ F(q, m, lambda), the ratio
// (W/q)/(V/m) with W ~ chi^2(q, lambda) and V ~ chi^2(m) independent.
func NoncentralFSF(x, q, m, lambda float64) float64 {
	if x <= 0 {
		return 1
	}
	y := q * x / (q*x + m)
	return poisson(lambda/2, func(j int) float64 {
		return 1 - dist.RegIncBeta((q+2*float64(j))/2, m/2, y)
	})
}

// FPower returns the power of the F test of size alpha with q and m
// degrees of freedom at the noncentrality lambda.
func FPower(alpha, q, m, lambda float64) float64 {
	return NoncentralFSF(dist.UpperF(alpha, q, m), q, m, lambda)
}

// SimulateF draws reps responses Y = mean + sigma Z, with Z standard
// normal, from a generator seeded with seed, and returns the F statistics
// of the reduced design X0 against the full design X.
func SimulateF(X0, X [][]float64, mean []float64, sigma float64, reps int, seed uint64) ([]float64, error) {
	r := rand.New(rand.NewPCG(seed, seed^0x9e3779b97f4a7c15))
	out := make([]float64, reps)
	y := make([]float64, len(mean))
	for t := range out {
		for i, mu := range mean {
			y[i] = mu + sigma*r.NormFloat64()
		}
		res, err := FTest(X0, X, y)
		if err != nil {
			return nil, err
		}
		out[t] = res.F
	}
	return out, nil
}

// KS returns the Kolmogorov-Smirnov distance sup |F_n(x) - cdf(x)| between
// the empirical distribution function of the sample and cdf.
func KS(sample []float64, cdf func(float64) float64) float64 {
	s := append([]float64(nil), sample...)
	sort.Float64s(s)
	n := float64(len(s))
	d := 0.0
	for i, x := range s {
		c := cdf(x)
		d = math.Max(d, math.Max(float64(i+1)/n-c, c-float64(i)/n))
	}
	return d
}

// OneWay returns the designs of a one-way layout with the given group
// sizes: X0 is the column of ones, and X has the indicator columns of the
// groups, so that its coefficients are the group means.
func OneWay(sizes []int) (X0, X [][]float64) {
	k := len(sizes)
	for g, ng := range sizes {
		for t := 0; t < ng; t++ {
			row := make([]float64, k)
			row[g] = 1
			X = append(X, row)
			X0 = append(X0, []float64{1})
		}
	}
	return X0, X
}

// OneWayF returns the F statistic of the one-way analysis of variance,
// [sum_g n_g (ybar_g - ybar)^2 / (k - 1)] / [sum_g sum_t (y_gt - ybar_g)^2 / (n - k)].
func OneWayF(groups [][]float64) float64 {
	n, total := 0, 0.0
	for _, g := range groups {
		for _, v := range g {
			total += v
		}
		n += len(g)
	}
	grand := total / float64(n)
	between, within := 0.0, 0.0
	for _, g := range groups {
		mean := 0.0
		for _, v := range g {
			mean += v
		}
		mean /= float64(len(g))
		between += float64(len(g)) * (mean - grand) * (mean - grand)
		for _, v := range g {
			within += (v - mean) * (v - mean)
		}
	}
	k := len(groups)
	return between / float64(k-1) / (within / float64(n-k))
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// forward solves L z = b for a lower triangular L.
func forward(L [][]float64, b []float64) []float64 {
	z := make([]float64, len(b))
	for i := range b {
		s := b[i]
		for k := 0; k < i; k++ {
			s -= L[i][k] * z[k]
		}
		z[i] = s / L[i][i]
	}
	return z
}

func mul(A, B [][]float64) [][]float64 {
	C := make([][]float64, len(A))
	for i := range A {
		C[i] = make([]float64, len(B[0]))
		for k := range B {
			for j := range B[0] {
				C[i][j] += A[i][k] * B[k][j]
			}
		}
	}
	return C
}
