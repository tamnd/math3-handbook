// Package norms has the programs of Chapter 1 of C3: the p-norms of vectors and their dual vectors, the 2-norm of a
// matrix by the power method on AᵀA, the singular values by one-sided Jacobi with the Schatten and Ky Fan norms, the
// exact inverse and condition number of the Hilbert matrix in rational arithmetic, Skeel's condition number and
// the equilibration of rows, and the perturbation that attains the bound of the perturbation theorem.
package norms

import (
	"math"
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

// PNorm returns ‖x‖_p for 1 ≤ p ≤ ∞, with p = math.Inf(1) for the max norm.
func PNorm(x []float64, p float64) float64 {
	m := mat.NormInfVec(x)
	if math.IsInf(p, 1) || m == 0 {
		return m
	}
	s := 0.0
	for _, v := range x {
		s += math.Pow(math.Abs(v)/m, p)
	}
	return m * math.Pow(s, 1/p)
}

// Conjugate returns the exponent q with 1/p + 1/q = 1.
func Conjugate(p float64) float64 {
	switch {
	case p == 1:
		return math.Inf(1)
	case math.IsInf(p, 1):
		return 1
	}
	return p / (p - 1)
}

// DualVector returns y with ‖y‖_q = 1 and yᵀx = ‖x‖_p, where q is the conjugate exponent of p. It is the case of
// equality in Hölder's inequality. x must not be zero.
func DualVector(x []float64, p float64) []float64 {
	y := make([]float64, len(x))
	switch {
	case p == 1:
		for i, v := range x {
			y[i] = sign(v)
		}
	case math.IsInf(p, 1):
		k := 0
		for i, v := range x {
			if math.Abs(v) > math.Abs(x[k]) {
				k = i
			}
		}
		y[k] = sign(x[k])
	default:
		n := PNorm(x, p)
		for i, v := range x {
			y[i] = sign(v) * math.Pow(math.Abs(v)/n, p-1)
		}
	}
	return y
}

func sign(v float64) float64 {
	if v < 0 {
		return -1
	}
	return 1
}

// TwoNorm returns an estimate of ‖A‖₂ = σ₁(A) and the unit vector v that gives it, by the power method on AᵀA, and
// the number of steps. It stops when two estimates agree to the relative tolerance tol.
func TwoNorm(A *mat.Dense, tol float64, maxit int) (sigma float64, v []float64, steps int) {
	// region norm-two
	n := A.Cols
	v = make([]float64, n)
	for i := range v {
		v[i] = 1 / math.Sqrt(float64(n)) // a fixed start; a random one avoids a start orthogonal to v₁
	}
	for steps = 1; steps <= maxit; steps++ {
		w := A.MulTVec(A.MulVec(v)) // w = AᵀA v
		nw := mat.Norm2(w)
		if nw == 0 {
			return 0, v, steps
		}
		for i := range v {
			v[i] = w[i] / nw
		}
		s := math.Sqrt(nw) // ‖AᵀAv‖ ≤ σ₁², with equality at v = v₁
		if math.Abs(s-sigma) <= tol*s {
			return mat.Norm2(A.MulVec(v)), v, steps
		}
		sigma = s
	}
	// endregion
	return mat.Norm2(A.MulVec(v)), v, maxit
}

// SingularValues returns the singular values of A in decreasing order, by one-sided Jacobi rotations on the
// columns of A (or of Aᵀ when A has more columns than rows).
func SingularValues(A *mat.Dense) []float64 {
	B := A.Copy()
	if B.Cols > B.Rows {
		B = B.T()
	}
	m, n := B.Rows, B.Cols
	col := func(j int) []float64 {
		c := make([]float64, m)
		for i := range c {
			c[i] = B.At(i, j)
		}
		return c
	}
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for j := 0; j < n-1; j++ {
			for k := j + 1; k < n; k++ {
				a, b := col(j), col(k)
				alpha, beta, gamma := mat.Dot(a, a), mat.Dot(b, b), mat.Dot(a, b)
				if gamma == 0 || math.Abs(gamma) <= 1e-16*math.Sqrt(alpha*beta) {
					continue
				}
				off = math.Max(off, math.Abs(gamma)/math.Sqrt(alpha*beta))
				zeta := (beta - alpha) / (2 * gamma)
				t := sign(zeta) / (math.Abs(zeta) + math.Sqrt(1+zeta*zeta))
				c := 1 / math.Sqrt(1+t*t)
				s := c * t
				for i := 0; i < m; i++ {
					x, y := B.At(i, j), B.At(i, k)
					B.Set(i, j, c*x-s*y)
					B.Set(i, k, s*x+c*y)
				}
			}
		}
		if off == 0 {
			break
		}
	}
	sv := make([]float64, n)
	for j := range sv {
		sv[j] = mat.Norm2(col(j))
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(sv)))
	return sv
}

