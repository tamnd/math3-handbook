package dist

import "math"

// RegIncBeta returns the regularized incomplete beta function
// I_x(a, b) = (1 / B(a, b)) times the integral of t^(a-1) (1 - t)^(b-1)
// over [0, x], for a > 0, b > 0 and 0 <= x <= 1.
func RegIncBeta(a, b, x float64) float64 {
	// region incbeta
	switch {
	case x <= 0:
		return 0
	case x >= 1:
		return 1
	case x < (a+1)/(a+b+2): // the fraction converges fast on this side
		return betaFront(a, b, x) * betaFraction(a, b, x) / a
	default: // use I_x(a, b) = 1 - I_{1-x}(b, a)
		return 1 - betaFront(a, b, x)*betaFraction(b, a, 1-x)/b
	}
	// endregion
}

// betaFront returns x^a (1 - x)^b / B(a, b), through logarithms.
func betaFront(a, b, x float64) float64 {
	la, _ := math.Lgamma(a)
	lb, _ := math.Lgamma(b)
	lab, _ := math.Lgamma(a + b)
	return math.Exp(lab - la - lb + a*math.Log(x) + b*math.Log1p(-x))
}

// betaFraction returns the continued fraction
// 1 / (1 + d1 / (1 + d2 / (1 + ...))) with
// d(2m+1) = -(a + m)(a + b + m) x / ((a + 2m)(a + 2m + 1)) and
// d(2m) = m (b - m) x / ((a + 2m - 1)(a + 2m)),
// evaluated by the modified method of Lentz.
func betaFraction(a, b, x float64) float64 {
	// region incbeta-cf
	c := 1.0
	d := 1 / nonzero(1-(a+b)*x/(a+1)) // the step with d1
	h := d
	for m := 1; m < maxIter; m++ {
		fm := float64(m)
		for _, dm := range [2]float64{
			fm * (b - fm) * x / ((a + 2*fm - 1) * (a + 2*fm)),            // d(2m)
			-(a + fm) * (a + b + fm) * x / ((a + 2*fm) * (a + 2*fm + 1)), // d(2m+1)
		} {
			d = 1 / nonzero(1+dm*d)
			c = nonzero(1 + dm/c)
			h *= d * c
		}
		if math.Abs(d*c-1) < eps { // the last factor is 1 to the precision
			break
		}
	}
	return h
	// endregion
}

// nonzero replaces a number too close to 0 by the floor tiny.
func nonzero(v float64) float64 {
	if math.Abs(v) < tiny {
		return tiny
	}
	return v
}
