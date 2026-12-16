// Package multistep has the programs of Chapter 11 of C1: linear multistep methods for y' = f(t, y). A method is
// given by its coefficients alpha_j and beta_j as exact rationals. The package builds the Adams-Bashforth,
// Adams-Moulton and backward differentiation formulas from interpolating polynomials, computes the constants C_q
// and the order in exact arithmetic, tests the root condition, and runs any method, explicit or implicit, and the
// Adams predictor-corrector pairs in PECE mode with Milne's estimate of the error. Chapter 12 imports it.
package multistep

import (
	"math"
	"math/big"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/C1/ode"
)

// Method is the linear multistep method sum_{j=0}^k alpha_j y_{n+j} = h sum_{j=0}^k beta_j f_{n+j}, with
// alpha_k = 1. Alpha and Beta have length k + 1.
type Method struct {
	Name        string
	Alpha, Beta []*big.Rat
}

// K returns the number of steps k.
func (m Method) K() int { return len(m.Alpha) - 1 }

// Explicit reports whether beta_k = 0.
func (m Method) Explicit() bool { return m.Beta[m.K()].Sign() == 0 }

// New returns the method with the coefficients given as strings such as "-1/2"; it divides them by alpha_k.
func New(name string, alpha, beta []string) Method {
	m := Method{Name: name}
	for i := range alpha {
		a, _ := new(big.Rat).SetString(alpha[i])
		b, _ := new(big.Rat).SetString(beta[i])
		m.Alpha = append(m.Alpha, a)
		m.Beta = append(m.Beta, b)
	}
	return normalize(m)
}

func normalize(m Method) Method {
	ak := new(big.Rat).Set(m.Alpha[m.K()])
	for j := range m.Alpha {
		m.Alpha[j].Quo(m.Alpha[j], ak)
		m.Beta[j].Quo(m.Beta[j], ak)
	}
	return m
}

func floats(r []*big.Rat) []float64 {
	x := make([]float64, len(r))
	for i, v := range r {
		x[i], _ = v.Float64()
	}
	return x
}

// Coefficients returns alpha and beta as floats.
func (m Method) Coefficients() (alpha, beta []float64) { return floats(m.Alpha), floats(m.Beta) }

// rat returns the rational p/q.
func rat(p, q int64) *big.Rat { return big.NewRat(p, q) }

// lagrange returns the coefficients, from the constant term up, of the Lagrange basis polynomial of node j for
// the given nodes.
func lagrange(nodes []int, j int) []*big.Rat {
	p := []*big.Rat{rat(1, 1)}
	for _, m := range nodes {
		if m == j {
			continue
		}
		d := rat(1, int64(j-m)) // multiply by (s - m) / (j - m)
		q := make([]*big.Rat, len(p)+1)
		for i := range q {
			q[i] = new(big.Rat)
		}
		for i, c := range p {
			t := new(big.Rat).Mul(c, d)
			q[i+1].Add(q[i+1], t)
			q[i].Sub(q[i], t.Mul(t, rat(int64(m), 1)))
		}
		p = q
	}
	return p
}

// integral returns the integral of the polynomial p over [a, b].
func integral(p []*big.Rat, a, b int) *big.Rat {
	s := new(big.Rat)
	for i, c := range p {
		pa := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(a)), big.NewInt(int64(i+1)), nil))
		pb := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(b)), big.NewInt(int64(i+1)), nil))
		t := new(big.Rat).Sub(pb, pa)
		t.Mul(t, c)
		s.Add(s, t.Quo(t, rat(int64(i+1), 1)))
	}
	return s
}

// derivative returns p'(x) for an integer x.
func derivative(p []*big.Rat, x int) *big.Rat {
	s := new(big.Rat)
	for i := 1; i < len(p); i++ {
		xi := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(x)), big.NewInt(int64(i-1)), nil))
		t := new(big.Rat).Mul(p[i], xi)
		s.Add(s, t.Mul(t, rat(int64(i), 1)))
	}
	return s
}

