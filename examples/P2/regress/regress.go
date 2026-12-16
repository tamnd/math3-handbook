// Package regress fits linear models by least squares, an example of P2
// Chapter 10 (least squares regression).
//
// Fit factors the design matrix by Householder reflections and returns a
// Model with the coefficients, the fitted values, the residuals, the hat
// values, the residual variance, the standard errors and the t statistics.
// The methods of a Model give the standardized residuals, Cook's distances,
// the leave-one-out cross-validation error by the shortcut, intervals for
// the coefficients and for the mean response, and R squared. The package
// also solves the normal equations by Cholesky's method, for a comparison
// with QR, and computes ridge estimates and variance inflation factors.
package regress

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

// ErrShape reports a design with fewer rows than columns, rows of
// different lengths, or a response of the wrong length.
var ErrShape = errors.New("regress: bad shape of the design or the response")

// ErrRank reports a design whose columns are linearly dependent, up to
// rounding.
var ErrRank = errors.New("regress: the columns of the design are dependent")

// QR holds a Householder QR factorization of an n by p matrix A with
// n >= p: A = QR, where Q is a product of p reflections and R is upper
// triangular.
type QR struct {
	n, p int
	r    [][]float64 // R in the rows 0 to p-1, on and above the diagonal
	v    [][]float64 // v[k] has length n-k; H_k = I - 2 v v^T / (v^T v)
}

// HouseholderQR factors A. It returns ErrRank when a column is, up to
// rounding, in the span of the columns before it.
func HouseholderQR(A [][]float64) (*QR, error) {
	n, p, err := shape(A)
	if err != nil {
		return nil, err
	}
	R := clone(A)
	f := &QR{n: n, p: p, r: R, v: make([][]float64, p)}
	scale := 0.0 // the largest column norm, for the rank test
	for j := 0; j < p; j++ {
		scale = math.Max(scale, colNorm(R, j, 0))
	}
	for k := 0; k < p; k++ {
		// region householder
		norm := colNorm(R, k, k) // the length of the column below row k
		if norm <= 1e-13*scale {
			return nil, ErrRank // column k is in the span of the others
		}
		alpha := -math.Copysign(norm, R[k][k])
		v := make([]float64, n-k)
		for i := k; i < n; i++ {
			v[i-k] = R[i][k]
		}
		v[0] -= alpha // v = a - alpha e_1, with no cancellation
		vv := dot(v, v)
		for j := k; j < p; j++ { // apply H = I - 2 v v^T / (v^T v)
			s := 0.0
			for i := k; i < n; i++ {
				s += v[i-k] * R[i][j]
			}
			s *= 2 / vv
			for i := k; i < n; i++ {
				R[i][j] -= s * v[i-k]
			}
		}
		// endregion
		f.v[k] = v
	}
	return f, nil
}

// QtMul returns Q^T y, by the reflections H_0, ..., H_{p-1} in turn.
func (f *QR) QtMul(y []float64) []float64 {
	z := append([]float64(nil), y...)
	for k := 0; k < f.p; k++ {
		reflect(f.v[k], z[k:])
	}
	return z
}

// R returns the p by p upper triangular factor.
func (f *QR) R() [][]float64 {
	R := make([][]float64, f.p)
	for i := range R {
		R[i] = make([]float64, f.p)
		copy(R[i][i:], f.r[i][i:f.p])
	}
	return R
}

// Solve returns the least squares solution of A b = y: it solves
// R b = (Q^T y)_{1..p} by back substitution.
func (f *QR) Solve(y []float64) []float64 {
	z := f.QtMul(y)
	return backSolve(f.r, z[:f.p])
}

// Q1 returns the n by p matrix of the first p columns of Q, an orthonormal
// basis of the column space of A.
func (f *QR) Q1() [][]float64 {
	Q := make([][]float64, f.n)
	for i := range Q {
		Q[i] = make([]float64, f.p)
	}
	e := make([]float64, f.n)
	for j := 0; j < f.p; j++ {
		clear(e)
		e[j] = 1
		for k := f.p - 1; k >= 0; k-- { // Q e_j = H_0 ... H_{p-1} e_j
			reflect(f.v[k], e[k:])
		}
		for i := range Q {
			Q[i][j] = e[i]
		}
	}
	return Q
}

