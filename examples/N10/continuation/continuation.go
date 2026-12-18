// Package continuation computes the examples of N10 Chapter 5. Continue
// follows a branch of solutions of F(x, mu) = 0 by pseudo-arclength
// continuation and reports the folds, where the branch turns back in mu, and,
// for the fixed points of a map, the flips, where a multiplier crosses -1
// (alg:bif-continuation). Lyapunov computes the first Lyapunov coefficient of
// a planar vector field at an equilibrium whose Jacobian matrix has the
// eigenvalues ±iω (alg:bif-lyapunov-coefficient).
package continuation

import (
	"errors"
	"math"
)

// ErrSingular is returned when a linear system has no unique solution.
var ErrSingular = errors.New("continuation: singular matrix")

// ErrNewton is returned when the corrector does not converge.
var ErrNewton = errors.New("continuation: Newton's method did not converge")

// ErrNotHopf is returned when the Jacobian matrix has no pair ±iω.
var ErrNotHopf = errors.New("continuation: the Jacobian matrix is not a centre")

// Field is a family of maps of R^n, F(x, mu), with mu a real parameter.
type Field func(x []float64, mu float64) []float64

// Point is a point (x, mu) of a branch.
type Point struct {
	X  []float64
	Mu float64
}

// Event is a fold or a flip found on a branch.
type Event struct {
	Kind string // "fold" or "flip"
	Point
}

// solve solves A x = b by Gaussian elimination with partial pivoting, and
// returns x and the determinant of A. A and b are not changed.
func solve(a [][]float64, b []float64) ([]float64, float64, error) {
	n := len(b)
	m := make([][]float64, n)
	for i := range m {
		m[i] = append(append([]float64{}, a[i]...), b[i])
	}
	det := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		if m[p][c] == 0 {
			return nil, 0, ErrSingular
		}
		if p != c {
			m[p], m[c] = m[c], m[p]
			det = -det
		}
		det *= m[c][c]
		for r := c + 1; r < n; r++ {
			f := m[r][c] / m[c][c]
			for k := c; k <= n; k++ {
				m[r][k] -= f * m[c][k]
			}
		}
	}
	x := make([]float64, n)
	for r := n - 1; r >= 0; r-- {
		s := m[r][n]
		for k := r + 1; k < n; k++ {
			s -= m[r][k] * x[k]
		}
		x[r] = s / m[r][r]
	}
	return x, det, nil
}

// Det returns the determinant of a square matrix.
func Det(a [][]float64) float64 {
	_, d, err := solve(a, make([]float64, len(a)))
	if err != nil {
		return 0
	}
	return d
}

// jacobian returns the n × (n+1) matrix of the derivatives of F in (x, mu),
// by central differences.
func jacobian(F Field, u []float64) [][]float64 {
	n := len(u) - 1
	const h = 1e-6
	J := make([][]float64, n)
	for i := range J {
		J[i] = make([]float64, n+1)
	}
	for k := 0; k <= n; k++ {
		up := append([]float64{}, u...)
		um := append([]float64{}, u...)
		up[k] += h
		um[k] -= h
		fp := F(up[:n], up[n])
		fm := F(um[:n], um[n])
		for i := 0; i < n; i++ {
			J[i][k] = (fp[i] - fm[i]) / (2 * h)
		}
	}
	return J
}

// tangent returns the unit tangent t of the branch at u, with the sign that
// makes t·prev > 0: it solves [D F; prev] t = (0, ..., 0, 1).
func tangent(F Field, u, prev []float64) ([]float64, error) {
	n := len(u) - 1
	J := jacobian(F, u)
	A := append(J, prev)
	b := make([]float64, n+1)
	b[n] = 1
	t, _, err := solve(A, b)
	if err != nil {
		return nil, err
	}
	return unit(t), nil
}

func unit(v []float64) []float64 {
	s := 0.0
	for _, x := range v {
		s += x * x
	}
	s = math.Sqrt(s)
	w := make([]float64, len(v))
	for i, x := range v {
		w[i] = x / s
	}
	return w
}

// correct moves the predicted point p back onto the branch by Newton's method
// on F(u) = 0, t·(u - p) = 0.
func correct(F Field, p, t []float64) ([]float64, error) {
	n := len(p) - 1
	u := append([]float64{}, p...)
	for it := 0; it < 30; it++ {
		f := F(u[:n], u[n])
		r := 0.0
		for k := range u {
			r += t[k] * (u[k] - p[k])
		}
		g := append(append([]float64{}, f...), r)
		J := jacobian(F, u)
		A := append(J, t)
		d, _, err := solve(A, g)
		if err != nil {
			return nil, err
		}
		s := 0.0
		for k := range u {
			u[k] -= d[k]
			s += d[k] * d[k]
		}
		if math.Sqrt(s) < 1e-13 {
			return u, nil
		}
	}
	return u, nil
}

