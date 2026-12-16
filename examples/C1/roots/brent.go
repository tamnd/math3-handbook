package roots

import "math"

// Step is one step of Brent's method: the new point and how it was found.
type Step struct {
	X    float64
	Kind string // "bisection", "secant" or "inverse quadratic"
}

// Brent finds a zero of f in [a, b], where f(a) and f(b) have opposite
// signs, to within 4u|x| + 2t, by the method of R. Brent (1973). It returns
// the zero and the steps.
func Brent(f Func, a, b, t float64) (float64, []Step) {
	fa, fb := f(a), f(b)
	c, fc := a, fa
	d := b - a
	e := d
	var steps []Step
	for {
		// region brent
		if (fb > 0) == (fc > 0) { // keep a sign change between b and c
			c, fc = a, fa
			d = b - a
			e = d
		}
		if math.Abs(fc) < math.Abs(fb) { // b is the best point
			a, b, c = b, c, b
			fa, fb, fc = fb, fc, fb
		}
		tol := 4*U*math.Abs(b) + t
		m := (c - b) / 2
		if math.Abs(m) <= tol || fb == 0 {
			return b, steps
		}
		kind := "bisection"
		if math.Abs(e) >= tol && math.Abs(fa) > math.Abs(fb) {
			var p, q float64
			s := fb / fa
			if a == c { // two points: the secant step
				p, q = 2*m*s, 1-s
				kind = "secant"
			} else { // three points: inverse quadratic interpolation
				r := fb / fc
				q = fa / fc
				p = s * (2*m*q*(q-r) - (b-a)*(r-1))
				q = (q - 1) * (r - 1) * (s - 1)
				kind = "inverse quadratic"
			}
			if p > 0 {
				q = -q
			} else {
				p = -p
			}
			// accept p/q if it stays inside and shrinks fast enough
			if 2*p < 3*m*q-math.Abs(tol*q) && p < math.Abs(e*q/2) {
				e, d = d, p/q
			} else {
				kind = "bisection"
			}
		}
		if kind == "bisection" {
			d, e = m, m
		}
		a, fa = b, fb
		if math.Abs(d) > tol {
			b += d
		} else {
			b += math.Copysign(tol, m) // a step of at least tol
		}
		fb = f(b)
		steps = append(steps, Step{b, kind})
		// endregion
	}
}