// A Model is a least squares fit of the response Y on the columns of the
// design X, with n rows and p columns.
type Model struct {
	X      [][]float64 // the design, n by p
	Y      []float64   // the response, length n
	N, P   int         // the numbers of rows and columns
	Coef   []float64   // the estimate beta-hat, length p
	Fitted []float64   // the fitted values X beta-hat
	Resid  []float64   // the residuals Y - X beta-hat
	Hat    []float64   // the hat values h_ii, the diagonal of H
	RSS    float64     // the residual sum of squares
	S2     float64     // RSS / (n - p), the estimate of sigma^2
	SE     []float64   // the standard errors s sqrt(((X^T X)^{-1})_jj)
	T      []float64   // the t statistics Coef_j / SE_j
	XtXInv [][]float64 // (X^T X)^{-1} = R^{-1} R^{-T}
}

// Fit fits y on the columns of X by Householder QR. It needs n > p so
// that S2 is defined.
func Fit(X [][]float64, y []float64) (*Model, error) {
	n, p, err := shape(X)
	if err != nil {
		return nil, err
	}
	if len(y) != n || n <= p {
		return nil, ErrShape
	}
	f, err := HouseholderQR(X)
	if err != nil {
		return nil, err
	}
	m := &Model{X: clone(X), Y: append([]float64(nil), y...), N: n, P: p}
	m.Coef = f.Solve(y)
	m.Fitted = matVec(X, m.Coef)
	m.Resid = make([]float64, n)
	for i := range y {
		m.Resid[i] = y[i] - m.Fitted[i]
		m.RSS += m.Resid[i] * m.Resid[i]
	}
	m.S2 = m.RSS / float64(n-p)
	m.Hat = make([]float64, n)
	for i, row := range f.Q1() {
		m.Hat[i] = dot(row, row) // h_ii is the squared length of row i of Q_1
		if m.Hat[i] > 1-1e-12 {
			m.Hat[i] = 1 // the fit passes through point i
		}
	}
	Rinv := upperInverse(f.r, p)
	m.XtXInv = make([][]float64, p)
	m.SE = make([]float64, p)
	m.T = make([]float64, p)
	for i := 0; i < p; i++ {
		m.XtXInv[i] = make([]float64, p)
		for j := 0; j < p; j++ {
			for k := max(i, j); k < p; k++ {
				m.XtXInv[i][j] += Rinv[i][k] * Rinv[j][k]
			}
		}
	}
	for j := 0; j < p; j++ {
		m.SE[j] = math.Sqrt(m.S2 * m.XtXInv[j][j])
		m.T[j] = m.Coef[j] / m.SE[j]
	}
	return m, nil
}

// PValues returns the two-sided p-values 2 P(T > |t_j|) of the tests of
// beta_j = 0, with T a t variable with n - p degrees of freedom.
func (m *Model) PValues() []float64 {
	pv := make([]float64, m.P)
	for j, t := range m.T {
		pv[j] = 2 * dist.TSF(math.Abs(t), float64(m.N-m.P))
	}
	return pv
}

// CoefInterval returns the interval Coef_j -+ t_{n-p, alpha/2} SE_j, of
// level 1 - alpha.
func (m *Model) CoefInterval(j int, alpha float64) (lo, hi float64) {
	w := dist.UpperT(alpha/2, float64(m.N-m.P)) * m.SE[j]
	return m.Coef[j] - w, m.Coef[j] + w
}

// Predict returns the fitted value x0^T beta-hat at the row x0, its
// standard error s sqrt(x0^T (X^T X)^{-1} x0) as an estimate of the mean
// response, and the standard error s sqrt(1 + x0^T (X^T X)^{-1} x0) for
// the prediction of a new response.
func (m *Model) Predict(x0 []float64) (yhat, seMean, sePred float64) {
	q := dot(x0, matVec(m.XtXInv, x0))
	return dot(x0, m.Coef), math.Sqrt(m.S2 * q), math.Sqrt(m.S2 * (1 + q))
}

// StandardizedResiduals returns e_i / (s sqrt(1 - h_ii)).
func (m *Model) StandardizedResiduals() []float64 {
	r := make([]float64, m.N)
	s := math.Sqrt(m.S2)
	for i, e := range m.Resid {
		r[i] = e / (s * math.Sqrt(1-m.Hat[i]))
	}
	return r
}

// CooksDistance returns D_i = e_i^2 h_ii / (p s^2 (1 - h_ii)^2). A point
// with h_ii = 1 gets NaN or +Inf, as do its standardized residual and the
// cross-validation error.
func (m *Model) CooksDistance() []float64 {
	d := make([]float64, m.N)
	for i, e := range m.Resid {
		h := m.Hat[i]
		d[i] = e * e * h / (float64(m.P) * m.S2 * (1 - h) * (1 - h))
	}
	return d
}

