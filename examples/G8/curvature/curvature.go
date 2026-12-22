// Package curvature computes the curvature tensor of a Riemannian metric that is given in coordinates. The first
// and second derivatives of the metric come from jets of order 2, so they have no error of a difference quotient
// (Section 4.7 of G8).
//
// The conventions are those of the book: R(X, Y)Z = nabla_X nabla_Y Z - nabla_Y nabla_X Z - nabla_[X, Y] Z, the
// entry [i][j][k][l] of the tensor is <R(d_i, d_j)d_k, d_l>, and on the unit sphere K(X, Y) = <R(X, Y)Y, X> = 1.
package curvature

import "math"

// Dim is the largest number of coordinates.
const Dim = 4

// region jet

// Jet holds the value V of a function at a point, its first derivatives D and its second derivatives H.
type Jet struct {
	V float64
	D [Dim]float64
	H [Dim][Dim]float64
}

// chain returns the jet of h(a), from the value h, the derivative p and the second derivative q of h at a.V.
func (a Jet) chain(h, p, q float64) Jet {
	b := Jet{V: h}
	for i := range Dim {
		b.D[i] = p * a.D[i]
		for j := range Dim {
			b.H[i][j] = p*a.H[i][j] + q*a.D[i]*a.D[j]
		}
	}
	return b
}

// Mul returns the jet of the product, by the product rule.
func (a Jet) Mul(b Jet) Jet {
	c := Jet{V: a.V * b.V}
	for i := range Dim {
		c.D[i] = a.D[i]*b.V + a.V*b.D[i]
		for j := range Dim {
			c.H[i][j] = a.H[i][j]*b.V + a.D[i]*b.D[j] + a.D[j]*b.D[i] + a.V*b.H[i][j]
		}
	}
	return c
}

// endregion

// Const returns the constant c.
func Const(c float64) Jet { return Jet{V: c} }

// Var returns the coordinate number i with the value v.
func Var(v float64, i int) Jet {
	a := Jet{V: v}
	a.D[i] = 1
	return a
}

// Vars returns the coordinates at the point x.
func Vars(x []float64) []Jet {
	at := make([]Jet, len(x))
	for i, v := range x {
		at[i] = Var(v, i)
	}
	return at
}

// Add returns a + b.
func (a Jet) Add(b Jet) Jet {
	a.V += b.V
	for i := range Dim {
		a.D[i] += b.D[i]
		for j := range Dim {
			a.H[i][j] += b.H[i][j]
		}
	}
	return a
}

// Scale returns c a.
func (a Jet) Scale(c float64) Jet { return a.chain(c*a.V, c, 0) }

// Sub returns a - b.
func (a Jet) Sub(b Jet) Jet { return a.Add(b.Scale(-1)) }

// Inv returns 1/a.
func (a Jet) Inv() Jet { return a.chain(1/a.V, -1/(a.V*a.V), 2/(a.V*a.V*a.V)) }

// Sin returns the sine of a.
func (a Jet) Sin() Jet { return a.chain(math.Sin(a.V), math.Cos(a.V), -math.Sin(a.V)) }

// Cos returns the cosine of a.
func (a Jet) Cos() Jet { return a.chain(math.Cos(a.V), -math.Sin(a.V), -math.Cos(a.V)) }

// Exp returns the exponential of a.
func (a Jet) Exp() Jet { return a.chain(math.Exp(a.V), math.Exp(a.V), math.Exp(a.V)) }

// Sinh returns the hyperbolic sine of a.
func (a Jet) Sinh() Jet { return a.chain(math.Sinh(a.V), math.Cosh(a.V), math.Sinh(a.V)) }

// Metric gives the matrix g_ij at the point x. It works on jets, so it gives the derivatives too.
type Metric func(x []Jet) [][]Jet

// region riemann

// Riemann returns the metric h at the point x, its inverse, and the tensor R[i][j][k][l] = <R(d_i, d_j)d_k, d_l>.
func Riemann(g Metric, x []float64) (h, inv [][]float64, R [][][][]float64) {
	n, a := len(x), g(Vars(x))
	h = values(a)
	inv = inverse(h)
	// low is <nabla_{d_i} d_j, d_l>, the Christoffel symbol with the upper index lowered
	low := func(l, i, j int) float64 { return (a[j][l].D[i] + a[i][l].D[j] - a[i][j].D[l]) / 2 }
	R = tensor(n)
	each(n, func(i, j, k, l int) {
		s := (a[j][l].H[i][k] + a[i][k].H[j][l] - a[j][k].H[i][l] - a[i][l].H[j][k]) / 2
		for m := range n {
			for p := range n {
				s += inv[m][p] * (low(m, i, k)*low(p, j, l) - low(m, j, k)*low(p, i, l))
			}
		}
		R[i][j][k][l] = s
	})
	return h, inv, R
}

// endregion

