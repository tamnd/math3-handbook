// Package stiff has the programs of Chapter 12 of C1: stiff problems and the stability of methods on them. It
// computes the stability function R(z) of a Runge-Kutta method, the stability region of a method on a grid, the
// boundary locus of a linear multistep method, and it solves stiff problems by the Radau IIA method with three
// stages and by the BDF2 method with variable steps, both with Newton's method and step size control. Robertson's
// problem of chemical kinetics is the test problem.
package stiff

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/C1/ode"
)

// RK is the Butcher tableau of a Runge-Kutta method, explicit or implicit.
type RK struct {
	A    [][]float64
	B, C []float64
}

var s6 = math.Sqrt(6)

// Tableaux of some methods.
var (
	Euler         = RK{A: [][]float64{{0}}, B: []float64{1}, C: []float64{0}}
	RK4           = RK{A: [][]float64{{0, 0, 0, 0}, {0.5, 0, 0, 0}, {0, 0.5, 0, 0}, {0, 0, 1, 0}}, B: []float64{1.0 / 6, 1.0 / 3, 1.0 / 3, 1.0 / 6}, C: []float64{0, 0.5, 0.5, 1}}
	ImplicitEuler = RK{A: [][]float64{{1}}, B: []float64{1}, C: []float64{1}}
	Trapezoid     = RK{A: [][]float64{{0, 0}, {0.5, 0.5}}, B: []float64{0.5, 0.5}, C: []float64{0, 1}}
	Gauss2        = RK{A: [][]float64{{0.25, 0.25 - math.Sqrt(3)/6}, {0.25 + math.Sqrt(3)/6, 0.25}}, B: []float64{0.5, 0.5}, C: []float64{0.5 - math.Sqrt(3)/6, 0.5 + math.Sqrt(3)/6}}
	Radau2        = RK{A: [][]float64{{5.0 / 12, -1.0 / 12}, {0.75, 0.25}}, B: []float64{0.75, 0.25}, C: []float64{1.0 / 3, 1}}
	Radau3        = RK{
		A: [][]float64{
			{(88 - 7*s6) / 360, (296 - 169*s6) / 1800, (-2 + 3*s6) / 225},
			{(296 + 169*s6) / 1800, (88 + 7*s6) / 360, (-2 - 3*s6) / 225},
			{(16 - s6) / 36, (16 + s6) / 36, 1.0 / 9}},
		B: []float64{(16 - s6) / 36, (16 + s6) / 36, 1.0 / 9},
		C: []float64{(4 - s6) / 10, (4 + s6) / 10, 1}}
)

// csolve solves M x = b for a complex matrix by Gaussian elimination with partial pivoting. It overwrites M and b.
func csolve(M [][]complex128, b []complex128) []complex128 {
	n := len(b)
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if cmplx.Abs(M[i][k]) > cmplx.Abs(M[p][k]) {
				p = i
			}
		}
		M[k], M[p], b[k], b[p] = M[p], M[k], b[p], b[k]
		for i := k + 1; i < n; i++ {
			l := M[i][k] / M[k][k]
			for j := k; j < n; j++ {
				M[i][j] -= l * M[k][j]
			}
			b[i] -= l * b[k]
		}
	}
	x := make([]complex128, n)
	for i := n - 1; i >= 0; i-- {
		s := b[i]
		for j := i + 1; j < n; j++ {
			s -= M[i][j] * x[j]
		}
		x[i] = s / M[i][i]
	}
	return x
}

// Stability returns R(z) = 1 + z b^T (I - zA)^{-1} 1, the value y_1 / y_0 of one step on y' = lambda y with
// z = h lambda.
func Stability(m RK, z complex128) complex128 {
	// region stability-function
	s := len(m.B)
	M := make([][]complex128, s) // I - zA
	one := make([]complex128, s)
	for i := range M {
		M[i] = make([]complex128, s)
		for j := range M[i] {
			M[i][j] = -z * complex(m.A[i][j], 0)
		}
		M[i][i]++
		one[i] = 1
	}
	k := csolve(M, one) // the stages: (I - zA) k = 1
	r := complex(1, 0)
	for i := range k {
		r += z * complex(m.B[i], 0) * k[i]
	}
	return r
	// endregion
}

