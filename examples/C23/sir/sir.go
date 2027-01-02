// Package sir holds the models of Chapter 4 of C23: the SIR model and its final size, the
// model of Kermack and McKendrick with any law of the infectious time, the endemic model with
// births, the final size in groups, and the final size with unequal susceptibility.
package sir

import "math"

// region finalsize
// FinalSize returns the limit s_inf of the SIR model with R0 = beta/gamma and the start
// (s0, i0). It is the smallest root of ln(s0/x) = R0 (s0 + i0 - x). The map
// x -> s0 exp(-R0 (s0 + i0 - x)) increases, so the iterates from x = 0 increase to that root.
// For i0 = 0 and R0 s0 > 1 they find the root below 1/R0 and not the root s0.
func FinalSize(r0, s0, i0 float64) float64 {
	x := 0.0
	for range 10000000 {
		nx := s0 * math.Exp(-r0*(s0+i0-x))
		if nx-x < 1e-15 {
			return nx
		}
		x = nx
	}
	return x
}

// endregion

// Peak returns the largest infected fraction s0 + i0 - (1 + ln(R0 s0))/R0 if R0 s0 > 1, and i0
// otherwise.
func Peak(r0, s0, i0 float64) float64 {
	if r0*s0 <= 1 {
		return i0
	}
	return s0 + i0 - (1+math.Log(r0*s0))/r0
}

// Run solves s' = -beta s i, i' = beta s i - gamma i by the classical Runge-Kutta method with
// the step h, and returns s and i at the times 0, h, ..., n h.
func Run(beta, gamma, s0, i0, h float64, n int) (s, i []float64) {
	f := func(s, i float64) (float64, float64) { return -beta * s * i, beta*s*i - gamma*i }
	s, i = make([]float64, n+1), make([]float64, n+1)
	s[0], i[0] = s0, i0
	for k := range n {
		a1, b1 := f(s[k], i[k])
		a2, b2 := f(s[k]+h/2*a1, i[k]+h/2*b1)
		a3, b3 := f(s[k]+h/2*a2, i[k]+h/2*b2)
		a4, b4 := f(s[k]+h*a3, i[k]+h*b3)
		s[k+1] = s[k] + h/6*(a1+2*a2+2*a3+a4)
		i[k+1] = i[k] + h/6*(b1+2*b2+2*b3+b4)
	}
	return s, i
}

// region kermack
// Kermack solves s(t) = s0 exp(-Phi0(t) - int_0^t a(t - u) (s0 - s(u)) du) on the grid t = k h
// by the trapezoid rule. Phi0 is the integral of lam0, and four steps find each new value.
func Kermack(a, lam0 func(float64) float64, s0, h float64, n int) []float64 {
	s, phi0 := make([]float64, n+1), 0.0
	s[0] = s0
	for k := 1; k <= n; k++ {
		phi0 += h / 2 * (lam0(float64(k-1)*h) + lam0(float64(k)*h))
		conv := 0.0
		for j := 1; j < k; j++ {
			conv += h * a(float64(k-j)*h) * (s0 - s[j])
		}
		s[k] = s[k-1]
		for range 4 {
			s[k] = s0 * math.Exp(-phi0-conv-h/2*a(0)*(s0-s[k]))
		}
	}
	return s
}

// endregion