// LOOCV returns the leave-one-out cross-validation error, the mean of the
// squared errors of the predictions of each y_i from the other points, by
// the shortcut e_i / (1 - h_ii).
func (m *Model) LOOCV() float64 {
	// region loocv
	sum := 0.0
	for i, e := range m.Resid {
		d := e / (1 - m.Hat[i]) // the error of the fit without point i
		sum += d * d
	}
	return sum / float64(m.N)
	// endregion
}

// R2 returns 1 - RSS/TSS, where TSS is the sum of squares of y about its
// mean. It assumes that X has a column of ones.
func (m *Model) R2() float64 {
	return 1 - m.RSS/tss(m.Y)
}

// AdjR2 returns 1 - (RSS/(n-p)) / (TSS/(n-1)).
func (m *Model) AdjR2() float64 {
	return 1 - m.S2/(tss(m.Y)/float64(m.N-1))
}

// BruteLOOCV computes the leave-one-out error with n fits, each without
// one point. It is the slow check of Model.LOOCV.
func BruteLOOCV(X [][]float64, y []float64) (float64, error) {
	n := len(X)
	sum := 0.0
	for i := 0; i < n; i++ {
		Xi := append(append([][]float64(nil), X[:i]...), X[i+1:]...)
		yi := append(append([]float64(nil), y[:i]...), y[i+1:]...)
		f, err := HouseholderQR(Xi)
		if err != nil {
			return 0, err
		}
		d := y[i] - dot(X[i], f.Solve(yi))
		sum += d * d
	}
	return sum / float64(n), nil
}

// NormalEquations solves X^T X b = X^T y by Cholesky's method. It is
// correct in exact arithmetic but loses digits when X is ill-conditioned.
func NormalEquations(X [][]float64, y []float64) ([]float64, error) {
	n, p, err := shape(X)
	if err != nil || len(y) != n {
		return nil, ErrShape
	}
	G := make([][]float64, p)
	c := make([]float64, p)
	for j := 0; j < p; j++ {
		G[j] = make([]float64, p)
		for k := 0; k < p; k++ {
			for i := 0; i < n; i++ {
				G[j][k] += X[i][j] * X[i][k]
			}
		}
		for i := 0; i < n; i++ {
			c[j] += X[i][j] * y[i]
		}
	}
	L, err := cholesky(G)
	if err != nil {
		return nil, err
	}
	// Solve L z = c, then L^T b = z.
	z := make([]float64, p)
	for i := 0; i < p; i++ {
		s := c[i]
		for k := 0; k < i; k++ {
			s -= L[i][k] * z[k]
		}
		z[i] = s / L[i][i]
	}
	LT := make([][]float64, p)
	for i := range LT {
		LT[i] = make([]float64, p)
		for j := i; j < p; j++ {
			LT[i][j] = L[j][i]
		}
	}
	return backSolve(LT, z), nil
}

// Ridge returns the ridge estimate (X^T X + lambda I)^{-1} X^T y for
// lambda >= 0. It is the least squares fit of the response padded with p
// zeros on the design padded with sqrt(lambda) I, so it uses QR. Every
// column is shrunk, so center y and the columns of X first and leave out
// the column of ones.
func Ridge(X [][]float64, y []float64, lambda float64) ([]float64, error) {
	n, p, err := shape(X)
	if err != nil || len(y) != n || lambda < 0 {
		return nil, ErrShape
	}
	A := clone(X)
	b := append([]float64(nil), y...)
	r := math.Sqrt(lambda)
	for j := 0; j < p; j++ {
		row := make([]float64, p)
		row[j] = r
		A = append(A, row)
		b = append(b, 0)
	}
	f, err := HouseholderQR(A)
	if err != nil {
		return nil, err
	}
	return f.Solve(b), nil
}