// MaxRoot returns the largest size of the roots of rho(zeta) - z sigma(zeta) of the linear multistep method with
// the coefficients alpha and beta (constant term first), found by the Durand-Kerner iteration.
func MaxRoot(alpha, beta []float64, z complex128) float64 {
	k := len(alpha) - 1
	c := make([]complex128, k+1)
	for j := range c {
		c[j] = complex(alpha[j], 0) - z*complex(beta[j], 0)
	}
	for j := range c { // make the polynomial monic
		c[j] /= c[k]
	}
	p := func(x complex128) complex128 {
		v := complex(0, 0)
		for j := k; j >= 0; j-- {
			v = v*x + c[j]
		}
		return v
	}
	r := make([]complex128, k)
	for i := range r {
		r[i] = cmplx.Pow(complex(0.4, 0.9), complex(float64(i), 0)) * complex(1+cmplx.Abs(c[0]), 0)
	}
	for it := 0; it < 500; it++ {
		moved := 0.0
		for i := range r {
			d := complex(1, 0)
			for j := range r {
				if j != i {
					d *= r[i] - r[j]
				}
			}
			step := p(r[i]) / d
			r[i] -= step
			moved = math.Max(moved, cmplx.Abs(step))
		}
		if moved < 1e-15 {
			break
		}
	}
	m := 0.0
	for _, x := range r {
		m = math.Max(m, cmplx.Abs(x))
	}
	return m
}

// RegionGrid marks the points of an nx by ny grid over [x0, x1] x [y0, y1] where stable(z) holds. Row j is the
// imaginary part y0 + j (y1 - y0) / (ny - 1).
func RegionGrid(stable func(z complex128) bool, x0, x1, y0, y1 float64, nx, ny int) [][]bool {
	// region region-grid
	g := make([][]bool, ny)
	for j := range g {
		g[j] = make([]bool, nx)
		y := y0 + float64(j)*(y1-y0)/float64(ny-1)
		for i := range g[j] {
			x := x0 + float64(i)*(x1-x0)/float64(nx-1)
			g[j][i] = stable(complex(x, y))
		}
	}
	return g
	// endregion
}

// BoundaryLocus returns n + 1 points z = rho(e^{i theta}) / sigma(e^{i theta}) for theta from 0 to 2 pi.
func BoundaryLocus(alpha, beta []float64, n int) []complex128 {
	// region boundary-locus
	zs := make([]complex128, n+1)
	for m := range zs {
		zeta := cmplx.Exp(complex(0, 2*math.Pi*float64(m)/float64(n)))
		rho, sigma, pw := complex(0, 0), complex(0, 0), complex(1, 0)
		for j := range alpha {
			rho += complex(alpha[j], 0) * pw
			sigma += complex(beta[j], 0) * pw
			pw *= zeta
		}
		zs[m] = rho / sigma
	}
	return zs
	// endregion
}

// solve solves M x = b for a real matrix by Gaussian elimination with partial pivoting.
func solve(M [][]float64, b []float64) []float64 {
	n := len(b)
	A := make([][]float64, n)
	for i := range A {
		A[i] = append(append([]float64(nil), M[i]...), b[i])
	}
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(A[i][k]) > math.Abs(A[p][k]) {
				p = i
			}
		}
		A[k], A[p] = A[p], A[k]
		for i := k + 1; i < n; i++ {
			l := A[i][k] / A[k][k]
			for j := k; j <= n; j++ {
				A[i][j] -= l * A[k][j]
			}
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := A[i][n]
		for j := i + 1; j < n; j++ {
			s -= A[i][j] * x[j]
		}
		x[i] = s / A[i][i]
	}
	return x
}

