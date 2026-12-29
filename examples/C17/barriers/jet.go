// Package barriers has the programs of Chapter 11 of C17: self-concordant barriers of cones with their derivatives,
// the analytic centre of a polygon by damped Newton steps, and tests of the two inequalities of a barrier,
// |φ‴| ≤ 2 (φ″)^{3/2} and (φ')² ≤ ν φ″, along lines.
//
// The derivatives along a line come from jets: a Jet holds a value and its first three derivatives with respect to
// one real variable t, and the arithmetic of jets is the rule of Leibniz and the chain rule, so the derivatives are
// exact up to rounding.
package barriers

import "math"

// Jet is a function of one variable t near t = 0, given by f(0), f'(0), f″(0) and f‴(0).
type Jet struct{ V, D1, D2, D3 float64 }

// Const is the jet of a constant.
func Const(c float64) Jet { return Jet{V: c} }

// Line is the jet of t ↦ x + t h.
func Line(x, h float64) Jet { return Jet{V: x, D1: h} }

// Add returns f + g.
func (f Jet) Add(g Jet) Jet { return Jet{f.V + g.V, f.D1 + g.D1, f.D2 + g.D2, f.D3 + g.D3} }

// Sub returns f − g.
func (f Jet) Sub(g Jet) Jet { return Jet{f.V - g.V, f.D1 - g.D1, f.D2 - g.D2, f.D3 - g.D3} }

// Scale returns c f.
func (f Jet) Scale(c float64) Jet { return Jet{c * f.V, c * f.D1, c * f.D2, c * f.D3} }

// Mul returns f g by the rule of Leibniz.
func (f Jet) Mul(g Jet) Jet {
	return Jet{
		f.V * g.V,
		f.D1*g.V + f.V*g.D1,
		f.D2*g.V + 2*f.D1*g.D1 + f.V*g.D2,
		f.D3*g.V + 3*f.D2*g.D1 + 3*f.D1*g.D2 + f.V*g.D3,
	}
}

// compose returns u ∘ f, where a, b, c, d are u, u', u″, u‴ at f(0) (the formula of Faà di Bruno).
func (f Jet) compose(a, b, c, d float64) Jet {
	return Jet{
		a,
		b * f.D1,
		c*f.D1*f.D1 + b*f.D2,
		d*f.D1*f.D1*f.D1 + 3*c*f.D1*f.D2 + b*f.D3,
	}
}

// Log returns log f; it needs f(0) > 0.
func (f Jet) Log() Jet {
	v := f.V
	return f.compose(math.Log(v), 1/v, -1/(v*v), 2/(v*v*v))
}

// Exp returns e^f.
func (f Jet) Exp() Jet {
	e := math.Exp(f.V)
	return f.compose(e, e, e, e)
}

// Inv returns 1/f; it needs f(0) ≠ 0.
func (f Jet) Inv() Jet {
	v := f.V
	return f.compose(1/v, -1/(v*v), 2/(v*v*v), -6/(v*v*v*v))
}

// Div returns f/g.
func (f Jet) Div(g Jet) Jet { return f.Mul(g.Inv()) }

// Pow returns f^a for f(0) > 0.
func (f Jet) Pow(a float64) Jet {
	v := f.V
	return f.compose(math.Pow(v, a), a*math.Pow(v, a-1), a*(a-1)*math.Pow(v, a-2), a*(a-1)*(a-2)*math.Pow(v, a-3))
}
