// Package systems has the two algorithms of Chapter 12 of N11: the residual of
// an elliptic system by differences, for the examples of De Giorgi and of
// Giusti and Miranda, and plane elasticity with linear elements.
package systems

import "math"

// Field is a vector field on R^n without 0.
type Field func(x []float64) []float64

// Coupling gives the matrix B(x) of the system -div(A grad u) = 0 with the
// coefficients A xi = xi + (B : xi) B.
type Coupling func(x []float64) [][]float64

// Norm is the length of a vector.
func Norm(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v * v
	}
	return math.Sqrt(s)
}

// Power is the field x |x|^(-gamma).
func Power(gamma float64) Field {
	return func(x []float64) []float64 {
		c, u := math.Pow(Norm(x), -gamma), make([]float64, len(x))
		for i, v := range x {
			u[i] = c * v
		}
		return u
	}
}

// Radial is the matrix p I + q w w^T with w = x/|x|.
func Radial(p, q float64) Coupling {
	return func(x []float64) [][]float64 {
		n, r := len(x), Norm(x)
		b := zero(n)
		for i := range b {
			for j := range b {
				b[i][j] = q * x[i] * x[j] / (r * r)
			}
			b[i][i] += p
		}
		return b
	}
}

// DeGiorgi is the coupling of De Giorgi's example in R^n.
func DeGiorgi(n int) Coupling { return Radial(float64(n-2), float64(n)) }

// Exponent is the exponent gamma for which x |x|^(-gamma) solves De Giorgi's
// system in R^n.
func Exponent(n int) float64 {
	m, k := float64(n), float64(2*n-2)
	return m / 2 * (1 - 1/math.Sqrt(k*k+1))
}

// GiustiMiranda is the coupling B(u(x)) of the smooth nonlinear system.
func GiustiMiranda(u Field) Coupling {
	return func(x []float64) [][]float64 {
		n, v := len(x), u(x)
		s := Norm(v)
		b := zero(n)
		for i := range b {
			for j := range b {
				b[i][j] = 4 / float64(n-2) * v[i] * v[j] / (1 + s*s)
			}
			b[i][i]++
		}
		return b
	}
}