// flipTest is det(D_x F + 2I), which changes sign where a multiplier of the
// map f = x + F crosses -1.
func flipTest(F Field, u []float64) float64 {
	n := len(u) - 1
	J := jacobian(F, u)
	A := make([][]float64, n)
	for i := range A {
		A[i] = append([]float64{}, J[i][:n]...)
		A[i][i] += 2
	}
	return Det(A)
}

// Continue follows the branch of F(x, mu) = 0 through (x0, mu0) for the given
// number of steps of arclength ds. The first tangent points towards
// increasing mu when ds > 0. If isMap is true, F is f(x, mu) - x for a map f,
// and the flips of f are reported too. The events are located by bisection
// in the arclength to about 1e-10.
func Continue(F Field, x0 []float64, mu0, ds float64, steps int, isMap bool) ([]Point, []Event, error) {
	n := len(x0)
	u := append(append([]float64{}, x0...), mu0)
	u, err := correct(F, u, axis(n+1, n))
	if err != nil {
		return nil, nil, err
	}
	t, err := tangent(F, u, axis(n+1, n))
	if err != nil {
		return nil, nil, err
	}
	if ds < 0 {
		for k := range t {
			t[k] = -t[k]
		}
		ds = -ds
	}
	pts := []Point{{X: append([]float64{}, u[:n]...), Mu: u[n]}}
	var evs []Event
	// region continuation
	step := func(u, t []float64, s float64) ([]float64, []float64, error) {
		p := make([]float64, n+1)
		for k := range p {
			p[k] = u[k] + s*t[k]
		}
		v, err := correct(F, p, t)
		if err != nil {
			return nil, nil, err
		}
		w, err := tangent(F, v, t)
		return v, w, err
	}
	for i := 0; i < steps; i++ {
		v, w, err := step(u, t, ds)
		if err != nil {
			return pts, evs, err
		}
		// a fold: the mu-component of the tangent changes sign
		if t[n]*w[n] < 0 {
			e, err := locate(step, u, t, ds, func(_, w []float64) float64 { return w[n] })
			if err == nil {
				evs = append(evs, Event{"fold", e})
			}
		}
		// a flip: det(D_x f + I) changes sign
		if isMap && flipTest(F, u)*flipTest(F, v) < 0 {
			e, err := locate(step, u, t, ds, func(v, _ []float64) float64 { return flipTest(F, v) })
			if err == nil {
				evs = append(evs, Event{"flip", e})
			}
		}
		u, t = v, w
		pts = append(pts, Point{X: append([]float64{}, u[:n]...), Mu: u[n]})
	}
	// endregion continuation
	return pts, evs, nil
}

// locate bisects the arclength s in (0, ds) for a sign change of test.
func locate(step func(u, t []float64, s float64) ([]float64, []float64, error), u, t []float64, ds float64, test func(v, w []float64) float64) (Point, error) {
	lo, hi := 0.0, ds
	t0 := test(u, t)
	var v []float64
	for k := 0; k < 60 && hi-lo > 1e-12; k++ {
		m := (lo + hi) / 2
		vm, wm, err := step(u, t, m)
		if err != nil {
			return Point{}, err
		}
		v = vm
		if test(vm, wm)*t0 > 0 {
			lo = m
		} else {
			hi = m
		}
	}
	n := len(u) - 1
	return Point{X: append([]float64{}, v[:n]...), Mu: v[n]}, nil
}

func axis(n, k int) []float64 {
	e := make([]float64, n)
	e[k] = 1
	return e
}

// Normal moves the planar field V to coordinates u around its equilibrium p
// in which the linear part is u' = (-ω u2, ω u1). It returns ω and the field
// U in the coordinates u, with x = p + P u. The columns of P are w and v for
// the eigenvector v + i w of iω, scaled so that |v|^2 + |w|^2 = 2, so P is
// orthogonal when the Jacobian matrix J is already ω times a rotation by a
// right angle.
func Normal(V func(x, y float64) (float64, float64), p [2]float64) (float64, func(u1, u2 float64) (float64, float64), error) {
	const h = 1e-6
	var J [2][2]float64
	for k := 0; k < 2; k++ {
		dp, dm := p, p
		dp[k] += h
		dm[k] -= h
		fp0, fp1 := V(dp[0], dp[1])
		fm0, fm1 := V(dm[0], dm[1])
		J[0][k] = (fp0 - fm0) / (2 * h)
		J[1][k] = (fp1 - fm1) / (2 * h)
	}
	tr := J[0][0] + J[1][1]
	det := J[0][0]*J[1][1] - J[0][1]*J[1][0]
	if math.Abs(tr) > 1e-6 || det <= 0 {
		return 0, nil, ErrNotHopf
	}
	omega := math.Sqrt(det)
	// an eigenvector of iω is (J01, iω - J00); J01 != 0 since det > 0 = tr
	v := [2]float64{J[0][1], -J[0][0]}
	w := [2]float64{0, omega}
	sc := math.Sqrt(2 / (v[0]*v[0] + v[1]*v[1] + w[0]*w[0] + w[1]*w[1]))
	P := [2][2]float64{{sc * w[0], sc * v[0]}, {sc * w[1], sc * v[1]}}
	dP := P[0][0]*P[1][1] - P[0][1]*P[1][0]
	U := func(u1, u2 float64) (float64, float64) {
		a0, a1 := V(p[0]+P[0][0]*u1+P[0][1]*u2, p[1]+P[1][0]*u1+P[1][1]*u2)
		return (P[1][1]*a0 - P[0][1]*a1) / dP, (-P[1][0]*a0 + P[0][0]*a1) / dP
	}
	return omega, U, nil
}