// Ricci returns the matrix of the Ricci curvature and the scalar curvature at the point x.
func Ricci(g Metric, x []float64) (ric [][]float64, scal float64) {
	n := len(x)
	_, inv, R := Riemann(g, x)
	ric = matrix(n)
	each(n, func(i, j, k, l int) { ric[j][k] += inv[i][l] * R[i][j][k][l] })
	for j := range n {
		for k := range n {
			scal += inv[j][k] * ric[j][k]
		}
	}
	return ric, scal
}

// Sectional returns the sectional curvature of the plane of u and v at the point x.
func Sectional(g Metric, x, u, v []float64) float64 {
	h, _, R := Riemann(g, x)
	return quotient(h, R, u, v)
}

// quotient returns <R(u, v)v, u> divided by the square of the area of the parallelogram of u and v.
func quotient(h [][]float64, R [][][][]float64, u, v []float64) float64 {
	num := 0.0
	each(len(h), func(i, j, k, l int) { num += R[i][j][k][l] * u[i] * v[j] * v[k] * u[l] })
	uu, uv, vv := form(h, u, u), form(h, u, v), form(h, v, v)
	return num / (uu*vv - uv*uv)
}

// region gauss-bonnet

// Total returns the integral of K dA over the rectangle [0, a] x [0, b] of a chart, by the midpoint rule with n
// times n points. If the metric is periodic in both coordinates, then the error is small already for small n.
func Total(g Metric, a, b float64, n int) float64 {
	sum := 0.0
	for i := range n {
		for j := range n {
			x := []float64{a * (float64(i) + 0.5) / float64(n), b * (float64(j) + 0.5) / float64(n)}
			sum += density(g, x)
		}
	}
	return sum * a * b / float64(n*n)
}

// endregion

// TotalDisc returns the integral of K dA over the unit disc of a chart, in polar coordinates: the midpoint rule
// with 4n points in the angle and the rule of Gauss with n points in the radius.
func TotalDisc(g Metric, n int) float64 {
	sum := 0.0
	r, w := gauss(n)
	for i := range r {
		for j := range 4 * n {
			t := 2 * math.Pi * (float64(j) + 0.5) / float64(4*n)
			sum += w[i] * r[i] * density(g, []float64{r[i] * math.Cos(t), r[i] * math.Sin(t)})
		}
	}
	return sum * 2 * math.Pi / float64(4*n)
}

// density returns K times the square root of det g, the integrand in the chart.
func density(g Metric, x []float64) float64 {
	h, _, R := Riemann(g, x)
	return R[0][1][1][0] / math.Sqrt(h[0][0]*h[1][1]-h[0][1]*h[1][0])
}

// gauss returns the n points and weights of the rule of Gauss on [0, 1]. The points are the zeros of the Legendre
// polynomial of degree n, moved from [-1, 1] and found by the method of Newton.
func gauss(n int) (x, w []float64) {
	for i := range n {
		z, d := math.Cos(math.Pi*(float64(i)+0.75)/(float64(n)+0.5)), 0.0
		for range 8 {
			p, q := 1.0, 0.0
			for k := 1; k <= n; k++ {
				p, q = (float64(2*k-1)*z*p-float64(k-1)*q)/float64(k), p
			}
			d = float64(n) * (z*p - q) / (z*z - 1)
			z -= p / d
		}
		x, w = append(x, (1+z)/2), append(w, 1/((1-z*z)*d*d))
	}
	return x, w
}

// each calls f for all i, j, k, l from 0 to n - 1.
func each(n int, f func(i, j, k, l int)) {
	for i := range n {
		for j := range n {
			for k := range n {
				for l := range n {
					f(i, j, k, l)
				}
			}
		}
	}
}

func matrix(n int) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

func tensor(n int) [][][][]float64 {
	R := make([][][][]float64, n)
	for i := range R {
		R[i] = make([][][]float64, n)
		for j := range R[i] {
			R[i][j] = matrix(n)
		}
	}
	return R
}

func values(a [][]Jet) [][]float64 {
	h := matrix(len(a))
	for i := range a {
		for j := range a {
			h[i][j] = a[i][j].V
		}
	}
	return h
}

// form returns the value h(u, v) of a bilinear form.
func form(h [][]float64, u, v []float64) float64 {
	s := 0.0
	for i := range u {
		for j := range v {
			s += h[i][j] * u[i] * v[j]
		}
	}
	return s
}

// inverse returns the inverse of a positive definite matrix, by the elimination of Gauss and Jordan without an
// exchange of rows.
func inverse(h [][]float64) [][]float64 {
	n := len(h)
	a := make([][]float64, n)
	for i := range a {
		a[i] = append(append([]float64{}, h[i]...), make([]float64, n)...)
		a[i][n+i] = 1
	}
	for p := range n {
		d := a[p][p]
		for j := range a[p] {
			a[p][j] /= d
		}
		for i := range a {
			if f := a[i][p]; i != p {
				for j := range a[i] {
					a[i][j] -= f * a[p][j]
				}
			}
		}
	}
	for i := range a {
		a[i] = a[i][n:]
	}
	return a
}
