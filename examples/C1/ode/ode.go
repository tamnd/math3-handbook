// Package ode has the programs of Chapter 10 of C1: one-step methods for the initial value problem y' = f(t, y)
// with y in R^n. It has Euler's method, Heun's method, the midpoint method and the classical Runge-Kutta method,
// an explicit Runge-Kutta step for any Butcher tableau, the Dormand-Prince pair 5(4) with step size control, the
// implicit Euler and trapezoidal methods with Newton's method for the stage equation, and the symplectic Euler
// method. Chapters 11 and 12 import it.
package ode

import "math"

// F is the right side of y' = f(t, y). It returns a new slice.
type F func(t float64, y []float64) []float64

// Jac is the Jacobian matrix of f with respect to y at (t, y).
type Jac func(t float64, y []float64) [][]float64

// Step makes one step of size h from (t, y) and returns the new value.
type Step func(f F, t float64, y []float64, h float64) []float64

// axpy returns y + a x.
func axpy(y []float64, a float64, x []float64) []float64 {
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + a*x[i]
	}
	return z
}

// Norm returns the max norm of x.
func Norm(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s = math.Max(s, math.Abs(v))
	}
	return s
}

// Diff returns the max norm of x - y.
func Diff(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s = math.Max(s, math.Abs(x[i]-y[i]))
	}
	return s
}

// Solve makes n steps of size h from (t0, y0) and returns y_0, ..., y_n.
func Solve(step Step, f F, t0 float64, y0 []float64, h float64, n int) [][]float64 {
	ys := [][]float64{append([]float64(nil), y0...)}
	for k := 0; k < n; k++ {
		// region solve
		t := t0 + float64(k)*h // t_k = t_0 + k h, not a running sum
		ys = append(ys, step(f, t, ys[k], h))
		// endregion
	}
	return ys
}

// Counter wraps f and counts its evaluations in *n.
func Counter(f F, n *int) F {
	return func(t float64, y []float64) []float64 {
		*n++
		return f(t, y)
	}
}

// Euler makes one step of Euler's method.
func Euler(f F, t float64, y []float64, h float64) []float64 {
	// region euler
	return axpy(y, h, f(t, y)) // y_{n+1} = y_n + h f(t_n, y_n)
	// endregion
}

// Heun makes one step of Heun's method.
func Heun(f F, t float64, y []float64, h float64) []float64 {
	// region heun
	k1 := f(t, y)
	k2 := f(t+h, axpy(y, h, k1)) // the slope at the Euler point
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + h/2*(k1[i]+k2[i])
	}
	return z
	// endregion
}

// Midpoint makes one step of the explicit midpoint method.
func Midpoint(f F, t float64, y []float64, h float64) []float64 {
	k1 := f(t, y)
	return axpy(y, h, f(t+h/2, axpy(y, h/2, k1)))
}

// RK4 makes one step of the classical Runge-Kutta method.
func RK4(f F, t float64, y []float64, h float64) []float64 {
	// region rk4
	k1 := f(t, y)
	k2 := f(t+h/2, axpy(y, h/2, k1))
	k3 := f(t+h/2, axpy(y, h/2, k2))
	k4 := f(t+h, axpy(y, h, k3))
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
	}
	return z
	// endregion
}

// Tableau is the Butcher tableau of an explicit Runge-Kutta method: A is strictly lower triangular.
type Tableau struct {
	A    [][]float64
	B, C []float64
}

// Explicit returns the step of the explicit Runge-Kutta method with the tableau T.
func Explicit(T Tableau) Step {
	return func(f F, t float64, y []float64, h float64) []float64 {
		// region explicit-rk
		s := len(T.B)
		k := make([][]float64, s)
		for i := 0; i < s; i++ {
			yi := append([]float64(nil), y...) // the stage value Y_i
			for j := 0; j < i; j++ {
				for m := range yi {
					yi[m] += h * T.A[i][j] * k[j][m]
				}
			}
			k[i] = f(t+T.C[i]*h, yi) // the slope k_i = f(t + c_i h, Y_i)
		}
		z := append([]float64(nil), y...)
		for i := 0; i < s; i++ {
			for m := range z {
				z[m] += h * T.B[i] * k[i][m]
			}
		}
		return z
		// endregion
	}
}

// The tableaux of some explicit methods.
var (
	EulerTableau    = Tableau{A: [][]float64{{0}}, B: []float64{1}, C: []float64{0}}
	HeunTableau     = Tableau{A: [][]float64{{0, 0}, {1, 0}}, B: []float64{0.5, 0.5}, C: []float64{0, 1}}
	MidpointTableau = Tableau{A: [][]float64{{0, 0}, {0.5, 0}}, B: []float64{0, 1}, C: []float64{0, 0.5}}
	Heun3Tableau    = Tableau{A: [][]float64{{0, 0, 0}, {1.0 / 3, 0, 0}, {0, 2.0 / 3, 0}},
		B: []float64{0.25, 0, 0.75}, C: []float64{0, 1.0 / 3, 2.0 / 3}}
	RK4Tableau = Tableau{A: [][]float64{{0, 0, 0, 0}, {0.5, 0, 0, 0}, {0, 0.5, 0, 0}, {0, 0, 1, 0}},
		B: []float64{1.0 / 6, 1.0 / 3, 1.0 / 3, 1.0 / 6}, C: []float64{0, 0.5, 0.5, 1}}
)