// RadauStep makes one step of size h of the Radau IIA method with three stages. It solves the stage equations
// Z_i = h sum_j a_ij f(t + c_j h, y + Z_j) by simplified Newton, with the Jacobian taken once at (t, y). It returns
// the new value y + Z_3, the number of evaluations of f, and false if Newton does not converge in 10 iterations.
func RadauStep(f ode.F, jac ode.Jac, t float64, y []float64, h float64) ([]float64, int, bool) {
	m := Radau3
	s, n := len(m.C), len(y)
	// region radau-iia
	J := jac(t, y)
	M := make([][]float64, s*n) // I - h (A kron J)
	for i := 0; i < s; i++ {
		for p := 0; p < n; p++ {
			M[i*n+p] = make([]float64, s*n)
			for j := 0; j < s; j++ {
				for q := 0; q < n; q++ {
					M[i*n+p][j*n+q] = -h * m.A[i][j] * J[p][q]
				}
			}
			M[i*n+p][i*n+p]++
		}
	}
	Z := make([]float64, s*n) // the stage increments Z_i = Y_i - y, from 0
	evals := 0
	for it := 0; it < 10; it++ {
		F := make([][]float64, s)
		for j := 0; j < s; j++ {
			Y := make([]float64, n)
			for p := range Y {
				Y[p] = y[p] + Z[j*n+p]
			}
			F[j] = f(t+m.C[j]*h, Y)
		}
		evals += s
		G := make([]float64, s*n) // minus the residual of Z = h (A kron I) F
		for i := 0; i < s; i++ {
			for p := 0; p < n; p++ {
				g := Z[i*n+p]
				for j := 0; j < s; j++ {
					g -= h * m.A[i][j] * F[j][p]
				}
				G[i*n+p] = -g
			}
		}
		d := solve(M, G)
		small := true
		for i := range Z {
			Z[i] += d[i]
			if math.Abs(d[i]) > 1e-12*(1+ode.Norm(y)) {
				small = false
			}
		}
		if small {
			z := make([]float64, n)
			for p := range z {
				z[p] = y[p] + Z[(s-1)*n+p] // the method is stiffly accurate: y_1 = Y_s
			}
			return z, evals, true
		}
	}
	// endregion
	return nil, evals, false
}

// Result is a solution on the accepted points, with the counts of the work.
type Result struct {
	T            []float64
	Y            [][]float64
	Steps, Evals int
	Rejected     int
}

// errNorm is the largest size of d_i / (atol + rtol max(|y_i|, |z_i|)).
func errNorm(d, y, z []float64, rtol, atol float64) float64 {
	e := 0.0
	for i := range d {
		sc := atol + rtol*math.Max(math.Abs(y[i]), math.Abs(z[i]))
		e = math.Max(e, math.Abs(d[i])/sc)
	}
	return e
}

// Radau solves y' = f(t, y) on [t0, t1] by Radau IIA with three stages and step size control by step doubling:
// one step of size h is compared with two of size h/2, and the difference divided by 2^5 - 1 estimates the error
// of the two half steps, which are kept.
func Radau(f ode.F, jac ode.Jac, t0, t1 float64, y0 []float64, rtol, atol, h0 float64) Result {
	t, y, h := t0, append([]float64(nil), y0...), h0
	res := Result{T: []float64{t}, Y: [][]float64{y}}
	for t < t1*(1-1e-14) && res.Steps+res.Rejected < 100000 {
		h = math.Min(h, t1-t)
		y1, e1, ok1 := RadauStep(f, jac, t, y, h)
		ym, e2, ok2 := RadauStep(f, jac, t, y, h/2)
		res.Evals += e1 + e2
		var y2 []float64
		ok3 := false
		if ok2 {
			var e3 int
			y2, e3, ok3 = RadauStep(f, jac, t+h/2, ym, h/2)
			res.Evals += e3
		}
		if !ok1 || !ok3 {
			h /= 4
			res.Rejected++
			continue
		}
		d := make([]float64, len(y))
		for i := range d {
			d[i] = y2[i] - y1[i]
		}
		err := errNorm(d, y, y2, rtol, atol) / 31
		if err <= 1 {
			t, y = t+h, y2
			res.T, res.Y = append(res.T, t), append(res.Y, y)
			res.Steps++
		} else {
			res.Rejected++
		}
		h *= math.Min(4, math.Max(0.2, 0.9*math.Pow(1/math.Max(err, 1e-10), 1.0/6)))
	}
	return res
}