// adams returns y_{n+k} - y_{n+k-1} = h sum beta_j f_{n+j}, where beta_j integrates the Lagrange basis
// polynomial of node j over [k - 1, k].
func adams(name string, k int, nodes []int) Method {
	m := Method{Name: name}
	for j := 0; j <= k; j++ {
		m.Alpha = append(m.Alpha, new(big.Rat))
		m.Beta = append(m.Beta, new(big.Rat))
	}
	m.Alpha[k].SetInt64(1)
	m.Alpha[k-1].SetInt64(-1)
	for _, j := range nodes {
		m.Beta[j] = integral(lagrange(nodes, j), k-1, k)
	}
	return m
}

// AdamsBashforth returns the explicit Adams method of order p, with p steps.
func AdamsBashforth(p int) Method {
	// region adams-bashforth
	nodes := make([]int, p) // f is interpolated at t_n, ..., t_{n+p-1}
	for j := range nodes {
		nodes[j] = j
	}
	return adams("AB"+itoa(p), p, nodes) // and the interpolant is integrated over [t_{n+p-1}, t_{n+p}]
	// endregion
}

// AdamsMoulton returns the implicit Adams method of order p, with p - 1 steps (one step for p = 1, the implicit
// Euler method).
func AdamsMoulton(p int) Method {
	// region adams-moulton
	k := max(p-1, 1)
	nodes := make([]int, p) // f is interpolated at the p points t_{n+k-p+1}, ..., t_{n+k}, the new one included
	for j := range nodes {
		nodes[j] = k - p + 1 + j
	}
	return adams("AM"+itoa(p), k, nodes)
	// endregion
}

// BDF returns the backward differentiation formula with k steps: the derivative at t_{n+k} of the polynomial
// through y_n, ..., y_{n+k} equals f_{n+k}.
func BDF(k int) Method {
	// region bdf
	nodes := make([]int, k+1)
	for j := range nodes {
		nodes[j] = j
	}
	m := Method{Name: "BDF" + itoa(k)}
	for j := 0; j <= k; j++ {
		m.Alpha = append(m.Alpha, derivative(lagrange(nodes, j), k)) // l_j'(k)
		m.Beta = append(m.Beta, new(big.Rat))
	}
	m.Beta[k].SetInt64(1)
	return normalize(m)
	// endregion
}

func itoa(n int) string { return big.NewInt(int64(n)).String() }

// Constants returns C_0, ..., C_qmax of the linear operator L[y, h](t) = sum_q C_q h^q y^(q)(t), with
// C_0 = sum alpha_j and C_q = sum_j (j^q / q! alpha_j - j^(q-1) / (q-1)! beta_j).
func Constants(m Method, qmax int) []*big.Rat {
	// region order-constants
	C := make([]*big.Rat, qmax+1)
	C[0] = new(big.Rat)
	for _, a := range m.Alpha {
		C[0].Add(C[0], a)
	}
	for q := 1; q <= qmax; q++ {
		C[q] = new(big.Rat)
		for j := 0; j <= m.K(); j++ {
			jq := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(q)), nil))
			jq1 := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(q-1)), nil))
			fq := new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(q)))            // q!
			fq1 := new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(q-1)))         // (q-1)!, and 0! = 1
			t := new(big.Rat).Mul(jq.Quo(jq, fq), m.Alpha[j])                        // j^q / q! alpha_j
			C[q].Add(C[q], t.Sub(t, new(big.Rat).Mul(jq1.Quo(jq1, fq1), m.Beta[j]))) // - j^(q-1) / (q-1)! beta_j
		}
	}
	return C
	// endregion
}

// Order returns the order p of m (the largest p with C_0 = ... = C_p = 0, at most 30) and C_{p+1}. A method
// with C_0 != 0 has order -1.
func Order(m Method) (int, *big.Rat) {
	C := Constants(m, 31)
	for q, c := range C {
		if c.Sign() != 0 {
			return q - 1, c
		}
	}
	return 30, C[31]
}