// Schatten returns the Schatten p-norm (Σ σ_i^p)^(1/p) of the singular values sv, for 1 ≤ p ≤ ∞.
func Schatten(sv []float64, p float64) float64 { return PNorm(sv, p) }

// KyFan returns the Ky Fan k-norm σ₁ + ... + σ_k of the singular values sv, given in decreasing order.
func KyFan(sv []float64, k int) float64 {
	s := 0.0
	for _, v := range sv[:k] {
		s += v
	}
	return s
}

// Hilbert returns the Hilbert matrix of order n in float64, with the entries 1/(i + j + 1) for 0 ≤ i, j < n.
func Hilbert(n int) *mat.Dense {
	H := mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			H.Set(i, j, 1/float64(i+j+1))
		}
	}
	return H
}

// HilbertRat returns the Hilbert matrix of order n with exact rational entries.
func HilbertRat(n int) [][]*big.Rat {
	H := make([][]*big.Rat, n)
	for i := range H {
		H[i] = make([]*big.Rat, n)
		for j := range H[i] {
			H[i][j] = big.NewRat(1, int64(i+j+1))
		}
	}
	return H
}

// InverseRat returns the exact inverse of a nonsingular rational matrix by Gauss-Jordan elimination, or nil if the
// matrix is singular.
func InverseRat(A [][]*big.Rat) [][]*big.Rat {
	// region hilbert-exact
	n := len(A)
	a := make([][]*big.Rat, n) // the rows of [A | I]
	for i := range a {
		a[i] = make([]*big.Rat, 2*n)
		for j := 0; j < n; j++ {
			a[i][j] = new(big.Rat).Set(A[i][j])
			a[i][n+j] = new(big.Rat)
		}
		a[i][n+i].SetInt64(1)
	}
	t := new(big.Rat)
	for k := 0; k < n; k++ {
		p := k
		for p < n && a[p][k].Sign() == 0 { // any nonzero pivot will do: the arithmetic is exact
			p++
		}
		if p == n {
			return nil
		}
		a[k], a[p] = a[p], a[k]
		inv := new(big.Rat).Inv(a[k][k])
		for j := k; j < 2*n; j++ {
			a[k][j].Mul(a[k][j], inv)
		}
		for i := 0; i < n; i++ {
			if i == k || a[i][k].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(a[i][k])
			for j := k; j < 2*n; j++ {
				a[i][j].Sub(a[i][j], t.Mul(f, a[k][j]))
			}
		}
	}
	X := make([][]*big.Rat, n)
	for i := range X {
		X[i] = a[i][n:]
	}
	// endregion
	return X
}

// NormInfRat returns the largest row sum of |A| for a rational matrix.
func NormInfRat(A [][]*big.Rat) *big.Rat {
	m := new(big.Rat)
	t := new(big.Rat)
	for _, r := range A {
		s := new(big.Rat)
		for _, v := range r {
			s.Add(s, t.Abs(v))
		}
		if s.Cmp(m) > 0 {
			m.Set(s)
		}
	}
	return m
}

