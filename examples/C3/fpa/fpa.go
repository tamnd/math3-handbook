// Package fpa has the programs of Chapter 2 of C3: three algorithms for the variance, rounding to the half and
// bfloat16 formats in software with rounding to nearest and stochastic rounding, inner and matrix products in
// single precision with their error bounds, Strassen's method, the normwise and componentwise backward errors of
// a computed solution of Ax = b, and an inner product with a running error bound.
package fpa

import (
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

// OnePass returns the sample variance by the formula (Σ x_i² − n m²)/(n − 1), with one pass through the data.
func OnePass(x []float64) float64 {
	s, q := 0.0, 0.0
	for _, xi := range x {
		s += xi
		q += float64(xi * xi) // the conversion forbids a fused multiply-add
	}
	n := float64(len(x))
	m := s / n
	return (q - float64(n*m*m)) / (n - 1)
}

// TwoPass returns the sample variance by the formula Σ (x_i − m)²/(n − 1), with the mean m from a first pass.
func TwoPass(x []float64) float64 {
	n := float64(len(x))
	s := 0.0
	for _, xi := range x {
		s += xi
	}
	m := s / n
	q := 0.0
	for _, xi := range x {
		d := xi - m
		q += float64(d * d)
	}
	return q / (n - 1)
}

// Welford returns the mean and the sample variance by Welford's update, in one pass through the data.
func Welford(x []float64) (mean, variance float64) {
	// region welford
	m, s := 0.0, 0.0 // the mean and the sum of squared deviations so far
	for k, xk := range x {
		d := xk - m
		m += d / float64(k+1)
		s += float64(d * (xk - m))
	}
	return m, s / float64(len(x)-1)
	// endregion
}

// Format is a binary floating point format with a significand of P bits (the hidden bit included) and the
// exponents Emin to Emax of the normal numbers.
type Format struct {
	Name             string
	P, Emin, Emax    int
	StochasticSource *rand.Rand
}

// The four formats of the chapter.
var (
	Double   = Format{Name: "double", P: 53, Emin: -1022, Emax: 1023}
	Single   = Format{Name: "single", P: 24, Emin: -126, Emax: 127}
	Half     = Format{Name: "half", P: 11, Emin: -14, Emax: 15}
	BFloat16 = Format{Name: "bfloat16", P: 8, Emin: -126, Emax: 127}
)

// U returns the unit roundoff 2^-P.
func (f Format) U() float64 { return math.Ldexp(1, -f.P) }

// Max returns the largest finite number (2 − 2^(1−P)) 2^Emax.
func (f Format) Max() float64 { return math.Ldexp(2-math.Ldexp(1, 1-f.P), f.Emax) }

// MinNormal returns the smallest positive normal number 2^Emin.
func (f Format) MinNormal() float64 { return math.Ldexp(1, f.Emin) }

// spacing returns the gap between the numbers of the format near x, for x ≠ 0 within the range of float64.
func (f Format) spacing(x float64) float64 {
	_, e := math.Frexp(math.Abs(x)) // |x| = m 2^e with 1/2 ≤ m < 1, so 2^(e−1) ≤ |x| < 2^e
	e--
	if e < f.Emin {
		e = f.Emin // subnormal range: the gap stays 2^(Emin − P + 1)
	}
	return math.Ldexp(1, e-f.P+1)
}

// Round rounds x to the nearest number of the format, with ties to even, and to ±Inf on overflow.
func (f Format) Round(x float64) float64 {
	// region round
	if x == 0 || math.IsInf(x, 0) || math.IsNaN(x) {
		return x
	}
	q := f.spacing(x)
	r := math.RoundToEven(x/q) * q // x/q and the product are exact: q is a power of 2
	if math.Abs(r) > f.Max() {
		return math.Copysign(math.Inf(1), x)
	}
	return r
	// endregion
}

// RoundStochastic rounds x up or down to one of the two neighbouring numbers of the format, up with probability
// equal to the distance from the lower neighbour divided by the gap, so that the expected value is x.
func (f Format) RoundStochastic(x float64, rng *rand.Rand) float64 {
	// region stochastic
	if x == 0 || math.IsInf(x, 0) || math.IsNaN(x) {
		return x
	}
	q := f.spacing(x)
	lo := math.Floor(x / q)
	p := x/q - lo // the probability of rounding up, in [0, 1)
	r := lo * q
	if rng.Float64() < p {
		r = (lo + 1) * q
	}
	if math.Abs(r) > f.Max() {
		return math.Copysign(math.Inf(1), x)
	}
	return r
	// endregion
}

// SumOnes adds n ones from left to right in the format, rounding each partial sum to nearest (rng == nil) or
// stochastically with rng.
func (f Format) SumOnes(n int, rng *rand.Rand) float64 {
	s := 0.0
	for i := 0; i < n; i++ {
		if rng == nil {
			s = f.Round(s + 1)
		} else {
			s = f.RoundStochastic(s+1, rng)
		}
	}
	return s
}

// Gamma returns γ_n = nu/(1 − nu), or +Inf if nu ≥ 1.
func Gamma(n int, u float64) float64 {
	nu := float64(n) * u
	if nu >= 1 {
		return math.Inf(1)
	}
	return nu / (1 - nu)
}

// Dot32 returns the inner product of x and y computed from left to right in single precision.
func Dot32(x, y []float32) float32 {
	var s float32
	for i := range x {
		s += float32(x[i] * y[i]) // the conversion rounds the product, so no fused multiply-add
	}
	return s
}

// DotExact returns the inner product of x and y, computed in double precision. The products of two singles are
// exact in double, and for n ≤ 2^20 the error of the sum is below 2^-32 Σ|x_i y_i|, far below the errors of Dot32.
func DotExact(x, y []float32) (s, abs float64) {
	for i := range x {
		p := float64(x[i]) * float64(y[i])
		s += p
		abs += math.Abs(p)
	}
	return s, abs
}

// Mat32 is a square matrix of singles, stored by rows.
type Mat32 struct {
	N    int
	Data []float32
}

// NewMat32 returns the zero matrix of order n.
func NewMat32(n int) *Mat32 { return &Mat32{N: n, Data: make([]float32, n*n)} }

func (A *Mat32) at(i, j int) float32 { return A.Data[i*A.N+j] }

// MulClassical returns AB in single precision, each entry an inner product from left to right.
func MulClassical(A, B *Mat32) *Mat32 {
	n := A.N
	C := NewMat32(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			var s float32
			for k := 0; k < n; k++ {
				s += float32(A.at(i, k) * B.at(k, j))
			}
			C.Data[i*n+j] = s
		}
	}
	return C
}

