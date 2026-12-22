package curvature

import "math"

func one([]Jet) Jet { return Const(1) }

// Diagonal returns the metric with the given functions on the diagonal.
func Diagonal(d ...func(x []Jet) Jet) Metric {
	return func(x []Jet) [][]Jet {
		g := make([][]Jet, len(d))
		for i := range g {
			g[i] = make([]Jet, len(d))
			g[i][i] = d[i](x)
		}
		return g
	}
}

func square(a Jet) Jet { return a.Mul(a) }

// SphereMetric is dr^2 + sin^2(r)(dp^2 + sin^2(p) dq^2), the unit sphere of dimension 2 or 3 around a point.
func SphereMetric(x []Jet) [][]Jet { return polar(x, Jet.Sin) }

// HyperbolicMetric is dr^2 + sinh^2(r)(dp^2 + sin^2(p) dq^2).
func HyperbolicMetric(x []Jet) [][]Jet { return polar(x, Jet.Sinh) }

// EuclideanMetric is dr^2 + r^2(dp^2 + sin^2(p) dq^2).
func EuclideanMetric(x []Jet) [][]Jet { return polar(x, func(a Jet) Jet { return a }) }

func polar(x []Jet, f func(Jet) Jet) [][]Jet {
	d := []Jet{Const(1), square(f(x[0]))}
	if len(x) == 3 {
		d = append(d, d[1].Mul(square(x[1].Sin())))
	}
	g := make([][]Jet, len(x))
	for i := range g {
		g[i] = make([]Jet, len(x))
		g[i][i] = d[i]
	}
	return g
}

// HalfSpace is the metric |dx|^2/y^2 for the last coordinate y.
func HalfSpace(x []Jet) [][]Jet { return scaled(x, square(x[len(x)-1]).Inv()) }

// scaled returns c times the metric of Euclidean space.
func scaled(x []Jet, c Jet) [][]Jet {
	g := make([][]Jet, len(x))
	for i := range g {
		g[i] = make([]Jet, len(x))
		g[i][i] = c
	}
	return g
}

// TwoSpheres is the product of two unit spheres.
var TwoSpheres = Diagonal(one, func(x []Jet) Jet { return square(x[0].Sin()) },
	one, func(x []Jet) Jet { return square(x[2].Sin()) })

// Berger is the unit sphere S^3 with the fibres of the Hopf map scaled by e. The coordinates are r, s, t with the
// point (sin r e^{is}, cos r e^{it}), and the dual form of the unit vector along the fibre is sin^2 r ds + cos^2 r dt.
func Berger(e float64) Metric {
	return func(x []Jet) [][]Jet {
		s, c := square(x[0].Sin()), square(x[0].Cos())
		k := e*e - 1
		return [][]Jet{{Const(1), {}, {}},
			{{}, s.Add(s.Mul(s).Scale(k)), s.Mul(c).Scale(k)},
			{{}, s.Mul(c).Scale(k), c.Add(c.Mul(c).Scale(k))}}
	}
}

// ProjectivePlane is the metric of Fubini and Study on CP^2 in the chart w = (x0 + i x1, x2 + i x3):
// |dw|^2/(1 + |w|^2) - |<w, dw>|^2/(1 + |w|^2)^2.
func ProjectivePlane(x []Jet) [][]Jet {
	N := Const(1)
	for _, a := range x {
		N = N.Add(square(a))
	}
	// the real and the imaginary part of the sum of conj(w_m) dw_m
	re := []Jet{x[0], x[1], x[2], x[3]}
	im := []Jet{x[1].Scale(-1), x[0], x[3].Scale(-1), x[2]}
	g := scaled(x, N.Inv())
	for i := range g {
		for j := range g {
			g[i][j] = g[i][j].Sub(re[i].Mul(re[j]).Add(im[i].Mul(im[j])).Mul(square(N).Inv()))
		}
	}
	return g
}

// Spheroid is the metric of the surface with the half axes 1, 1, c; the point is (sin p cos q, sin p sin q, c cos p).
func Spheroid(c float64) Metric {
	return Diagonal(func(x []Jet) Jet { return square(x[0].Cos()).Add(square(x[0].Sin()).Scale(c * c)) },
		func(x []Jet) Jet { return square(x[0].Sin()) })
}

// Heisenberg is the left-invariant metric dx^2 + dy^2 + (dz - x dy)^2.
func Heisenberg(x []Jet) [][]Jet {
	u := []Jet{{}, x[0].Scale(-1), Const(1)}
	g := scaled(x, Const(1))
	g[2][2] = Jet{}
	for i := range g {
		for j := range g {
			g[i][j] = g[i][j].Add(u[i].Mul(u[j]))
		}
	}
	return g
}

// Schwarzschild is the metric dr^2/(1 - 2m/r) + r^2(dp^2 + sin^2 p dq^2) for r > 2m.
func Schwarzschild(m float64) Metric {
	return Diagonal(func(x []Jet) Jet { return Const(1).Sub(x[0].Inv().Scale(2 * m)).Inv() },
		func(x []Jet) Jet { return square(x[0]) },
		func(x []Jet) Jet { return square(x[0]).Mul(square(x[1].Sin())) })
}

// OnSphere returns the metrics in the two charts of S^2 that a symmetric form on R^3 with the coefficients p
// induces. The charts are the stereographic projections from the two poles, and the unit discs cover S^2.
func OnSphere(p func(y []Jet) [][]Jet) (north, south Metric) {
	chart := func(e float64) Metric {
		return func(x []Jet) [][]Jet {
			s := square(x[0]).Add(square(x[1]))
			N := Const(1).Add(s).Inv()
			y := []Jet{x[0].Mul(N).Scale(2), x[1].Mul(N).Scale(2), Const(1).Sub(s).Mul(N).Scale(e)}
			// dy/dx_i, from the quotient rule
			d := make([][]Jet, 2)
			for i := range d {
				q := x[i].Mul(N).Scale(-2)
				d[i] = []Jet{q.Mul(y[0]), q.Mul(y[1]), q.Mul(y[2]).Add(x[i].Mul(N).Scale(-2 * e))}
				d[i][i] = d[i][i].Add(N.Scale(2))
			}
			c, g := p(y), [][]Jet{{{}, {}}, {{}, {}}}
			for i := range g {
				for j := range g {
					for k := range c {
						for l := range c {
							g[i][j] = g[i][j].Add(c[k][l].Mul(d[i][k]).Mul(d[j][l]))
						}
					}
				}
			}
			return g
		}
	}
	return chart(1), chart(-1)
}

// BallRatio returns the volume of the ball of radius r around the origin of the polar metric g of dimension 3,
// divided by the volume 4 pi r^3/3 of a ball of R^3, by the rule of Gauss with n points in r and in the angle.
func BallRatio(g Metric, r float64, n int) float64 {
	sum := 0.0
	x, w := gauss(n)
	for i := range x {
		for j := range x {
			h := values(g(Vars([]float64{r * x[i], math.Pi * x[j], 0})))
			sum += w[i] * w[j] * math.Sqrt(h[0][0]*h[1][1]*h[2][2])
		}
	}
	return sum * r * math.Pi * 2 * math.Pi / (4 * math.Pi * r * r * r / 3)
}
