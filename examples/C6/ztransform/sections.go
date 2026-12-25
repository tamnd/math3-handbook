package ztransform

import "math"

// RunSections sends x through the sections one after the other. Each section keeps two numbers, u and v.
func RunSections(sections []Section, x []float64) []float64 {
	// region sections
	y := append([]float64(nil), x...)
	for _, s := range sections {
		u, v := 0.0, 0.0
		for n, in := range y {
			out := s.B[0]*in + u
			u = s.B[1]*in + s.A[0]*out + v
			v = s.B[2]*in + s.A[1]*out
			y[n] = out
		}
	}
	return y
	// endregion
}

// Direct multiplies the sections out and returns the taps b and the recursion coefficients a of one recursion.
func Direct(sections []Section) (b, a []float64) {
	b, c := []float64{1}, []float64{1}
	for _, s := range sections {
		b = Mul(b, s.B[:])
		c = Mul(c, []float64{1, -s.A[0], -s.A[1]})
	}
	a = make([]float64, len(c)-1)
	for j := range a {
		a[j] = -c[j+1]
	}
	return b, a
}

// Round returns the numbers v rounded to d decimals.
func Round(v []float64, d int) []float64 {
	t := math.Pow(10, float64(d))
	r := make([]float64, len(v))
	for i, x := range v {
		r[i] = math.Round(x*t) / t
	}
	return r
}

// PoleRadii returns the largest modulus of the poles after the recursion coefficients are rounded to d decimals, once
// for the direct form and once for the sections.
func PoleRadii(sections []Section, d int) (direct, inSections float64) {
	_, a := Direct(sections)
	direct = Radius(Roots(Complex(Denominator(Round(a, d)))))
	for _, s := range sections {
		r := Radius(Roots(Complex(Denominator(Round(s.A[:], d)))))
		inSections = math.Max(inSections, r)
	}
	return direct, inSections
}