// Lyapunov returns ω and the first Lyapunov coefficient a of the planar field
// V at the equilibrium p, where the Jacobian matrix has the eigenvalues ±iω.
// It moves to the coordinates of Normal, in which the field is
// u' = (-ω u2 + f, ω u1 + g), and applies the formula of
// @def:bif-lyapunov-coefficient to the derivatives of f and g, computed by
// central differences.
func Lyapunov(V func(x, y float64) (float64, float64), p [2]float64) (omega, a float64, err error) {
	omega, U, err := Normal(V, p)
	if err != nil {
		return 0, 0, err
	}
	// region lyapunov
	f := func(x, y float64) float64 { r, _ := U(x, y); return r + omega*y }
	g := func(x, y float64) float64 { _, r := U(x, y); return r - omega*x }
	a = Taylor(f, g).Coefficient(omega)
	// endregion lyapunov
	return omega, a, nil
}

// Return follows the field U of Normal from (r0, 0) once around the origin,
// by the Runge-Kutta method with the given number of steps per turn, and
// returns the radius r1 at which the orbit meets the positive u1-axis again.
// Near the origin r1 - r0 is about 2π a r0^3 / ω.
func Return(U func(u1, u2 float64) (float64, float64), omega, r0 float64, steps int) float64 {
	dt := 2 * math.Pi / omega / float64(steps)
	x, y := r0, 0.0
	for k := 0; k < 4*steps; k++ {
		k1x, k1y := U(x, y)
		k2x, k2y := U(x+dt/2*k1x, y+dt/2*k1y)
		k3x, k3y := U(x+dt/2*k2x, y+dt/2*k2y)
		k4x, k4y := U(x+dt*k3x, y+dt*k3y)
		nx := x + dt/6*(k1x+2*k2x+2*k3x+k4x)
		ny := y + dt/6*(k1y+2*k2y+2*k3y+k4y)
		if k > steps/2 && y < 0 && ny >= 0 && nx > 0 {
			// cubic Hermite in time would be better; linear is enough here
			s := -y / (ny - y)
			return x + s*(nx-x)
		}
		x, y = nx, ny
	}
	return math.NaN()
}

// Coeffs holds the second and third derivatives at 0 of the nonlinear terms f
// and g of u' = (-ω u2 + f, ω u1 + g).
type Coeffs struct {
	Fxx, Fxy, Fyy, Fxxx, Fxyy, Gxx, Gxy, Gyy, Gxxy, Gyyy float64
}

// Coefficient evaluates the formula for the first Lyapunov coefficient.
func (c Coeffs) Coefficient(omega float64) float64 {
	return (c.Fxxx+c.Fxyy+c.Gxxy+c.Gyyy)/16 +
		(c.Fxy*(c.Fxx+c.Fyy)-c.Gxy*(c.Gxx+c.Gyy)-c.Fxx*c.Gxx+c.Fyy*c.Gyy)/(16*omega)
}

// Taylor computes the derivatives in Coeffs by central differences at 0.
func Taylor(f, g func(x, y float64) float64) Coeffs {
	const h = 1e-3
	d2 := func(F func(x, y float64) float64, i, j int) float64 {
		e := func(a, b float64) float64 {
			x, y := 0.0, 0.0
			if i == 0 {
				x += a
			} else {
				y += a
			}
			if j == 0 {
				x += b
			} else {
				y += b
			}
			return F(x, y)
		}
		return (e(h, h) - e(h, -h) - e(-h, h) + e(-h, -h)) / (4 * h * h)
	}
	// third derivatives: d/dx of a second derivative, by central differences
	d3 := func(F func(x, y float64) float64, i, j, k int) float64 {
		sh := func(s float64) func(x, y float64) float64 {
			return func(x, y float64) float64 {
				if k == 0 {
					return F(x+s, y)
				}
				return F(x, y+s)
			}
		}
		return (d2(sh(h), i, j) - d2(sh(-h), i, j)) / (2 * h)
	}
	return Coeffs{
		Fxx: d2(f, 0, 0), Fxy: d2(f, 0, 1), Fyy: d2(f, 1, 1),
		Fxxx: d3(f, 0, 0, 0), Fxyy: d3(f, 1, 1, 0),
		Gxx: d2(g, 0, 0), Gxy: d2(g, 0, 1), Gyy: d2(g, 1, 1),
		Gxxy: d3(g, 0, 0, 1), Gyyy: d3(g, 1, 1, 1),
	}
}