// BDF2 solves y' = f(t, y) on [t0, t1] by the BDF2 method with variable steps. With w = h_n / h_{n-1} the step is
// y_{n+1} - (1+w)^2/(1+2w) y_n + w^2/(1+2w) y_{n-1} = h_n (1+w)/(1+2w) f(t_{n+1}, y_{n+1}), solved by Newton's
// method. The first step is an implicit Euler step of size h0. The local error is estimated by 2/9 h^3 |y”'|,
// with y”' from the third divided difference of the last four values.
func BDF2(f ode.F, jac ode.Jac, t0, t1 float64, y0 []float64, rtol, atol, h0 float64) Result {
	n := len(y0)
	res := Result{T: []float64{t0}, Y: [][]float64{append([]float64(nil), y0...)}}
	newton := func(t float64, g []float64, c float64, z []float64) ([]float64, bool) {
		// region bdf-variable
		// solve z = g + c f(t, z) by Newton's method from the given z
		for it := 0; it < 10; it++ {
			fz := f(t, z)
			res.Evals++
			r := make([]float64, n)
			for i := range r {
				r[i] = -(z[i] - g[i] - c*fz[i])
			}
			J := jac(t, z)
			M := make([][]float64, n) // I - c J
			for i := range M {
				M[i] = make([]float64, n)
				for j := range M[i] {
					M[i][j] = -c * J[i][j]
				}
				M[i][i]++
			}
			d := solve(M, r)
			small := true
			for i := range z {
				z[i] += d[i]
				if math.Abs(d[i]) > 1e-12*(1+ode.Norm(z)) {
					small = false
				}
			}
			if small {
				return z, true
			}
		}
		// endregion
		return z, false
	}
	// the first step: implicit Euler
	z, _ := newton(t0+h0, y0, h0, append([]float64(nil), y0...))
	res.T, res.Y = append(res.T, t0+h0), append(res.Y, z)
	res.Steps++
	h, hprev := h0, h0
	for res.T[len(res.T)-1] < t1*(1-1e-14) && res.Steps+res.Rejected < 1000000 {
		m := len(res.T) - 1
		t, yn, yp := res.T[m], res.Y[m], res.Y[m-1]
		h = math.Min(h, t1-t)
		w := h / hprev
		a1, a0, b := (1+w)*(1+w)/(1+2*w), -w*w/(1+2*w), (1+w)/(1+2*w)
		g := make([]float64, n)
		z0 := make([]float64, n)
		for i := range g {
			g[i] = a1*yn[i] + a0*yp[i]
			z0[i] = yn[i] + w*(yn[i]-yp[i]) // the linear extrapolation starts Newton
		}
		z, ok := newton(t+h, g, b*h, z0)
		if !ok {
			h /= 4
			res.Rejected++
			continue
		}
		err := 0.0
		if m >= 2 { // the third divided difference over t_{m-2}, ..., t_{m+1}
			ts := []float64{res.T[m-2], res.T[m-1], t, t + h}
			d := make([]float64, n)
			for i := range d {
				v := []float64{res.Y[m-2][i], res.Y[m-1][i], yn[i], z[i]}
				for lvl := 1; lvl <= 3; lvl++ {
					for j := 3; j >= lvl; j-- {
						v[j] = (v[j] - v[j-1]) / (ts[j] - ts[j-lvl])
					}
				}
				d[i] = 2.0 / 9 * h * h * h * 6 * v[3]
			}
			err = errNorm(d, yn, z, rtol, atol)
		}
		if err <= 1 {
			res.T, res.Y = append(res.T, t+h), append(res.Y, z)
			res.Steps++
			hprev = h
		} else {
			res.Rejected++
		}
		h *= math.Min(2, math.Max(0.2, 0.9*math.Pow(1/math.Max(err, 1e-10), 1.0/3)))
	}
	return res
}

// Robertson is the right side of Robertson's problem of chemical kinetics:
// y1' = -0.04 y1 + 10^4 y2 y3, y2' = 0.04 y1 - 10^4 y2 y3 - 3 10^7 y2^2, y3' = 3 10^7 y2^2.
func Robertson(t float64, y []float64) []float64 {
	// region robertson
	return []float64{
		-0.04*y[0] + 1e4*y[1]*y[2],
		0.04*y[0] - 1e4*y[1]*y[2] - 3e7*y[1]*y[1],
		3e7 * y[1] * y[1],
	}
	// endregion
}

// RobertsonJac is the Jacobian of Robertson.
func RobertsonJac(t float64, y []float64) [][]float64 {
	return [][]float64{
		{-0.04, 1e4 * y[2], 1e4 * y[1]},
		{0.04, -1e4*y[2] - 6e7*y[1], -1e4 * y[1]},
		{0, 6e7 * y[1], 0},
	}
}
