package simulate

import (
	"math"
	"math/big"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g", name, got, want)
	}
}

// The broom of 1 m and the pencil of 0.15 m, from 0.001 rad to 1 rad.
func TestBroom(t *testing.T) {
	for _, c := range []struct{ ell, lin, full float64 }{{1, 2.43, 2.434}, {0.15, 0.94, 0.943}} {
		lam := math.Sqrt(9.81 / c.ell)
		near(t, "linear time", math.Acosh(1000)/lam, c.lin, 0.005)
		f := func(x, u []float64) []float64 { return []float64{x[1], lam * lam * math.Sin(x[0])} }
		got := FirstCrossing(f, []float64{0.001, 0}, nil, 0, 1, 1e-4, 10)
		near(t, "pendulum time", got, c.full, 0.0005)
	}
	near(t, "lambda for 2 m", math.Sqrt(9.81/2), 2.21472, 5e-6)
	near(t, "time for 2 m", math.Acosh(1000)/math.Sqrt(9.81/2), 3.43199, 5e-6)
}

func TestSampleDoubleIntegrator(t *testing.T) {
	for _, h := range []float64{0.1, 0.5, 2} {
		Ad, Bd := Sample(Matrix{{0, 1}, {0, 0}}, Matrix{{0}, {1}}, h)
		want := Matrix{{1, h}, {0, 1}}
		for i := range want {
			for j := range want[i] {
				near(t, "A_d", Ad[i][j], want[i][j], 1e-13)
			}
		}
		near(t, "B_d[0]", Bd[0][0], h*h/2, 1e-13)
		near(t, "B_d[1]", Bd[1][0], h, 1e-13)
	}
}

func TestSamplePendulum(t *testing.T) {
	Ad, Bd := Sample(Matrix{{0, 1}, {-9.81, 0}}, Matrix{{0}, {1}}, 0.1)
	want := Matrix{{0.95135, 0.098373}, {-0.96504, 0.95135}}
	for i := range want {
		for j := range want[i] {
			near(t, "A_d", Ad[i][j], want[i][j], 5e-6)
		}
	}
	near(t, "B_d[0]", Bd[0][0], 0.0049593, 5e-8)
	near(t, "B_d[1]", Bd[1][0], 0.098373, 5e-7)
	near(t, "det A_d", Ad[0][0]*Ad[1][1]-Ad[0][1]*Ad[1][0], 1, 1e-13)
	Ad, Bd = Sample(Matrix{{-1}}, Matrix{{1}}, 0.3)
	near(t, "scalar A_d", Ad[0][0], math.Exp(-0.3), 1e-15)
	near(t, "scalar B_d", Bd[0][0], 1-math.Exp(-0.3), 1e-15)
}

func positive(d []*big.Rat) bool {
	for _, x := range d {
		if x.Sign() <= 0 {
			return false
		}
	}
	return true
}

// The example of Section 1.6: s^4 + 2 s^3 + 3 s^2 + 4 s + K is Hurwitz
// exactly for 0 < K < 2.
func TestRouthRange(t *testing.T) {
	for num := int64(-8); num <= 16; num++ {
		K := big.NewRat(num, 4)
		p := Poly{big.NewRat(1, 1), big.NewRat(2, 1), big.NewRat(3, 1), big.NewRat(4, 1), K}
		ok, _ := Hurwitz(p)
		want := num > 0 && num < 8
		if ok != want || positive(Minors(p)) != want {
			t.Errorf("K = %v: Routh %v, minors %v, want %v", K, ok, Minors(p), want)
		}
	}
	_, sec := Hurwitz(Ints(1, 2, 3, 4, 1))
	for i, w := range []int64{2, 1, 2, 1} {
		if sec[i].Cmp(big.NewRat(w, 1)) != 0 {
			t.Errorf("second coefficient %d = %v, want %d", i, sec[i], w)
		}
	}
	for i, w := range []int64{2, 2, 4, 4} { // Delta_k = 2, 2, 8 - 4K, K (8 - 4K)
		if d := Minors(Ints(1, 2, 3, 4, 1)); d[i].Cmp(big.NewRat(w, 1)) != 0 {
			t.Errorf("Delta_%d = %v at K = 1, want %d", i+1, d[i], w)
		}
	}
	ev := func(K float64, s complex128) complex128 { return s*s*s*s + 2*s*s*s + 3*s*s + 4*s + complex(K, 0) }
	if d := Minors(Ints(1, 2, 3, 4, 2)); d[2].Sign() != 0 {
		t.Errorf("Delta_3 at K = 2 is %v", d[2])
	}
	if a := cmplx.Abs(ev(2, complex(0, math.Sqrt2))); a > 1e-12 {
		t.Errorf("|p(i sqrt 2)| = %v", a)
	}
	for _, r := range []complex128{complex(-0.10176, 1.47110), complex(-0.30921, 0), complex(-1.48726, 0)} {
		if a := cmplx.Abs(ev(1, r)); a > 1e-4 {
			t.Errorf("|p(%v)| = %v for K = 1", r, a)
		}
	}
}

