// Package interpolation computes the examples of N13 Chapter 2: the norm of a
// matrix from l^p to l^q by a power method (alg:hip-norm), the constants of
// the theorem of Marcinkiewicz, of Beckner's inequality and of Hedberg's
// bound, and the Hilbert matrix.
//
// The norm of a matrix A from l^p to l^q is the largest value of ||Ax||_q
// over the vectors x with ||x||_p = 1. The exponents run from 1 to +Inf.
package interpolation

import (
	"math"
	"math/cmplx"
	"math/rand"
)

// Matrix is a list of rows of the same length.
type Matrix [][]complex128

// Real makes a Matrix from real rows.
func Real(rows ...[]float64) Matrix {
	a := make(Matrix, len(rows))
	for i, r := range rows {
		a[i] = make([]complex128, len(r))
		for j, v := range r {
			a[i][j] = complex(v, 0)
		}
	}
	return a
}

// Hilbert returns the matrix of size n with the entries 1/(i + j - 1),
// where i and j start at 1.
func Hilbert(n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]complex128, n)
		for j := range a[i] {
			a[i][j] = complex(1/float64(i+j+1), 0)
		}
	}
	return a
}

// Conj returns the conjugate exponent p' = p/(p-1).
func Conj(p float64) float64 {
	switch {
	case p == 1:
		return math.Inf(1)
	case math.IsInf(p, 1):
		return 1
	}
	return p / (p - 1)
}

// Norm returns ||v||_p. It divides by the largest entry first, so that no
// power overflows.
func Norm(v []complex128, p float64) float64 {
	big := 0.0
	for _, x := range v {
		big = math.Max(big, cmplx.Abs(x))
	}
	if big == 0 || math.IsInf(p, 1) {
		return big
	}
	s := 0.0
	for _, x := range v {
		s += math.Pow(cmplx.Abs(x)/big, p)
	}
	return big * math.Pow(s, 1/p)
}

// Mul returns A x.
func Mul(a Matrix, x []complex128) []complex128 {
	y := make([]complex128, len(a))
	for i, row := range a {
		for j, v := range row {
			y[i] += v * x[j]
		}
	}
	return y
}

// MulAdj returns A* u, with A* the conjugate transpose.
func MulAdj(a Matrix, u []complex128) []complex128 {
	z := make([]complex128, len(a[0]))
	for i, row := range a {
		for j, v := range row {
			z[j] += cmplx.Conj(v) * u[i]
		}
	}
	return z
}

// Dual returns a vector u with ||u||_{q'} = 1 and sum conj(u_i) y_i = ||y||_q.
// The vector y must not be 0.
func Dual(y []complex128, q float64) []complex128 {
	u := make([]complex128, len(y))
	big, at := 0.0, 0
	for i, v := range y {
		if m := cmplx.Abs(v); m > big {
			big, at = m, i
		}
	}
	if math.IsInf(q, 1) {
		u[at] = y[at] / complex(big, 0)
		return u
	}
	for i, v := range y {
		if m := cmplx.Abs(v); m > 0 {
			u[i] = v / complex(m, 0) * complex(math.Pow(m/big, q-1), 0)
		}
	}
	s := Norm(u, Conj(q))
	for i := range u {
		u[i] /= complex(s, 0)
	}
	return u
}

// Power runs the power method from the vector x for the norm of A from l^p
// to l^q. It returns the last value ||Ax||_q and its vector x. The values
// never fall, and each of them is a lower bound of the norm.
func Power(a Matrix, x []complex128, p, q float64, steps int) (float64, []complex128) {
	n := Norm(x, p)
	x = append([]complex128(nil), x...)
	for j := range x {
		x[j] /= complex(n, 0)
	}
	// region power
	value := Norm(Mul(a, x), q)
	for k := 0; k < steps && value > 0; k++ {
		u := Dual(Mul(a, x), q)
		x = Dual(MulAdj(a, u), Conj(p))
		value = Norm(Mul(a, x), q)
	}
	// endregion
	return value, x
}

// Lower returns the largest value of Power over the unit vectors, the vector
// of ones and the given number of random vectors. The random vectors are real
// if cplx is false.
func Lower(a Matrix, p, q float64, cplx bool, starts, steps int) float64 {
	rnd := rand.New(rand.NewSource(13))
	n := len(a[0])
	best := 0.0
	try := func(x []complex128) {
		v, _ := Power(a, x, p, q, steps)
		best = math.Max(best, v)
	}
	ones := make([]complex128, n)
	for j := range ones {
		ones[j] = 1
		e := make([]complex128, n)
		e[j] = 1
		try(e)
	}
	try(ones)
	for range starts {
		x := make([]complex128, n)
		for j := range x {
			im := 0.0
			if cplx {
				im = rnd.NormFloat64()
			}
			x[j] = complex(rnd.NormFloat64(), im)
		}
		try(x)
	}
	return best
}

// Beckner returns (p^{1/p} / p'^{1/p'})^{n/2}, the ratio of ||f^||_{p'} and
// ||f||_p for a Gaussian f on R^n.
func Beckner(p float64, n int) float64 {
	r := Conj(p)
	if math.IsInf(r, 1) {
		return 1
	}
	return math.Pow(math.Pow(p, 1/p)/math.Pow(r, 1/r), float64(n)/2)
}

// Marcinkiewicz returns the exponents p, q at theta and the constant
// 2 (q r0/|q-q0| + q r1/|q-q1|)^{1/q}, with r_j = q_j/p_j, of the theorem.
// The term of an exponent q_j = +Inf is left out.
func Marcinkiewicz(p0, q0, p1, q1, theta float64) (p, q, c float64) {
	p = 1 / ((1-theta)/p0 + theta/p1)
	q = 1 / ((1-theta)/q0 + theta/q1)
	s := 0.0
	if !math.IsInf(q0, 1) {
		s += q * (q0 / p0) / math.Abs(q-q0)
	}
	if !math.IsInf(q1, 1) {
		s += q * (q1 / p1) / math.Abs(q-q1)
	}
	return p, q, 2 * math.Pow(s, 1/q)
}
