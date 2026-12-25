package logarithms

import "math/big"

// DavenportResult has the numbers of the example 3x^2 - 2 = y^2, 8x^2 - 7 = z^2.
type DavenportResult struct {
	Constant Iv
	First    *big.Int
	Q        [2]*big.Int // the denominators of the two steps
	Eps      [2]Iv
	Bounds   [2]int64 // the bounds for the exponent after the steps
	X        []int64  // the solutions
}

// Davenport solves the two equations for one sign s = 1 or s = -1.
func Davenport(s int64) DavenportResult {
	var r DavenportResult
	r3, r8 := Int(3).Sqrt(), Int(8).Sqrt()
	e, f := Int(2).Add(r3).Log(), Int(3).Add(r8).Log()
	// 4 h(alpha_3) <= 2 log(3 + sqrt 3) + 2 log(8 + sqrt 8), from the two
	// polynomials 3x^2 - 6x + 2 and 8x^2 - 16x + 7.
	a3 := Int(3).Add(r3).Log().Add(Int(8).Add(r8).Log())
	r.Constant = Matveev(4, e.Add(e), f.Add(f), a3.Add(a3))
	r.First = new(big.Int).Exp(big.NewInt(10), big.NewInt(16), nil)
	if !FirstBound(e.Add(e), Int(0), r.Constant, r.First) {
		panic("logarithms: the first bound is false")
	}
	alpha := Int(1).Add(r3).Mul(r8).Div(r3.Mul(r8.Add(Int(s))))
	tau, nu := e.Div(f), alpha.Log().Div(f)
	m := r.First
	for i := 0; i < 2; i++ {
		q := Denominator(tau, new(big.Int).Mul(big.NewInt(6), m))
		n0, eps, ok := Reduce(tau, nu, m, q, Frac(22, 100), e.Add(e))
		for !ok {
			q = Denominator(tau, q)
			n0, eps, ok = Reduce(tau, nu, m, q, Frac(22, 100), e.Add(e))
		}
		r.Q[i], r.Eps[i], r.Bounds[i] = q, eps, n0
		m = big.NewInt(n0)
	}
	r.X = CommonX(r.Bounds[1])
	return r
}

// CommonX lists the positive x with y + x sqrt 3 = (1 + sqrt 3)(2 + sqrt 3)^m
// and m <= m0 for which 8x^2 - 7 is a square.
func CommonX(m0 int64) []int64 {
	var out []int64
	x, y := int64(1), int64(1)
	for m := int64(0); m <= m0; m++ {
		z := new(big.Int).Sqrt(big.NewInt(8*x*x - 7)).Int64()
		if z*z == 8*x*x-7 {
			out = append(out, x)
		}
		x, y = 2*x+y, 3*x+2*y
	}
	return out
}