// The Dormand-Prince pair 5(4): the nodes, the matrix, the weights of order 5 (the last row of the matrix) and
// the weights of order 4.
var (
	dpC = []float64{0, 1.0 / 5, 3.0 / 10, 4.0 / 5, 8.0 / 9, 1, 1}
	dpA = [][]float64{
		{},
		{1.0 / 5},
		{3.0 / 40, 9.0 / 40},
		{44.0 / 45, -56.0 / 15, 32.0 / 9},
		{19372.0 / 6561, -25360.0 / 2187, 64448.0 / 6561, -212.0 / 729},
		{9017.0 / 3168, -355.0 / 33, 46732.0 / 5247, 49.0 / 176, -5103.0 / 18656},
		{35.0 / 384, 0, 500.0 / 1113, 125.0 / 192, -2187.0 / 6784, 11.0 / 84},
	}
	dpB5 = []float64{35.0 / 384, 0, 500.0 / 1113, 125.0 / 192, -2187.0 / 6784, 11.0 / 84, 0}
	dpB4 = []float64{5179.0 / 57600, 0, 7571.0 / 16695, 393.0 / 640, -92097.0 / 339200, 187.0 / 2100, 1.0 / 40}
)

// Result is the output of DoPri.
type Result struct {
	T        []float64   // the accepted points t_0, t_1, ...
	Y        [][]float64 // the values at these points
	Evals    int         // the number of evaluations of f
	Rejected int         // the number of rejected steps
}

// DoPri solves y' = f(t, y), y(t0) = y0 on [t0, t1] by the Dormand-Prince pair 5(4) with step size control. The
// error of a step is measured in the root mean square norm with the scale tol (1 + max(|y_i|, |z_i|)), so tol is a
// relative and an absolute tolerance. The first step is h0.
func DoPri(f F, t0, t1 float64, y0 []float64, tol, h0 float64) Result {
	const fac, facmin, facmax = 0.9, 0.2, 5.0
	n := len(y0)
	r := Result{T: []float64{t0}, Y: [][]float64{append([]float64(nil), y0...)}}
	t, y, h := t0, r.Y[0], h0
	k := make([][]float64, 7)
	k[0] = f(t, y)
	r.Evals = 1
	for t < t1 {
		if t+h > t1 {
			h = t1 - t
		}
		var z []float64 // the value of order 5; it is the last stage value, so k[6] = f(t + h, z)
		for i := 1; i < 7; i++ {
			yi := append([]float64(nil), y...)
			for j := 0; j < i; j++ {
				for m := 0; m < n; m++ {
					yi[m] += h * dpA[i][j] * k[j][m]
				}
			}
			k[i] = f(t+dpC[i]*h, yi)
			z = yi
		}
		r.Evals += 6
		// region dopri
		err := 0.0
		for m := 0; m < n; m++ {
			e := 0.0 // the difference of the values of order 5 and order 4
			for j := 0; j < 7; j++ {
				e += h * (dpB5[j] - dpB4[j]) * k[j][m]
			}
			sc := tol * (1 + math.Max(math.Abs(y[m]), math.Abs(z[m])))
			err += (e / sc) * (e / sc)
		}
		err = math.Sqrt(err / float64(n)) // the estimate divided by the tolerance
		hnew := h * math.Min(facmax, math.Max(facmin, fac*math.Pow(1/err, 0.2)))
		if err <= 1 { // accept the step
			t, y = t+h, z
			r.T, r.Y = append(r.T, t), append(r.Y, z)
			k[0] = k[6] // the first slope of the next step costs nothing
		} else {
			r.Rejected++
			hnew = math.Min(hnew, h) // do not grow after a rejection
		}
		h = hnew
		// endregion
	}
	return r
}

