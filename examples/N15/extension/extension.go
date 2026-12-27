// Package extension computes numbers around the extension theorem of Ohsawa
// and Takegoshi: the two weight functions of its proof, capacities and Bergman
// kernels of annuli, and integrals near a cusp.
package extension

import "math"

// S is the function t + exp(-t) - 1, without cancellation for small t.
func S(t float64) float64 { return t + math.Expm1(-t) }

// H is -log S(t), for t > 0.
func H(t float64) float64 { return -math.Log(S(t)) }

// G is H(t) + log(1 - exp(-t)).
func G(t float64) float64 { return H(t) + math.Log(-math.Expm1(-t)) }

// Identity returns the left side of the identity for h and g, which is
// (1 - (first derivative of G)²/(second derivative of H)) exp(2G - H + t). It uses central
// differences with the step d, so the result is 1 up to an error of order d².
func Identity(t, d float64) float64 {
	g1 := (G(t+d) - G(t-d)) / (2 * d)
	h2 := (H(t+d) - 2*H(t) + H(t-d)) / (d * d)
	return (1 - g1*g1/h2) * math.Exp(2*G(t)-H(t)+t)
}

// region annulus

// Capacity2 is the square of the logarithmic capacity of the annulus
// r < |z| < 1 with respect to a point with |a| = x.
func Capacity2(r, x float64) float64 {
	q, y := r*r, x*x
	num, den := 1.0, 1-y
	for p := q; p > 1e-18*y; p *= q {
		num *= (1 - p) * (1 - p)
		den *= (1 - p*y) * (1 - p/y)
	}
	c := math.Exp(math.Log(x)*math.Log(x)/-math.Log(r)) * num / den
	return c * c
}

// PiKernel is π times the Bergman kernel of the annulus at such a point.
func PiKernel(r, x float64) float64 {
	q, y := r*r, x*x
	sum := -1 / (2 * math.Log(r))
	for k := 1.0; ; k++ {
		term := k / (1 - math.Pow(q, k)) * (math.Pow(y, k) + math.Pow(q/y, k))
		if sum += term; term < 1e-17*sum {
			return sum / y
		}
	}
}

// endregion

// hyp is the hypergeometric series F(a, a; b; x) for 0 <= x <= 1/2.
func hyp(a, b, x float64) float64 {
	sum, term := 1.0, 1.0
	for k := 0.0; term > 1e-17*sum; k++ {
		term *= (a + k) * (a + k) / ((b + k) * (k + 1)) * x
		sum += term
	}
	return sum
}

// Mean is the mean of |1 - s exp(iθ)|^(-c) over θ for s = 1 - u, 0 < u <= 1.
// This is F(c/2, c/2; 1; s²). Near s = 1 the formula for F at 1 - s² is used,
// so c is in (0, 2) and different from 1.
func Mean(c, u float64) float64 {
	a, y := c/2, u*(2-u)
	if y >= 0.5 {
		return hyp(a, 1, (1-u)*(1-u))
	}
	g1, g2 := math.Gamma(1-a), math.Gamma(a)
	return math.Gamma(1-c)/(g1*g1)*hyp(a, c, y) +
		math.Pow(y, 1-c)*math.Gamma(c-1)/(g2*g2)*hyp(1-a, 2-c, y)
}

// Shell integrates |z² - w³|^(-c) over the points of the unit bidisc that are
// not in the image of the bidisc under (z, w) -> (z/8, w/4).
//
// With x = |z|² and y = |w|³ this is the integral of y^(-1/3) times the mean
// of |x - y exp(iθ)|^(-c), times 2π²/3. Both factors are homogeneous, so the
// integral over R = max(x, y) from 1/64 to 1 is done by a formula, and what is
// left is an integral over s = min(x, y)/R.
func Shell(c float64) float64 {
	e, radial := 5.0/3-c, math.Log(64)
	if math.Abs(e) > 1e-12 {
		radial = -math.Expm1(-e*math.Log(64)) / e
	}
	f := func(s, u float64) float64 { return Mean(c, u) * (1 + math.Pow(s, -1.0/3)) }
	// The midpoint rule on two halves. The powers remove the singularities at
	// s = 0 and at u = 1 - s = 0.
	const n = 2000
	m, sum := 4/(2-c), 0.0
	for i := range n {
		v := (float64(i) + 0.5) / n
		s, u := v*v*v/2, math.Pow(v, m)/2
		sum += f(s, 1-s)*3*s/v + f(1-u, u)*m*u/v
	}
	return 2 * math.Pi * math.Pi / 3 * radial * sum / n
}

// Cusp is the integral of |z² - w³|^(-c) over the unit bidisc without the
// image of the bidisc under (z, w) -> (s³z, s²w) for s = 2^(-k). It is a sum
// over k shells, and each shell is the first one times a power of 2.
func Cusp(c float64, k int) float64 {
	sum := 0.0
	for j := range k {
		sum += math.Exp2(-float64(j) * (10 - 6*c))
	}
	return sum * Shell(c)
}