// VIF returns the variance inflation factors 1 / (1 - R_j^2) of the
// columns j = 1, ..., p-1 of X, where column 0 is the column of ones and
// R_j^2 comes from the fit of column j on the other columns. Entry 0 is NaN.
func VIF(X [][]float64) ([]float64, error) {
	_, p, err := shape(X)
	if err != nil {
		return nil, err
	}
	v := make([]float64, p)
	v[0] = math.NaN()
	for j := 1; j < p; j++ {
		Z := make([][]float64, len(X))
		xj := make([]float64, len(X))
		for i, row := range X {
			xj[i] = row[j]
			Z[i] = append(append([]float64(nil), row[:j]...), row[j+1:]...)
		}
		m, err := Fit(Z, xj)
		if err != nil {
			return nil, err
		}
		v[j] = 1 / (1 - m.R2())
	}
	return v, nil
}

// Line returns the design of the line through the data: the rows (1, x_i).
func Line(x []float64) [][]float64 { return Poly(x, 1) }

// Poly returns the design of a polynomial of degree d: the rows
// (1, x_i, ..., x_i^d).
func Poly(x []float64, d int) [][]float64 {
	X := make([][]float64, len(x))
	for i, xi := range x {
		X[i] = make([]float64, d+1)
		t := 1.0
		for k := 0; k <= d; k++ {
			X[i][k] = t
			t *= xi
		}
	}
	return X
}

// Anscombe returns data set k (1 to 4) of Anscombe's quartet, as in the
// data set anscombe of R and in Anscombe (1973).
func Anscombe(k int) (x, y []float64) {
	x123 := []float64{10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5}
	switch k {
	case 1:
		return x123, []float64{8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68}
	case 2:
		return x123, []float64{9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74}
	case 3:
		return x123, []float64{7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73}
	case 4:
		return []float64{8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8},
			[]float64{6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89}
	}
	return nil, nil
}

func shape(A [][]float64) (n, p int, err error) {
	n = len(A)
	if n == 0 || len(A[0]) == 0 || n < len(A[0]) {
		return 0, 0, ErrShape
	}
	p = len(A[0])
	for _, row := range A {
		if len(row) != p {
			return 0, 0, ErrShape
		}
	}
	return n, p, nil
}

func clone(A [][]float64) [][]float64 {
	B := make([][]float64, len(A))
	for i, row := range A {
		B[i] = append([]float64(nil), row...)
	}
	return B
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

func matVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i, row := range A {
		y[i] = dot(row, x)
	}
	return y
}

// colNorm returns the length of column j of A from row k down.
func colNorm(A [][]float64, j, k int) float64 {
	s := 0.0
	for i := k; i < len(A); i++ {
		s = math.Hypot(s, A[i][j])
	}
	return s
}

// reflect applies I - 2 v v^T / (v^T v) to z in place.
func reflect(v, z []float64) {
	s := 2 * dot(v, z) / dot(v, v)
	for i := range v {
		z[i] -= s * v[i]
	}
}

// backSolve solves the upper triangular system R b = z, using the first
// len(z) rows and columns of R.
func backSolve(R [][]float64, z []float64) []float64 {
	p := len(z)
	b := make([]float64, p)
	for i := p - 1; i >= 0; i-- {
		s := z[i]
		for k := i + 1; k < p; k++ {
			s -= R[i][k] * b[k]
		}
		b[i] = s / R[i][i]
	}
	return b
}

// upperInverse returns the inverse of the upper triangular p by p block
// of R.
func upperInverse(R [][]float64, p int) [][]float64 {
	inv := make([][]float64, p)
	for i := range inv {
		inv[i] = make([]float64, p)
	}
	e := make([]float64, p)
	for j := 0; j < p; j++ {
		clear(e)
		e[j] = 1
		col := backSolve(R, e)
		for i := 0; i < p; i++ {
			inv[i][j] = col[i]
		}
	}
	return inv
}

func cholesky(G [][]float64) ([][]float64, error) {
	p := len(G)
	L := make([][]float64, p)
	for i := range L {
		L[i] = make([]float64, p)
	}
	for j := 0; j < p; j++ {
		s := G[j][j]
		for k := 0; k < j; k++ {
			s -= L[j][k] * L[j][k]
		}
		if s <= 0 {
			return nil, ErrRank
		}
		L[j][j] = math.Sqrt(s)
		for i := j + 1; i < p; i++ {
			t := G[i][j]
			for k := 0; k < j; k++ {
				t -= L[i][k] * L[j][k]
			}
			L[i][j] = t / L[j][j]
		}
	}
	return L, nil
}

func tss(y []float64) float64 {
	mean := 0.0
	for _, v := range y {
		mean += v
	}
	mean /= float64(len(y))
	s := 0.0
	for _, v := range y {
		s += (v - mean) * (v - mean)
	}
	return s
}
