package asymptotics

import "math"

// Saddle describes a series A(r) with nonnegative coefficients by three
// functions of r > 0: LogA = log A(r), Mean = a(r) = r A'(r)/A(r) and
// Var = b(r) = r a'(r).
type Saddle struct {
	LogA, Mean, Var func(r float64) float64
}

// SaddleLog returns the saddle point r_n of f, with a(r_n) = n, and the
// logarithm of the saddle point estimate A(r)/(r^n sqrt(2 pi b(r))) of the
// coefficient of z^n. Newton's method runs in s = log r from s0, on the
// equation log a(e^s) = log n.
func SaddleLog(n int, f Saddle, s0 float64) (r, est float64) {
	// region saddle
	s, logn := s0, math.Log(float64(n))
	for range 200 {
		r = math.Exp(s)
		g := math.Log(f.Mean(r)) - logn
		if math.Abs(g) < 1e-14 {
			break
		}
		s -= g * f.Mean(r) / f.Var(r) // the derivative of log a(e^s) is b/a
	}
	r = math.Exp(s)
	est = f.LogA(r) - float64(n)*s - 0.5*math.Log(2*math.Pi*f.Var(r))
	// endregion
	return r, est
}

// BoundLog returns the logarithm of the saddle point bound A(r)/r^n at the
// saddle point r = r_n.
func BoundLog(n int, f Saddle, s0 float64) float64 {
	r, _ := SaddleLog(n, f, s0)
	return f.LogA(r) - float64(n)*math.Log(r)
}

// Exp is the series e^r.
var Exp = Saddle{
	LogA: func(r float64) float64 { return r },
	Mean: func(r float64) float64 { return r },
	Var:  func(r float64) float64 { return r },
}

// BellEGF is the series exp(e^r - 1) of the Bell numbers.
var BellEGF = Saddle{
	LogA: func(r float64) float64 { return math.Exp(r) - 1 },
	Mean: func(r float64) float64 { return r * math.Exp(r) },
	Var:  func(r float64) float64 { return r * (1 + r) * math.Exp(r) },
}

// InvolutionEGF is the series exp(r + r^2/2) of the involutions.
var InvolutionEGF = Saddle{
	LogA: func(r float64) float64 { return r + r*r/2 },
	Mean: func(r float64) float64 { return r + r*r },
	Var:  func(r float64) float64 { return r + 2*r*r },
}

// LogFactorial returns log n!.
func LogFactorial(n int) float64 {
	lf, _ := math.Lgamma(float64(n + 1))
	return lf
}
