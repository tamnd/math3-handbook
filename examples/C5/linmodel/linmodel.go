// Package linmodel has the programs of Chapter 2 of C5: least squares by Householder QR and by the normal
// equations on the 392 complete cars of Auto MPG, the condition number of a design and of a polynomial design,
// B-splines by the recursion of Cox and de Boor and the truncated power basis, the Huber loss with iteratively
// reweighted least squares, and quantile regression as a linear program solved by the revised simplex method of
// examples/C4/simplex.
//
// A design is a *mat.Dense of examples/C3/mat. The figure programs in figs/C5/_linm.py compute the same numbers
// with numpy, so that the numbers of the text agree.
package linmodel

import (
	"errors"
	"math"
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/qr"
	"github.com/tamnd/math3-handbook/examples/C3/svd"
	"github.com/tamnd/math3-handbook/examples/C4/simplex"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

// Cars holds the 392 cars of Auto MPG that have a horsepower, in the order of the file. Weight is in pounds,
// and Origin is 1 for the USA, 2 for Europe and 3 for Japan.
type Cars struct {
	MPG, Weight, HP []float64
	Origin          []int
	Name            []string
}

// LoadCars loads the 398 cars and keeps the 392 with a horsepower.
func LoadCars(dir string) (*Cars, error) {
	all, err := dataset.Auto(dir)
	if err != nil {
		return nil, err
	}
	c := &Cars{}
	for _, a := range all {
		if math.IsNaN(a.Horsepower) {
			continue
		}
		c.MPG = append(c.MPG, a.MPG)
		c.Weight = append(c.Weight, a.Weight)
		c.HP = append(c.HP, a.Horsepower)
		c.Origin = append(c.Origin, a.Origin)
		c.Name = append(c.Name, a.Name)
	}
	return c, nil
}

// Scale returns the entries of x times s.
func Scale(x []float64, s float64) []float64 {
	out := make([]float64, len(x))
	for i, v := range x {
		out[i] = s * v
	}
	return out
}

// Design returns the design with a column of ones and then the given columns.
func Design(cols ...[]float64) *mat.Dense {
	n := len(cols[0])
	X := mat.New(n, len(cols)+1)
	for i := 0; i < n; i++ {
		X.Set(i, 0, 1)
		for j, c := range cols {
			X.Set(i, j+1, c[i])
		}
	}
	return X
}

// Fit is a least squares fit: the coefficients, the fitted values, the residuals, the hat values and the residual
// sum of squares.
type Fit struct {
	Beta, Fitted, Resid, Hat []float64
	RSS                      float64
}

// FitQR fits y by least squares on the columns of X with Householder QR (examples/C3/qr): R beta = the first p
// entries of Qᵀy. The hat value h_ii is the squared length of row i of the thin factor Q_1.
func FitQR(X *mat.Dense, y []float64) *Fit {
	// region qr-fit
	h := qr.HouseholderQR(X)
	c := h.QTVec(y) // Qᵀy; its last n - p entries are the residual in the rotated basis
	p := X.Cols
	beta := make([]float64, p)
	for i := p - 1; i >= 0; i-- { // back substitution with R
		s := c[i]
		for j := i + 1; j < p; j++ {
			s -= h.R.At(i, j) * beta[j]
		}
		beta[i] = s / h.R.At(i, i)
	}
	// endregion
	f := &Fit{Beta: beta, Fitted: X.MulVec(beta)}
	f.Resid = make([]float64, len(y))
	for i := range y {
		f.Resid[i] = y[i] - f.Fitted[i]
		f.RSS += f.Resid[i] * f.Resid[i]
	}
	Q := h.Q()
	f.Hat = make([]float64, len(y))
	for i := range y {
		f.Hat[i] = mat.Dot(Q.Row(i), Q.Row(i))
	}
	return f
}

// FitNormal solves the normal equations XᵀX beta = Xᵀy by Cholesky (examples/C3/qr).
func FitNormal(X *mat.Dense, y []float64) ([]float64, error) {
	return qr.LSNormal(X, y)
}

// Cook returns the Cook's distances D_i = r_i² h_ii / (p s² (1 - h_ii)²), with s² = RSS/(n - p).
func (f *Fit) Cook() []float64 {
	n, p := len(f.Resid), len(f.Beta)
	s2 := f.RSS / float64(n-p)
	d := make([]float64, n)
	for i, r := range f.Resid {
		h := f.Hat[i]
		d[i] = r * r * h / (float64(p) * s2 * (1 - h) * (1 - h))
	}
	return d
}

// Cond returns the condition number sigma_max/sigma_min of X from its singular values (examples/C3/svd).
func Cond(X *mat.Dense) (float64, error) {
	s, err := svd.Values(X)
	if err != nil {
		return 0, err
	}
	return s[0] / s[len(s)-1], nil
}

// CondLine returns the condition number of the design [1 x] from the formula of the chapter:
// kappa + 1/kappa = (1 + v + m²)/sqrt(v), with m the mean of x and v = ||x - m 1||²/n.
func CondLine(x []float64) float64 {
	n := float64(len(x))
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= n
	v := 0.0
	for _, a := range x {
		v += (a - m) * (a - m)
	}
	v /= n
	k := (1 + v + m*m) / math.Sqrt(v)
	return (k + math.Sqrt(k*k-4)) / 2
}

// Powers returns the polynomial design with the columns 1, x, ..., x^d.
func Powers(x []float64, d int) *mat.Dense {
	X := mat.New(len(x), d+1)
	for i, v := range x {
		p := 1.0
		for j := 0; j <= d; j++ {
			X.Set(i, j, p)
			p *= v
		}
	}
	return X
}

// ToUnit maps x affinely onto [-1, 1]: the least value goes to -1 and the largest to 1.
func ToUnit(x []float64) []float64 {
	lo, hi := x[0], x[0]
	for _, v := range x {
		lo, hi = math.Min(lo, v), math.Max(hi, v)
	}
	out := make([]float64, len(x))
	for i, v := range x {
		out[i] = (2*v - lo - hi) / (hi - lo)
	}
	return out
}

// CondPowersExact returns the condition number of the design with the columns 1, x, ..., x^d for integer x,
// computed without rounding error in the Gram matrix: G = VᵀV and G⁻¹ are exact rationals, and kappa² is the
// product of their largest eigenvalues, found by the power method in floating point of prec bits.
func CondPowersExact(x []float64, d int, prec uint) float64 {
	m := d + 1
	G := make([][]*big.Rat, m)
	for j := range G {
		G[j] = make([]*big.Rat, m)
		for k := range G[j] {
			G[j][k] = new(big.Rat)
		}
	}
	for _, v := range x {
		xi := big.NewInt(int64(v))
		pw := make([]*big.Int, 2*d+1)
		pw[0] = big.NewInt(1)
		for e := 1; e <= 2*d; e++ {
			pw[e] = new(big.Int).Mul(pw[e-1], xi)
		}
		for j := 0; j < m; j++ {
			for k := 0; k < m; k++ {
				G[j][k].Add(G[j][k], new(big.Rat).SetInt(pw[j+k]))
			}
		}
	}
	Ginv := invertRat(G)
	return math.Sqrt(powerMax(G, prec) * powerMax(Ginv, prec))
}

// invertRat inverts a nonsingular matrix of rationals by Gauss-Jordan elimination.
func invertRat(A [][]*big.Rat) [][]*big.Rat {
	m := len(A)
	M := make([][]*big.Rat, m)
	for i := range M {
		M[i] = make([]*big.Rat, 2*m)
		for j := 0; j < m; j++ {
			M[i][j] = new(big.Rat).Set(A[i][j])
			M[i][m+j] = new(big.Rat)
		}
		M[i][m+i].SetInt64(1)
	}
	for c := 0; c < m; c++ {
		p := c
		for M[p][c].Sign() == 0 {
			p++
		}
		M[c], M[p] = M[p], M[c]
		inv := new(big.Rat).Inv(M[c][c])
		for j := range M[c] {
			M[c][j].Mul(M[c][j], inv)
		}
		for i := 0; i < m; i++ {
			if i != c && M[i][c].Sign() != 0 {
				f := new(big.Rat).Set(M[i][c])
				for j := range M[i] {
					M[i][j].Sub(M[i][j], new(big.Rat).Mul(f, M[c][j]))
				}
			}
		}
	}
	out := make([][]*big.Rat, m)
	for i := range out {
		out[i] = M[i][m:]
	}
	return out
}

// powerMax returns the largest eigenvalue of a positive definite matrix of rationals by the power method in
// floating point of prec bits, started from the vector of ones.
func powerMax(A [][]*big.Rat, prec uint) float64 {
	m := len(A)
	F := make([][]*big.Float, m)
	for i := range F {
		F[i] = make([]*big.Float, m)
		for j := range F[i] {
			F[i][j] = new(big.Float).SetPrec(prec).SetRat(A[i][j])
		}
	}
	v := make([]*big.Float, m)
	for i := range v {
		v[i] = new(big.Float).SetPrec(prec).SetInt64(1)
	}
	lambda := new(big.Float).SetPrec(prec)
	for it := 0; it < 2000; it++ {
		w := make([]*big.Float, m)
		for i := range w {
			w[i] = new(big.Float).SetPrec(prec)
			for j := range v {
				w[i].Add(w[i], new(big.Float).SetPrec(prec).Mul(F[i][j], v[j]))
			}
		}
		norm := new(big.Float).SetPrec(prec) // the largest absolute entry of w
		for _, a := range w {
			if new(big.Float).Abs(a).Cmp(norm) > 0 {
				norm = new(big.Float).SetPrec(prec).Abs(a)
			}
		}
		for i := range w {
			w[i].Quo(w[i], norm)
		}
		old := lambda
		lambda = norm
		if it > 10 {
			diff := new(big.Float).SetPrec(prec).Sub(lambda, old)
			rel, _ := new(big.Float).Quo(diff.Abs(diff), lambda).Float64()
			if rel < 1e-30 {
				break
			}
		}
		v = w
	}
	f, _ := lambda.Float64()
	return f
}

// Knots returns the knot sequence of the splines of degree k on [a, b] with the given interior knots: a and b
// repeated k + 1 times, and the interior knots once.
func Knots(a, b float64, interior []float64, k int) []float64 {
	t := make([]float64, 0, len(interior)+2*k+2)
	for i := 0; i <= k; i++ {
		t = append(t, a)
	}
	t = append(t, interior...)
	for i := 0; i <= k; i++ {
		t = append(t, b)
	}
	return t
}

// BSplines returns the values at x of the len(t) - k - 1 B-splines of degree k on the knot sequence t, by the
// recursion of Cox and de Boor. At x = t[len(t)-1] it uses the last nonempty interval, so the right end is
// covered.
func BSplines(t []float64, k int, x float64) []float64 {
	nb := len(t) - 1 // the B-splines of degree 0, one for each interval [t_j, t_(j+1))
	B := make([]float64, nb)
	last := len(t) - 1
	for t[last-1] == t[last] {
		last--
	}
	for j := 0; j < nb; j++ {
		if (t[j] <= x && x < t[j+1]) || (x == t[len(t)-1] && j == last-1) {
			B[j] = 1
		}
	}
	// region bspline
	for d := 1; d <= k; d++ { // B_(j,d) = w_(j,d) B_(j,d-1) + (1 - w_(j+1,d)) B_(j+1,d-1)
		for j := 0; j < nb-d; j++ {
			v := 0.0
			if t[j+d] > t[j] {
				v += (x - t[j]) / (t[j+d] - t[j]) * B[j]
			}
			if t[j+d+1] > t[j+1] {
				v += (t[j+d+1] - x) / (t[j+d+1] - t[j+1]) * B[j+1]
			}
			B[j] = v
		}
	}
	// endregion
	return B[:len(t)-k-1]
}

// BSplineDesign returns the n by (k + 1 + K) design of the B-splines of degree k on [a, b] with K interior knots.
// The B-splines add up to 1, so the design needs no column of ones.
func BSplineDesign(x []float64, a, b float64, interior []float64, k int) *mat.Dense {
	t := Knots(a, b, interior, k)
	m := len(t) - k - 1
	X := mat.New(len(x), m)
	for i, v := range x {
		copy(X.Row(i), BSplines(t, k, v))
	}
	return X
}

// PowerBasisDesign returns the design of the truncated power basis of degree k: 1, x, ..., x^k and (x - xi_j)_+^k
// for each interior knot xi_j.
func PowerBasisDesign(x, interior []float64, k int) *mat.Dense {
	X := mat.New(len(x), k+1+len(interior))
	for i, v := range x {
		for j := 0; j <= k; j++ {
			X.Set(i, j, math.Pow(v, float64(j)))
		}
		for j, xi := range interior {
			X.Set(i, k+1+j, math.Pow(math.Max(v-xi, 0), float64(k)))
		}
	}
	return X
}

// Quantile returns the sample quantile x_(ceil(n tau)) of the data, the definition of P2.
func Quantile(x []float64, tau float64) float64 {
	s := append([]float64(nil), x...)
	sort.Float64s(s)
	k := int(math.Ceil(float64(len(s))*tau - 1e-12))
	if k < 1 {
		k = 1
	}
	return s[k-1]
}

// Median returns the median: the middle value, or the mean of the two middle values.
func Median(x []float64) float64 {
	s := append([]float64(nil), x...)
	sort.Float64s(s)
	n := len(s)
	if n%2 == 1 {
		return s[n/2]
	}
	return (s[n/2-1] + s[n/2]) / 2
}

// MADScale returns 1.4826 times the median absolute deviation of r, an estimate of the standard deviation of
// normal errors that one wild value does not move far.
func MADScale(r []float64) float64 {
	m := Median(r)
	d := make([]float64, len(r))
	for i, v := range r {
		d[i] = math.Abs(v - m)
	}
	return 1.4826 * Median(d)
}

// Huber returns the Huber loss rho_c(r): r²/2 for |r| <= c, and c|r| - c²/2 beyond.
func Huber(r, c float64) float64 {
	if a := math.Abs(r); a > c {
		return c*a - c*c/2
	}
	return r * r / 2
}

// HuberObjective returns the sum of rho_c(y_i - x_iᵀ beta).
func HuberObjective(X *mat.Dense, y, beta []float64, c float64) float64 {
	f := X.MulVec(beta)
	s := 0.0
	for i := range y {
		s += Huber(y[i]-f[i], c)
	}
	return s
}

// IRLS minimizes the Huber objective with the cut-off c by iteratively reweighted least squares. It starts from
// the least squares fit; each step gives residual i the weight w_i = min(1, c/|r_i|) and solves the weighted
// least squares problem by QR of the rows scaled by sqrt(w_i). It stops when the objective falls by less than
// tol times its value, or after maxit steps, and returns the coefficients and the objective after each step,
// with the value at the start first.
func IRLS(X *mat.Dense, y []float64, c, tol float64, maxit int) ([]float64, []float64) {
	beta := FitQR(X, y).Beta
	obj := []float64{HuberObjective(X, y, beta, c)}
	n, p := X.Rows, X.Cols
	for it := 0; it < maxit; it++ {
		// region irls-step
		f := X.MulVec(beta)
		Xw, yw := mat.New(n, p), make([]float64, n)
		for i := 0; i < n; i++ {
			w := 1.0
			if r := math.Abs(y[i] - f[i]); r > c {
				w = c / r // the weight psi(r)/r of the quadratic majorizer
			}
			sw := math.Sqrt(w)
			for j := 0; j < p; j++ {
				Xw.Set(i, j, sw*X.At(i, j))
			}
			yw[i] = sw * y[i]
		}
		beta = FitQR(Xw, yw).Beta
		// endregion
		obj = append(obj, HuberObjective(X, y, beta, c))
		k := len(obj)
		if obj[k-2]-obj[k-1] <= tol*obj[k-1] {
			break
		}
	}
	return beta, obj
}

// Check returns the check loss rho_tau(u) = u (tau - [u < 0]).
func Check(u, tau float64) float64 {
	if u < 0 {
		return u * (tau - 1)
	}
	return u * tau
}

// CheckObjective returns the sum of rho_tau(y_i - x_iᵀ beta).
func CheckObjective(X *mat.Dense, y, beta []float64, tau float64) float64 {
	f := X.MulVec(beta)
	s := 0.0
	for i := range y {
		s += Check(y[i]-f[i], tau)
	}
	return s
}

// QFit is a quantile regression fit: the coefficients, the rows with a zero residual, the value of the
// objective, the dual vector a in [0, 1]^n with Xᵀa = (1 - tau) Xᵀ1, and the number of pivots.
type QFit struct {
	Beta   []float64
	Zero   []int
	Value  float64
	Dual   []float64
	Pivots int
}

// ErrQuantile is returned when the simplex method does not reach an optimal basis.
var ErrQuantile = errors.New("linmodel: the simplex method did not end at an optimum")

// QuantileFit fits the tau-th regression quantile of y on the columns of X as the linear program
//
//	minimize tau 1ᵀu + (1 - tau) 1ᵀv subject to X beta⁺ - X beta⁻ + u - v = y, all variables >= 0,
//
// in standard form with n rows and 2p + 2n columns, by the revised simplex method of examples/C4/simplex. The
// first basis is the line through p rows whose residuals from the least squares fit, shifted to the tau-quantile
// of the residuals, are small: its p columns of X (or -X) and, for every other row, the column of u_i or v_i
// that the sign of its residual asks for.
func QuantileFit(X *mat.Dense, y []float64, tau float64) (*QFit, error) {
	n, p := X.Rows, X.Cols
	// region quantile-lp
	A := make([][]float64, n) // [X  -X  I  -I]
	for i := range A {
		A[i] = make([]float64, 2*p+2*n)
		for j := 0; j < p; j++ {
			A[i][j], A[i][p+j] = X.At(i, j), -X.At(i, j)
		}
		A[i][2*p+i], A[i][2*p+n+i] = 1, -1
	}
	cost := make([]float64, 2*p+2*n)
	for i := 0; i < n; i++ {
		cost[2*p+i], cost[2*p+n+i] = tau, 1-tau
	}
	// endregion
	basis, err := startBasis(X, y, tau)
	if err != nil {
		return nil, err
	}
	x, dual, st, piv, err := simplex.Revised(A, y, cost, basis, simplex.Dantzig, 1e-9, 20000)
	if err != nil || st != simplex.Optimal {
		return nil, ErrQuantile
	}
	q := &QFit{Beta: make([]float64, p), Pivots: piv, Dual: make([]float64, n)}
	for j := 0; j < p; j++ {
		q.Beta[j] = x[j] - x[p+j]
	}
	f := X.MulVec(q.Beta)
	scale := 0.0
	for _, v := range y {
		scale = math.Max(scale, math.Abs(v))
	}
	for i := range y {
		if math.Abs(y[i]-f[i]) <= 1e-9*scale {
			q.Zero = append(q.Zero, i)
		}
		q.Dual[i] = dual[i] + 1 - tau
	}
	q.Value = CheckObjective(X, y, q.Beta, tau)
	return q, nil
}

// startBasis returns a feasible basis of the program of QuantileFit: the line through p rows with small residuals
// from the shifted least squares fit, chosen so that their rows of X are independent.
func startBasis(X *mat.Dense, y []float64, tau float64) ([]int, error) {
	n, p := X.Rows, X.Cols
	f := FitQR(X, y)
	shift := Quantile(f.Resid, tau)
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool {
		return math.Abs(f.Resid[order[a]]-shift) < math.Abs(f.Resid[order[b]]-shift)
	})
	var rows []int
	var Q [][]float64 // orthonormal rows of X chosen so far, by Gram-Schmidt
	for _, i := range order {
		v := append([]float64(nil), X.Row(i)...)
		size := mat.Norm2(v)
		for _, q := range Q {
			d := mat.Dot(q, v)
			for j := range v {
				v[j] -= d * q[j]
			}
		}
		if nv := mat.Norm2(v); nv > 0.1*size { // well away from the span of the rows already chosen
			for j := range v {
				v[j] /= nv
			}
			Q = append(Q, v)
			rows = append(rows, i)
		}
		if len(rows) == p {
			break
		}
	}
	if len(rows) < p {
		return nil, ErrQuantile
	}
	S := mat.New(p, p) // the line through the chosen rows
	b := make([]float64, p)
	for k, i := range rows {
		copy(S.Row(k), X.Row(i))
		b[k] = y[i]
	}
	lu, err := mat.Factor(S)
	if err != nil {
		return nil, err
	}
	beta := lu.Solve(b)
	chosen := map[int]bool{}
	for _, i := range rows {
		chosen[i] = true
	}
	basis := make([]int, 0, n)
	for j, v := range beta {
		if v >= 0 {
			basis = append(basis, j) // beta⁺_j
		} else {
			basis = append(basis, p+j) // beta⁻_j
		}
	}
	fit := X.MulVec(beta)
	for i := 0; i < n; i++ {
		if chosen[i] {
			continue
		}
		if y[i]-fit[i] >= 0 {
			basis = append(basis, 2*p+i) // u_i
		} else {
			basis = append(basis, 2*p+n+i) // v_i
		}
	}
	return basis, nil
}