func (A *Mat32) block(bi, bj, h int) *Mat32 {
	S := NewMat32(h)
	for i := 0; i < h; i++ {
		copy(S.Data[i*h:(i+1)*h], A.Data[(bi*h+i)*A.N+bj*h:(bi*h+i)*A.N+bj*h+h])
	}
	return S
}

func add32(A, B *Mat32, sign float32) *Mat32 {
	C := NewMat32(A.N)
	for i := range C.Data {
		C.Data[i] = A.Data[i] + float32(sign*B.Data[i])
	}
	return C
}

// MulStrassen returns AB in single precision by Strassen's method (@prop:tp-strassen) with the given number of
// levels of recursion, and the classical product below them. The order n must be divisible by 2^levels.
func MulStrassen(A, B *Mat32, levels int) *Mat32 {
	if levels == 0 {
		return MulClassical(A, B)
	}
	h := A.N / 2
	a11, a12, a21, a22 := A.block(0, 0, h), A.block(0, 1, h), A.block(1, 0, h), A.block(1, 1, h)
	b11, b12, b21, b22 := B.block(0, 0, h), B.block(0, 1, h), B.block(1, 0, h), B.block(1, 1, h)
	l := levels - 1
	m1 := MulStrassen(add32(a11, a22, 1), add32(b11, b22, 1), l)
	m2 := MulStrassen(add32(a21, a22, 1), b11, l)
	m3 := MulStrassen(a11, add32(b12, b22, -1), l)
	m4 := MulStrassen(a22, add32(b21, b11, -1), l)
	m5 := MulStrassen(add32(a11, a12, 1), b22, l)
	m6 := MulStrassen(add32(a21, a11, -1), add32(b11, b12, 1), l)
	m7 := MulStrassen(add32(a12, a22, -1), add32(b21, b22, 1), l)
	c11 := add32(add32(add32(m1, m4, 1), m5, -1), m7, 1)
	c12 := add32(m3, m5, 1)
	c21 := add32(m2, m4, 1)
	c22 := add32(add32(add32(m1, m2, -1), m3, 1), m6, 1)
	C := NewMat32(A.N)
	for i := 0; i < h; i++ {
		copy(C.Data[i*A.N:i*A.N+h], c11.Data[i*h:(i+1)*h])
		copy(C.Data[i*A.N+h:(i+1)*A.N], c12.Data[i*h:(i+1)*h])
		copy(C.Data[(i+h)*A.N:(i+h)*A.N+h], c21.Data[i*h:(i+1)*h])
		copy(C.Data[(i+h)*A.N+h:(i+h+1)*A.N], c22.Data[i*h:(i+1)*h])
	}
	return C
}