// HilbertKappaInf returns κ∞(H_n) = ‖H_n‖∞ ‖H_n⁻¹‖∞ exactly.
func HilbertKappaInf(n int) *big.Rat {
	H := HilbertRat(n)
	return new(big.Rat).Mul(NormInfRat(H), NormInfRat(InverseRat(H)))
}

// KappaInf returns κ∞(A) = ‖A‖∞ ‖A⁻¹‖∞ with A⁻¹ computed in float64 by Gaussian elimination with partial pivoting.
func KappaInf(A *mat.Dense) (float64, error) {
	X, err := mat.Inverse(A)
	if err != nil {
		return math.Inf(1), err
	}
	return A.NormInf() * X.NormInf(), nil
}

// Skeel returns Skeel's condition number cond(A) = ‖ |A⁻¹| |A| ‖∞, with A⁻¹ computed in float64.
func Skeel(A *mat.Dense) (float64, error) {
	// region skeel
	X, err := mat.Inverse(A)
	if err != nil {
		return math.Inf(1), err
	}
	return mat.Mul(X.Abs(), A.Abs()).NormInf(), nil
	// endregion
}

// Equilibrate returns the diagonal d of D = diag(1/(|A|e)_i), which scales each row of A to 1-norm 1, and the
// scaled matrix DA. Then κ∞(DA) = cond(A), the least value of κ∞(DA) over all diagonal D.
func Equilibrate(A *mat.Dense) ([]float64, *mat.Dense) {
	// region equilibrate
	d := make([]float64, A.Rows)
	DA := A.Copy()
	for i := range d {
		d[i] = 1 / mat.Norm1Vec(A.Row(i))
		for j := range DA.Row(i) {
			DA.Row(i)[j] *= d[i]
		}
	}
	// endregion
	return d, DA
}

// Vandermonde returns the square matrix with the entries x_i^j for 0 ≤ i, j < n.
func Vandermonde(x []float64) *mat.Dense {
	n := len(x)
	V := mat.New(n, n)
	for i, xi := range x {
		p := 1.0
		for j := 0; j < n; j++ {
			V.Set(i, j, p)
			p *= xi
		}
	}
	return V
}

// WorstPerturbation returns, for the ∞-norm and a relative size ε, a right side b and perturbations ΔA and Δb with
// ‖ΔA‖∞ = ε‖A‖∞ and ‖Δb‖∞ = ε‖b‖∞ for which ‖Δx‖∞/‖x‖∞ equals the bound ε κ (1 + ‖b‖/(‖A‖‖x‖)) / (1 − εκ) of
// the perturbation theorem. Here w = ±e-vector with ‖A⁻¹w‖∞ = ‖A⁻¹‖∞, x = A⁻¹w, b = w, ΔA = −ε‖A‖ w yᵀ with y the
// dual vector of x, and Δb = ε‖b‖ w.
func WorstPerturbation(A *mat.Dense, eps float64) (b []float64, dA *mat.Dense, db []float64) {
	X, err := mat.Inverse(A)
	if err != nil {
		panic(err)
	}
	n := A.Rows
	k := 0 // the row of A⁻¹ with the largest 1-norm
	for i := 0; i < n; i++ {
		if mat.Norm1Vec(X.Row(i)) > mat.Norm1Vec(X.Row(k)) {
			k = i
		}
	}
	w := make([]float64, n)
	for j, v := range X.Row(k) {
		w[j] = sign(v)
	}
	x := X.MulVec(w)
	y := DualVector(x, math.Inf(1))
	nA := A.NormInf()
	dA = mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			dA.Set(i, j, -eps*nA*w[i]*y[j])
		}
	}
	db = make([]float64, n)
	for i := range db {
		db[i] = eps * w[i] // ‖b‖∞ = ‖w‖∞ = 1
	}
	return w, dA, db
}