// solve returns the solution x of Mx = b by Gaussian elimination with partial pivoting; M and b are changed.
func solve(M [][]float64, b []float64) []float64 {
	n := len(b)
	for j := 0; j < n; j++ {
		p := j
		for i := j + 1; i < n; i++ {
			if math.Abs(M[i][j]) > math.Abs(M[p][j]) {
				p = i
			}
		}
		M[j], M[p] = M[p], M[j]
		b[j], b[p] = b[p], b[j]
		for i := j + 1; i < n; i++ {
			l := M[i][j] / M[j][j]
			for m := j; m < n; m++ {
				M[i][m] -= l * M[j][m]
			}
			b[i] -= l * b[j]
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := b[i]
		for m := i + 1; m < n; m++ {
			s -= M[i][m] * x[m]
		}
		x[i] = s / M[i][i]
	}
	return x
}

// newton solves z = y + h theta f(t + h, z) + g by Newton's method from z = y, where g is a fixed vector. It stops
// when the Newton correction has max norm at most 1e-14 (1 + |z|), or after 20 iterations. It returns z and the
// number of iterations.
func newton(f F, jac Jac, t float64, y, g []float64, h, theta float64) ([]float64, int) {
	n := len(y)
	z := append([]float64(nil), y...)
	for it := 1; it <= 20; it++ {
		// region newton
		fz := f(t+h, z)
		r := make([]float64, n) // the residual r = z - y - h theta f(t + h, z) - g
		for i := range r {
			r[i] = -(z[i] - y[i] - h*theta*fz[i] - g[i])
		}
		J := jac(t+h, z)
		M := make([][]float64, n) // M = I - h theta J
		for i := range M {
			M[i] = make([]float64, n)
			for j := range M[i] {
				M[i][j] = -h * theta * J[i][j]
			}
			M[i][i]++
		}
		d := solve(M, r)
		for i := range z {
			z[i] += d[i]
		}
		// endregion
		if Norm(d) <= 1e-14*(1+Norm(z)) {
			return z, it
		}
	}
	return z, 20
}

// ImplicitEuler returns the step of the implicit Euler method, which solves z = y + h f(t + h, z) by Newton's
// method with the Jacobian jac.
func ImplicitEuler(jac Jac) Step {
	return func(f F, t float64, y []float64, h float64) []float64 {
		// region implicit-euler
		zero := make([]float64, len(y))
		z, _ := newton(f, jac, t, y, zero, h, 1) // z = y + h f(t + h, z)
		return z
		// endregion
	}
}

// Trapezoid returns the step of the trapezoidal method, which solves z = y + h/2 (f(t, y) + f(t + h, z)) by
// Newton's method with the Jacobian jac.
func Trapezoid(jac Jac) Step {
	return func(f F, t float64, y []float64, h float64) []float64 {
		// region trapezoid
		g := f(t, y)
		for i := range g {
			g[i] *= h / 2 // the known half of the step
		}
		z, _ := newton(f, jac, t, y, g, h, 0.5) // z = y + h/2 f(t, y) + h/2 f(t + h, z)
		return z
		// endregion
	}
}

// FixedPointEuler makes one implicit Euler step by the fixed point iteration z <- y + h f(t + h, z) from z = y.
// It returns z and the number of iterations, at most maxit; it stops when the change has max norm at most
// 1e-14 (1 + |z|).
func FixedPointEuler(f F, t float64, y []float64, h float64, maxit int) ([]float64, int) {
	z := append([]float64(nil), y...)
	for it := 1; it <= maxit; it++ {
		w := axpy(y, h, f(t+h, z))
		d := Diff(w, z)
		z = w
		if d <= 1e-14*(1+Norm(z)) {
			return z, it
		}
	}
	return z, maxit
}

// SymplecticEuler makes one step of the symplectic Euler method for q' = p, p' = force(q): first p, then q with
// the new p.
func SymplecticEuler(force func(q []float64) []float64, q, p []float64, h float64) ([]float64, []float64) {
	// region symplectic-euler
	p1 := axpy(p, h, force(q)) // p_{n+1} = p_n + h F(q_n)
	q1 := axpy(q, h, p1)       // q_{n+1} = q_n + h p_{n+1}
	return q1, p1
	// endregion
}

// The Arenstorf orbit of the restricted three-body problem: a light body moves in the plane of the earth and
// the moon, in coordinates that turn with them. The state is (y1, y2, y1', y2'), and the orbit is periodic with
// the period ArenstorfT.
const (
	ArenstorfMu = 0.012277471
	ArenstorfT  = 17.0652165601579625588917206249
)

// ArenstorfY0 is the start of the periodic orbit.
var ArenstorfY0 = []float64{0.994, 0, 0, -2.00158510637908252240537862224}

// Arenstorf is the right side of the Arenstorf problem as a first order system.
func Arenstorf(t float64, y []float64) []float64 {
	mu := ArenstorfMu
	nu := 1 - mu
	d1 := math.Pow((y[0]+mu)*(y[0]+mu)+y[1]*y[1], 1.5)
	d2 := math.Pow((y[0]-nu)*(y[0]-nu)+y[1]*y[1], 1.5)
	return []float64{
		y[2],
		y[3],
		y[0] + 2*y[3] - nu*(y[0]+mu)/d1 - mu*(y[0]-nu)/d2,
		y[1] - 2*y[2] - nu*y[1]/d1 - mu*y[1]/d2,
	}
}