// MulExact returns AB and |A||B| in double precision. Each product of two singles is exact in double, so the
// two matrices are correct to about n 2^-53 relative to |A||B|.
func MulExact(A, B *Mat32) (C, CAbs *mat.Dense) {
	n := A.N
	C, CAbs = mat.New(n, n), mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			s, t := 0.0, 0.0
			for k := 0; k < n; k++ {
				p := float64(A.at(i, k)) * float64(B.at(k, j))
				s += p
				t += math.Abs(p)
			}
			C.Set(i, j, s)
			CAbs.Set(i, j, t)
		}
	}
	return C, CAbs
}

// NormwiseBackwardError returns η(y) = ‖r‖∞/(‖A‖∞‖y‖∞ + ‖b‖∞) with r = b − Ay, the backward error of
// Rigal and Gaches in the ∞-norm.
func NormwiseBackwardError(A *mat.Dense, y, b []float64) float64 {
	// region eta
	r := Residual(A, y, b)
	return mat.NormInfVec(r) / (A.NormInf()*mat.NormInfVec(y) + mat.NormInfVec(b))
	// endregion
}

// ComponentwiseBackwardError returns ω(y) = max_i |r_i|/(|A||y| + |b|)_i, the backward error of Oettli and
// Prager, with 0/0 = 0 and ξ/0 = +Inf for ξ > 0.
func ComponentwiseBackwardError(A *mat.Dense, y, b []float64) float64 {
	// region omega
	r := Residual(A, y, b)
	ay := make([]float64, len(y))
	for j, v := range y {
		ay[j] = math.Abs(v)
	}
	den := A.Abs().MulVec(ay)
	w := 0.0
	for i := range r {
		d := den[i] + math.Abs(b[i])
		switch {
		case r[i] == 0:
		case d == 0:
			return math.Inf(1)
		default:
			w = math.Max(w, math.Abs(r[i])/d)
		}
	}
	return w
	// endregion
}

// Residual returns b − Ay, each entry an inner product in double precision.
func Residual(A *mat.Dense, y, b []float64) []float64 {
	Ay := A.MulVec(y)
	r := make([]float64, len(b))
	for i := range b {
		r[i] = b[i] - Ay[i]
	}
	return r
}

// Refine does one step of iterative refinement in working precision: it solves A d = b − Ay with the factors f
// and returns y + d.
func Refine(f *mat.LU, A *mat.Dense, y, b []float64) []float64 {
	d := f.Solve(Residual(A, y, b))
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + d[i]
	}
	return z
}

// DotRunning returns the inner product of x and y from left to right in double precision with the running error
// bound u Σ (|ŝ_i| + |ẑ_i|) of @prop:bks-running-dot, where ẑ_i is the computed product and ŝ_i the computed
// partial sum.
func DotRunning(x, y []float64) (s, bound float64) {
	// region running-dot
	mu := 0.0
	for i := range x {
		z := float64(x[i] * y[i]) // rounded, so no fused multiply-add
		s += z
		mu += math.Abs(s) + math.Abs(z)
	}
	return s, mu * Double.U()
	// endregion
}

// ForwardSubst solves Lx = b by forward substitution in double precision for lower triangular L.
func ForwardSubst(L *mat.Dense, b []float64) []float64 {
	n := L.Rows
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		s := b[i]
		for j := 0; j < i; j++ {
			s -= float64(L.At(i, j) * x[j])
		}
		x[i] = s / L.At(i, i)
	}
	return x
}