// LCG returns n numbers in (0, 1) from the generator s <- (1103515245 s + 12345) mod 2^31, as (s + 1/2)/2^31.
// The figure programs use the same generator, so the simulated data agree.
func LCG(n int, seed uint64) []float64 {
	out := make([]float64, n)
	s := seed
	for i := range out {
		s = (1103515245*s + 12345) % (1 << 31)
		out[i] = (float64(s) + 0.5) / (1 << 31)
	}
	return out
}

// Simulated returns the simulated data of the section on robust regression, from LCG(115, 2026): 35 points with
// x_i = 10 u_(80+i) uniform on [0, 10] and y_i = 2 + 0.5 x_i + 0.5 z_i, where z_i is standard normal from the
// pair u_(2i), u_(2i+1) by the method of Box and Muller, and then 5 outliers at x = 7.5, 8, 8.5, 9, 9.5 with
// y = 0.5 z_i.
func Simulated() (x, y []float64) {
	u := LCG(115, 2026)
	z := make([]float64, 40)
	for i := range z {
		z[i] = math.Sqrt(-2*math.Log(u[2*i])) * math.Cos(2*math.Pi*u[2*i+1])
	}
	for i := 0; i < 35; i++ {
		xi := 10 * u[80+i]
		x = append(x, xi)
		y = append(y, 2+0.5*xi+0.5*z[i])
	}
	for k := 0; k < 5; k++ {
		x = append(x, 7.5+0.5*float64(k))
		y = append(y, 0.5*z[35+k])
	}
	return x, y
}