func zero(n int) [][]float64 {
	m := make([][]float64, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	return m
}

func dot(a, b [][]float64) float64 {
	s := 0.0
	for i := range a {
		for j := range a[i] {
			s += a[i][j] * b[i][j]
		}
	}
	return s
}

// region residual

// stencil is the difference quotient of order 4: points and weights.
var stencil = [4][2]float64{{-2, 1. / 12}, {-1, -8. / 12}, {1, 8. / 12}, {2, -1. / 12}}

func shifted(x []float64, j int, d float64) []float64 {
	y := append([]float64(nil), x...)
	y[j] += d
	return y
}

// Gradient has the entry d_i u^a in the row a and the column i.
func Gradient(u Field, x []float64, h float64) [][]float64 {
	g := zero(len(x))
	for i := range x {
		for _, s := range stencil {
			for a, v := range u(shifted(x, i, s[0]*h)) {
				g[a][i] += s[1] * v / h
			}
		}
	}
	return g
}

// Flux is A grad u = grad u + (B : grad u) B.
func Flux(b Coupling, u Field, x []float64, h float64) [][]float64 {
	g, m := Gradient(u, x, h), b(x)
	c := dot(m, g)
	for a := range g {
		for i := range g[a] {
			g[a][i] += c * m[a][i]
		}
	}
	return g
}

// Residual is the divergence of the flux at x, one number for each equation.
func Residual(b Coupling, u Field, x []float64, h float64) []float64 {
	r := make([]float64, len(x))
	for i := range x {
		for _, s := range stencil {
			for a, row := range Flux(b, u, shifted(x, i, s[0]*h), h) {
				r[a] += s[1] * row[i] / h
			}
		}
	}
	return r
}

// endregion

// ScaledEnergy is E(x, r) = (1/r) times the integral of |grad u|^2 over the
// ball B_r(x) in R^3, with m midpoints in the radius and in the height and 2m
// in the angle.
func ScaledEnergy(u Field, x []float64, r float64, m int) float64 {
	s, k := 0.0, float64(m)
	for a := 0; a < m; a++ {
		rho := (float64(a) + 0.5) / k * r
		for b := 0; b < m; b++ {
			z := 2*(float64(b)+0.5)/k - 1
			q := math.Sqrt(1 - z*z)
			for c := 0; c < 2*m; c++ {
				t := math.Pi * (float64(c) + 0.5) / k
				y := []float64{x[0] + rho*q*math.Cos(t), x[1] + rho*q*math.Sin(t), x[2] + rho*z}
				g := Gradient(u, y, 1e-3*Norm(y))
				s += rho * rho * dot(g, g)
			}
		}
	}
	return s * (r / k) * (2 / k) * (math.Pi / k) / r
}

// Body is the unit square with n times n squares, each cut into two triangles,
// for a material with the constants Lambda and Mu of Lamé.
type Body struct {
	N          int
	Lambda, Mu float64
}

// region elastic

// element adds the forces of one triangle to w. Its nodes are k, v is the
// displacement, and g has the gradients of the three hat functions times h.
func (p Body) element(w, v [][2]float64, k [3]int, g [3][2]float64) {
	var d [2][2]float64
	for c := 0; c < 3; c++ {
		for a := 0; a < 2; a++ {
			d[a][0] += v[k[c]][a] * g[c][0]
			d[a][1] += v[k[c]][a] * g[c][1]
		}
	}
	tr, sh := p.Lambda*(d[0][0]+d[1][1]), p.Mu*(d[0][1]+d[1][0])
	s := [2][2]float64{{tr + 2*p.Mu*d[0][0], sh}, {sh, tr + 2*p.Mu*d[1][1]}}
	for c := 0; c < 3; c++ {
		for a := 0; a < 2; a++ { // the area is h^2/2, the factors h cancel
			w[k[c]][a] += (s[a][0]*g[c][0] + s[a][1]*g[c][1]) / 2
		}
	}
}

// endregion

// Forces applies the matrix of plane elasticity: v[k] is the displacement of
// the node k, and the result has the integral of stress : strain for the hat
// functions. No matrix is stored.
func (p Body) Forces(v [][2]float64) [][2]float64 {
	w, m := make([][2]float64, len(v)), p.N+1
	for j := 0; j < p.N; j++ {
		for i := 0; i < p.N; i++ {
			k := j*m + i
			p.element(w, v, [3]int{k, k + 1, k + m}, [3][2]float64{{-1, -1}, {1, 0}, {0, 1}})
			p.element(w, v, [3]int{k + m + 1, k + m, k + 1}, [3][2]float64{{1, 1}, {-1, 0}, {0, -1}})
		}
	}
	for k := range w {
		if i, j := k%m, k/m; i == 0 || j == 0 || i == p.N || j == p.N {
			w[k] = [2]float64{} // clamped
		}
	}
	return w
}

// Solve gives the displacement of the body, clamped on its whole boundary, for
// the load f, by conjugate gradients.
func (p Body) Solve(f func(x, y float64) [2]float64) [][2]float64 {
	m, h := p.N+1, 1/float64(p.N)
	v, r := make([][2]float64, m*m), make([][2]float64, m*m)
	for j := 1; j < p.N; j++ {
		for i := 1; i < p.N; i++ {
			l := f(float64(i)*h, float64(j)*h)
			r[j*m+i] = [2]float64{h * h * l[0], h * h * l[1]}
		}
	}
	in := func(a, b [][2]float64) float64 {
		s := 0.0
		for k := range a {
			s += a[k][0]*b[k][0] + a[k][1]*b[k][1]
		}
		return s
	}
	q := append([][2]float64(nil), r...)
	rho := in(r, r)
	for first := rho; rho > 1e-24*first; {
		w := p.Forces(q)
		alpha := rho / in(q, w)
		for k := range v {
			for a := 0; a < 2; a++ {
				v[k][a] += alpha * q[k][a]
				r[k][a] -= alpha * w[k][a]
			}
		}
		old := rho
		rho = in(r, r)
		for k := range q {
			for a := 0; a < 2; a++ {
				q[k][a] = r[k][a] + rho/old*q[k][a]
			}
		}
	}
	return v
}