// Sigma1 returns sigma(1) = sum beta_j.
func Sigma1(m Method) *big.Rat {
	s := new(big.Rat)
	for _, b := range m.Beta {
		s.Add(s, b)
	}
	return s
}

// ErrorConstant returns C_{p+1} / sigma(1).
func ErrorConstant(m Method) *big.Rat {
	_, c := Order(m)
	return new(big.Rat).Quo(c, Sigma1(m))
}

// Roots returns the k roots of rho(zeta) = sum alpha_j zeta^j. The zero roots are split off exactly, and the
// others are found by the Weierstrass (Durand-Kerner) iteration. A multiple root comes out as a cluster of
// roots about sqrt(eps) apart.
func Roots(m Method) []complex128 {
	a := floats(m.Alpha)
	var r []complex128
	for len(a) > 1 && a[0] == 0 {
		r = append(r, 0)
		a = a[1:]
	}
	n := len(a) - 1
	z := make([]complex128, n)
	for i := range z {
		z[i] = cmplx.Pow(complex(0.4, 0.9), complex(float64(i), 0)) // distinct starting points
	}
	p := func(x complex128) complex128 {
		s := complex(0, 0)
		for j := n; j >= 0; j-- {
			s = s*x + complex(a[j], 0)
		}
		return s / complex(a[n], 0)
	}
	for it := 0; it < 2000; it++ {
		d := 0.0
		for i := range z {
			q := complex(1, 0)
			for j := range z {
				if j != i {
					q *= z[i] - z[j]
				}
			}
			pz := p(z[i])
			if pz == 0 || q == 0 {
				continue // z_i is a root, or meets another iterate
			}
			w := pz / q
			z[i] -= w
			d = math.Max(d, cmplx.Abs(w))
		}
		if d < 1e-15 {
			break
		}
	}
	return append(r, z...)
}

// RootCondition reports whether all roots of rho satisfy |zeta| <= 1 and the roots with |zeta| = 1 are simple.
// A root counts as on the circle when ||zeta| - 1| <= 1e-6, and two roots count as equal when they are closer
// than 1e-6.
func RootCondition(m Method) bool {
	// region root-condition
	z := Roots(m)
	for i, zi := range z {
		r := cmplx.Abs(zi)
		if r > 1+1e-6 {
			return false // a root outside the unit circle
		}
		if r < 1-1e-6 {
			continue
		}
		for j, zj := range z {
			if j != i && cmplx.Abs(zi-zj) < 1e-6 {
				return false // a multiple root on the circle
			}
		}
	}
	return true
	// endregion
}

// Start returns the starting values y_0, ..., y_{k-1} at t0, t0 + h, ..., computed by the classical
// Runge-Kutta method with the step h.
func Start(f ode.F, t0 float64, y0 []float64, h float64, k int) [][]float64 {
	return ode.Solve(ode.RK4, f, t0, y0, h, k-1)
}

// Run continues the starting values start = y_0, ..., y_{k-1} at t0, t0 + h, ... with the method m up to y_n,
// and returns y_0, ..., y_n. For an implicit method it solves for y_{n+k} by Newton's method with the Jacobian
// jac, or by fixed point iteration when jac is nil.
func Run(m Method, f ode.F, jac ode.Jac, t0 float64, start [][]float64, h float64, n int) [][]float64 {
	a, b := m.Coefficients()
	k := m.K()
	ys := append([][]float64(nil), start...)
	var fs [][]float64
	for i, y := range ys {
		fs = append(fs, f(t0+float64(i)*h, y))
	}
	for len(ys) <= n {
		s := len(ys) - k // the index n of the step from y_n, ..., y_{n+k-1} to y_{n+k}
		t := t0 + float64(s+k)*h
		// region lmm-step
		g := make([]float64, len(start[0])) // the known part sum_{j<k} (h beta_j f_{n+j} - alpha_j y_{n+j})
		for j := 0; j < k; j++ {
			for i := range g {
				g[i] += h*b[j]*fs[s+j][i] - a[j]*ys[s+j][i]
			}
		}
		y := g
		if b[k] != 0 {
			y = implicit(f, jac, t, g, h*b[k], ys[s+k-1]) // y = g + h beta_k f(t_{n+k}, y)
		}
		// endregion
		ys = append(ys, y)
		fs = append(fs, f(t, y))
	}
	return ys
}

