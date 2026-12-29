package barriers

import "math"

// Barrier is a function on an open convex set with a claimed parameter ν. In reports whether a point lies in the
// open set, and Phi evaluates the function on jets, so that Phi of the jets t ↦ x_i + t h_i gives the derivatives
// of t ↦ φ(x + t h) at t = 0.
type Barrier struct {
	Name string
	Nu   float64
	Dim  int
	In   func(x []float64) bool
	Phi  func(x []Jet) Jet
}

// Along returns φ(x + t h) as a jet at t = 0.
func (b Barrier) Along(x, h []float64) Jet {
	j := make([]Jet, len(x))
	for i := range x {
		j[i] = Line(x[i], h[i])
	}
	return b.Phi(j)
}

func sumLogs(js ...Jet) Jet {
	s := Const(0)
	for _, j := range js {
		s = s.Sub(j.Log())
	}
	return s // −Σ log j_i
}

// Orthant is −Σ log x_i on the open orthant of ℝⁿ, with ν = n.
func Orthant(n int) Barrier {
	return Barrier{"orthant", float64(n), n,
		func(x []float64) bool {
			for _, v := range x {
				if v <= 0 {
					return false
				}
			}
			return true
		},
		func(x []Jet) Jet { return sumLogs(x...) }}
}

// Lorentz is −log(t² − ‖x‖²) on the interior of 𝕃^{n+1}, with the point (x, t) stored as x_1, …, x_n, t and ν = 2.
func Lorentz(n int) Barrier {
	return Barrier{"lorentz", 2, n + 1,
		func(x []float64) bool {
			s := 0.0
			for _, v := range x[:n] {
				s += v * v
			}
			return x[n] > 0 && x[n]*x[n] > s
		},
		func(x []Jet) Jet {
			q := x[n].Mul(x[n])
			for _, v := range x[:n] {
				q = q.Sub(v.Mul(v))
			}
			return q.Log().Scale(-1)
		}}
}

// PSD2 is −log det X on the positive definite 2 × 2 matrices X with rows (a, b) and (b, c), stored as (a, b, c),
// with ν = 2.
func PSD2() Barrier {
	return Barrier{"psd2", 2, 3,
		func(x []float64) bool { return x[0] > 0 && x[0]*x[2]-x[1]*x[1] > 0 },
		func(x []Jet) Jet { return x[0].Mul(x[2]).Sub(x[1].Mul(x[1])).Log().Scale(-1) }}
}

// PSD3 is −log det X on the positive definite 3 × 3 matrices, stored as (a, b, c, d, e, f) for the rows (a, b, c),
// (b, d, e), (c, e, f), with ν = 3.
func PSD3() Barrier {
	det := func(a, b, c, d, e, f Jet) Jet {
		t1 := a.Mul(d.Mul(f).Sub(e.Mul(e)))
		t2 := b.Mul(b.Mul(f).Sub(e.Mul(c)))
		t3 := c.Mul(b.Mul(e).Sub(d.Mul(c)))
		return t1.Sub(t2).Add(t3)
	}
	return Barrier{"psd3", 3, 6,
		func(x []float64) bool {
			a, b, c, d, e, f := x[0], x[1], x[2], x[3], x[4], x[5]
			m2 := a*d - b*b
			m3 := a*(d*f-e*e) - b*(b*f-e*c) + c*(b*e-d*c)
			return a > 0 && m2 > 0 && m3 > 0
		},
		func(x []Jet) Jet { return det(x[0], x[1], x[2], x[3], x[4], x[5]).Log().Scale(-1) }}
}

// ExpCone is −log(y log(z/y) − x) − log y − log z on the interior of the exponential cone, with ν = 3.
func ExpCone() Barrier {
	return Barrier{"exp", 3, 3,
		func(p []float64) bool {
			x, y, z := p[0], p[1], p[2]
			return y > 0 && z > 0 && y*math.Log(z/y) > x
		},
		func(p []Jet) Jet {
			x, y, z := p[0], p[1], p[2]
			w := y.Mul(z.Div(y).Log()).Sub(x)
			return sumLogs(w, y, z)
		}}
}

// EpiLog is −log(t + log x) − log x on the set of (x, t) with x > 0 and t > −log x, with ν = 2.
func EpiLog() Barrier {
	return Barrier{"epilog", 2, 2,
		func(p []float64) bool { return p[0] > 0 && p[1]+math.Log(p[0]) > 0 },
		func(p []Jet) Jet { return sumLogs(p[1].Add(p[0].Log()), p[0]) }}
}

// EpiEntropy is −log(t − x log x) − log x on the set of (x, t) with x > 0 and t > x log x, with ν = 2.
func EpiEntropy() Barrier {
	return Barrier{"epientropy", 2, 2,
		func(p []float64) bool { return p[0] > 0 && p[1]-p[0]*math.Log(p[0]) > 0 },
		func(p []Jet) Jet { return sumLogs(p[1].Sub(p[0].Mul(p[0].Log())), p[0]) }}
}

// Ball is −log(1 − ‖x‖²) on the open unit ball of ℝⁿ, with ν = 1.
func Ball(n int) Barrier {
	return Barrier{"ball", 1, n,
		func(x []float64) bool {
			s := 0.0
			for _, v := range x {
				s += v * v
			}
			return s < 1
		},
		func(x []Jet) Jet {
			q := Const(1)
			for _, v := range x {
				q = q.Sub(v.Mul(v))
			}
			return q.Log().Scale(-1)
		}}
}

// GeoMean is −log(x^α y^{1−α} − z) − log x − log y on the set of (x, y, z) with x, y > 0 and z < x^α y^{1−α}, with
// ν = 3.
func GeoMean(alpha float64) Barrier {
	return Barrier{"geomean", 3, 3,
		func(p []float64) bool {
			return p[0] > 0 && p[1] > 0 && p[2] < math.Pow(p[0], alpha)*math.Pow(p[1], 1-alpha)
		},
		func(p []Jet) Jet {
			g := p[0].Pow(alpha).Mul(p[1].Pow(1 - alpha))
			return sumLogs(g.Sub(p[2]), p[0], p[1])
		}}
}

// HalfLog is (−log x − log(1 − x))/2 on (0, 1). It tends to +∞ at both ends, it is convex, and it is not
// self-concordant: the claimed ν is that of the sum of the two logarithms, and the test of the third derivative
// fails near the ends.
func HalfLog() Barrier {
	return Barrier{"halflog", 1, 1,
		func(x []float64) bool { return x[0] > 0 && x[0] < 1 },
		func(x []Jet) Jet { return sumLogs(x[0], Const(1).Sub(x[0])).Scale(0.5) }}
}

// Ratios returns |φ‴|/(φ″)^{3/2} and (φ')²/φ″ for the restriction of b to the line through x in the direction
// h. A self-concordant barrier with parameter ν has the first at most 2 and the second at most ν.
func (b Barrier) Ratios(x, h []float64) (third, param float64) {
	j := b.Along(x, h)
	// region ratios
	third = math.Abs(j.D3) / math.Pow(j.D2, 1.5) // |φ'''| / (φ'')^{3/2}, at most 2
	param = j.D1 * j.D1 / j.D2                   // (φ')² / φ'', at most ν
	// endregion
	return third, param
}