// The polynomials of the checks, the exercises and the examples.
func TestHurwitzCases(t *testing.T) {
	cases := []struct {
		p    Poly
		want bool
	}{
		{Ints(1, 3, 3, 1), true},
		{Ints(1, 3, 2), true},
		{Ints(1, 1, 1, 1), false},
		{Ints(1, 4, 5, 2), true},
		{Ints(1, 1, 1, 1, 1), false},
		{Ints(1, 1, 2, 8), false},
	}
	for _, c := range cases {
		if ok, _ := Hurwitz(c.p); ok != c.want || positive(Minors(c.p)) != c.want {
			t.Errorf("%v: Routh %v, minors %v", c.p, ok, Minors(c.p))
		}
	}
	d := Minors(Ints(1, 3, 3, 1))
	for i, w := range []int64{3, 8, 8} {
		if d[i].Cmp(big.NewRat(w, 1)) != 0 {
			t.Errorf("Delta_%d = %v, want %d", i+1, d[i], w)
		}
	}
	for K := int64(-2); K <= 8; K++ { // s^3 + 2 s^2 + 3 s + K: 0 < K < 6
		if ok, _ := Hurwitz(Ints(1, 2, 3, K)); ok != (K > 0 && K < 6) {
			t.Errorf("K = %d: %v", K, ok)
		}
	}
	for kI := int64(-2); kI <= 22; kI++ { // the motor with a lag: 0 < kI < 18
		p := Poly{big.NewRat(1, 10), big.NewRat(9, 10), big.NewRat(2, 1), big.NewRat(kI, 1)}
		if ok, _ := Hurwitz(p); ok != (kI > 0 && kI < 18) {
			t.Errorf("kappa_I = %d: %v", kI, ok)
		}
	}
}

// The endpoint derivative against a central difference quotient, for the
// pendulum with a control and for x' = -x + x u with its closed form.
func TestEndpointDerivative(t *testing.T) {
	pend := func(x, u []float64) []float64 { return []float64{x[1], -9.81*math.Sin(x[0]) + u[0]} }
	pjac := func(x, u []float64) ([][]float64, [][]float64) {
		return [][]float64{{0, 1}, {-9.81 * math.Cos(x[0]), 0}}, [][]float64{{0}, {1}}
	}
	lin := func(x, u []float64) []float64 { return []float64{-x[0] + x[0]*u[0]} }
	ljac := func(x, u []float64) ([][]float64, [][]float64) {
		return [][]float64{{-1 + u[0]}}, [][]float64{{x[0]}}
	}
	const N, h, sub, eps = 20, 0.05, 20, 1e-5
	us, vs := make([][]float64, N), make([][]float64, N)
	for k := 0; k < N; k++ {
		us[k] = []float64{math.Sin(float64(k))}
		vs[k] = []float64{math.Cos(3 * float64(k))}
	}
	for _, c := range []struct {
		f      Field
		jac    Jacobians
		x0, et []float64
	}{{pend, pjac, []float64{1, 0}, []float64{0.3, -0.2}}, {lin, ljac, []float64{1}, []float64{0.7}}} {
		D := EndpointDerivative(c.f, c.jac, c.x0, us, c.et, vs, h, sub)
		shift := func(s float64) []float64 {
			x := axpy(c.x0, s, c.et)
			w := make([][]float64, N)
			for k := range w {
				w[k] = axpy(us[k], s, vs[k])
			}
			return Endpoint(c.f, x, w, h, sub)
		}
		plus, minus := shift(eps), shift(-eps)
		for i := range D {
			near(t, "D E_T", D[i], (plus[i]-minus[i])/(2*eps), 1e-7)
		}
	}
	// x' = -x + x u has E_T(xi, u) = xi exp(-T + integral of u), so at
	// (1, 0) the derivative is e^{-T} (eta + integral of v).
	zero := make([][]float64, N)
	sum := 0.0
	for k := range zero {
		zero[k] = []float64{0}
		sum += h * vs[k][0]
	}
	D := EndpointDerivative(lin, ljac, []float64{1}, zero, []float64{0.7}, vs, h, sub)
	near(t, "closed form", D[0], math.Exp(-N*h)*(0.7+sum), 1e-12)
}