// implicit solves z = g + c f(t, z) from z = z0, by Newton's method when jac is not nil and by fixed point
// iteration otherwise. It stops when the correction has max norm at most 1e-14 (1 + |z|), or after 50 iterations.
func implicit(f ode.F, jac ode.Jac, t float64, g []float64, c float64, z0 []float64) []float64 {
	n := len(g)
	z := append([]float64(nil), z0...)
	for it := 0; it < 50; it++ {
		fz := f(t, z)
		d := make([]float64, n)
		for i := range d {
			d[i] = g[i] + c*fz[i] - z[i] // the residual
		}
		if jac != nil {
			J := jac(t, z)
			M := make([][]float64, n) // M = I - c J
			for i := range M {
				M[i] = make([]float64, n)
				for j := range M[i] {
					M[i][j] = -c * J[i][j]
				}
				M[i][i]++
			}
			d = gauss(M, d)
		}
		for i := range z {
			z[i] += d[i]
		}
		if ode.Norm(d) <= 1e-14*(1+ode.Norm(z)) {
			break
		}
	}
	return z
}

// gauss returns the solution of Mx = b by Gaussian elimination with partial pivoting; M and b are changed.
func gauss(M [][]float64, b []float64) []float64 {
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

// PECE runs the Adams pair of order p in PECE mode: predict with AB_p, evaluate, correct once with AM_p, and
// evaluate. It needs p starting values and makes two evaluations of f per step. It returns y_0, ..., y_n and, for
// each step, Milne's estimate C / (C* - C) |y^C - y^P| of the local error of the corrector, where C* and C are the
// error constants of AB_p and AM_p.
func PECE(p int, f ode.F, t0 float64, start [][]float64, h float64, n int) ([][]float64, []float64) {
	_, bp := AdamsBashforth(p).Coefficients()
	_, bc := AdamsMoulton(p).Coefficients()
	cs, cc := ErrorConstant(AdamsBashforth(p)), ErrorConstant(AdamsMoulton(p))
	w, _ := new(big.Rat).Quo(cc, new(big.Rat).Sub(cs, cc)).Float64()
	kc := len(bc) - 1 // steps of the corrector
	ys := append([][]float64(nil), start...)
	var fs [][]float64
	for i, y := range ys {
		fs = append(fs, f(t0+float64(i)*h, y))
	}
	var est []float64
	for len(ys) <= n {
		m := len(ys) // the new index
		t := t0 + float64(m)*h
		// region pece
		yp := append([]float64(nil), ys[m-1]...) // P: y^P = y_{m-1} + h sum beta*_j f_{m-p+j}
		for j := 0; j < p; j++ {
			for i := range yp {
				yp[i] += h * bp[j] * fs[m-p+j][i]
			}
		}
		fp := f(t, yp)                           // E
		yc := append([]float64(nil), ys[m-1]...) // C: y^C = y_{m-1} + h (sum beta_j f_{m-kc+j} + beta_kc f^P)
		for j := 0; j < kc; j++ {
			for i := range yc {
				yc[i] += h * bc[j] * fs[m-kc+j][i]
			}
		}
		for i := range yc {
			yc[i] += h * bc[kc] * fp[i]
		}
		ys = append(ys, yc)
		fs = append(fs, f(t, yc)) // E
		// endregion
		est = append(est, math.Abs(w)*ode.Diff(yc, yp))
	}
	return ys, est
}
