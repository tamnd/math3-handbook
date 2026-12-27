package hypergeometric

import (
	"math"
	"math/big"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N23/gammafn"
)

func near(t *testing.T, name string, got, want complex128, tol float64) {
	t.Helper()
	if e := cmplx.Abs(got-want) / cmplx.Abs(want); !(e <= tol) {
		t.Errorf("%s: got %v, want %v, relative error %.2g", name, got, want, e)
	}
}

// Gauss's theorem at three triples. The series at 1 converges slowly, so the
// test uses the step from c to c + 1 of the proof 30 times first.
func TestGauss(t *testing.T) {
	for _, p := range [][3]complex128{{0.5, 0.5, 1.5}, {0.3 + 0.2i, -0.7, 2.25}, {-0.5, -0.5, 1.2}} {
		a, b, c := p[0], p[1], p[2]
		want := cmplx.Exp(gammafn.LogGamma(c) + gammafn.LogGamma(c-a-b) - gammafn.LogGamma(c-a) - gammafn.LogGamma(c-b))
		got := complex(1, 0)
		for n := 0; n < 30; n++ {
			k := complex(float64(n), 0)
			got *= (c - a + k) * (c - b + k) / ((c + k) * (c - a - b + k))
		}
		got *= Series(a, b, c+30, 1)
		near(t, "Gauss", got, want, 1e-13)
	}
}

func TestPendulum(t *testing.T) {
	// region pendulum
	ratio, _ := F(0.5, 0.5, 1, 0.5) // k^2 = 1/2
	// endregion
	near(t, "T/T0", ratio, 1.1803405990160962, 1e-15)
	near(t, "pi/3", Series(0.5, 0.5, 1.5, 0.25), math.Pi/3, 1e-15)
	near(t, "ln 10/9", first(F(1, 1, 2, -9)), complex(math.Log(10)/9, 0), 1e-14)
}

func first(w complex128, _ string) complex128 { return w }

// All six arguments, and the Taylor series near exp(i pi/3).
func TestArguments(t *testing.T) {
	a, b, c := complex128(0.5), complex128(1.0/3), complex128(1.25)
	seen := map[string]bool{}
	for r := 0.1; r < 4; r += 0.13 {
		for j := 1; j < 48; j++ {
			z := cmplx.Rect(r, 2*math.Pi*float64(j)/48)
			w, name := F(a, b, c, z)
			seen[name] = true
			// Euler's integral by the trapezoidal rule.
			near(t, name, w, euler(a, b, c, z), 2e-11)
		}
	}
	if len(seen) != 7 {
		t.Errorf("methods used: %v", seen)
	}
}

func euler(a, b, c, z complex128) complex128 {
	const h = 1.0 / 128
	var sum complex128
	for i := -800; i <= 800; i++ {
		x := h * float64(i)
		s := math.Pi / 2 * math.Sinh(x)
		// t = 1/(1 + e^(-2s)), 1 - t = 1/(1 + e^(2s)).
		lt, lu := -math.Log1p(math.Exp(-2*s)), -math.Log1p(math.Exp(2*s))
		if math.IsInf(lt, 0) || math.IsInf(lu, 0) {
			continue
		}
		v := cmplx.Exp(b*complex(lt, 0) + (c-b)*complex(lu, 0))
		v *= cmplx.Pow(1-z*complex(math.Exp(lt), 0), -a)
		sum += v * complex(math.Pi*math.Cosh(x), 0)
	}
	return sum * h * recip(b) * recip(c-b) / recip(c)
}

// The table of the pitfall: c - a - b near 0.
func TestCancellation(t *testing.T) {
	for _, p := range []struct{ eps, lo, hi float64 }{
		{1e-4, 0, 1e-11}, {1e-8, 1e-10, 1e-6}, {1e-12, 1e-6, 1e-3},
	} {
		c := complex(1+p.eps, 0)
		got, want := ConnectOne(0.5, 0.5, c, 0.9), Series(0.5, 0.5, c, 0.9)
		e := cmplx.Abs(got-want) / cmplx.Abs(want)
		t.Logf("eps %g: connection %.15g, series %.15g, error %.2g", p.eps, real(got), real(want), e)
		if e < p.lo || e > p.hi {
			t.Errorf("eps %g: error %.2g", p.eps, e)
		}
	}
}

func TestCircle(t *testing.T) {
	for _, d := range []float64{15, 60, 90, 120, 180} {
		z := cmplx.Rect(1, d*math.Pi/180)
		w, name := F(0.5, 1.0/3, 1.25, z)
		t.Logf("%3.0f degrees: %.10f  %s", d, w, name)
		near(t, "circle", w, euler(0.5, 1.0/3, 1.25, z), 1e-12)
	}
}

func TestConfluent(t *testing.T) {
	near(t, "U(1,1,10)", U(1, 1, 10), 0.09156333393978808, 1e-13)
	near(t, "M(1/2,1,10)", M(0.5, 1, 10), 4042.7554308904003, 1e-13)
	near(t, "erf", M(0.5, 1.5, -4)*complex(4/math.Sqrt(math.Pi), 0), complex(math.Erf(2), 0), 1e-13)
	// U z^a tends to 1.
	near(t, "U large", U(0.7+0.2i, 1.4, 3000), cmplx.Pow(3000, -0.7-0.2i)*(1-(0.7+0.2i)*(0.3+0.2i)/3000), 1e-6)
	for _, nu := range []float64{0, 1, 2} {
		x := 3.7
		w := cmplx.Exp(complex(0, -x)) * M(complex(nu+0.5, 0), complex(2*nu+1, 0), complex(0, 2*x))
		w *= complex(math.Pow(x/2, nu)/math.Gamma(nu+1), 0)
		near(t, "J", w, complex(math.Jn(int(nu), x), 0), 1e-12)
	}
}

func rats(v ...int64) []*big.Rat {
	r := make([]*big.Rat, len(v)/2)
	for i := range r {
		r[i] = big.NewRat(v[2*i], v[2*i+1])
	}
	return r
}

func TestSums(t *testing.T) {
	r := func(p, q int64) *big.Rat { return big.NewRat(p, q) }
	add := func(x ...*big.Rat) *big.Rat {
		s := new(big.Rat)
		for _, y := range x {
			s.Add(s, y)
		}
		return s
	}
	neg := func(x *big.Rat) *big.Rat { return new(big.Rat).Neg(x) }
	a, b, c := r(2, 3), r(-5, 4), r(7, 5)
	for n := 0; n <= 12; n++ {
		m := r(int64(-n), 1)
		vander := new(big.Rat).Quo(Poch(add(c, neg(b)), n), Poch(c, n))
		if Sum([]*big.Rat{m, b}, []*big.Rat{c}, n).Cmp(vander) != 0 {
			t.Errorf("Vandermonde, n = %d", n)
		}
		d := add(r(1, 1), a, b, neg(c), m)
		num := new(big.Rat).Mul(Poch(add(c, neg(a)), n), Poch(add(c, neg(b)), n))
		den := new(big.Rat).Mul(Poch(c, n), Poch(add(c, neg(a), neg(b)), n))
		if Sum([]*big.Rat{m, a, b}, []*big.Rat{c, d}, n).Cmp(num.Quo(num, den)) != 0 {
			t.Errorf("Saalschutz, n = %d", n)
		}
	}
	if got := Sum(rats(-2, 1, 1, 1, 1, 1), rats(3, 1, -2, 1), 2); got.Cmp(r(3, 2)) != 0 {
		t.Errorf("example: %v", got)
	}
}

// The sum of (-1)^k T(k) of the exercise on cubes, for a, b, c <= 6.
func TestCubes(t *testing.T) {
	f := func(n int64) *big.Int { return new(big.Int).MulRange(1, n) }
	mul := func(x ...*big.Int) *big.Int {
		p := big.NewInt(1)
		for _, y := range x {
			p.Mul(p, y)
		}
		return p
	}
	for a := int64(0); a <= 6; a++ {
		for b := int64(0); b <= 6; b++ {
			for c := int64(0); c <= 6; c++ {
				m := min(a, b, c)
				sum := new(big.Rat)
				for k := -m; k <= m; k++ {
					s := big.NewInt(1 - 2*((k%2+2)%2))
					sum.Add(sum, new(big.Rat).SetFrac(s, mul(f(a+k), f(a-k), f(b+k), f(b-k), f(c+k), f(c-k))))
				}
				want := new(big.Rat).SetFrac(f(a+b+c), mul(f(a), f(b), f(c), f(a+b), f(b+c), f(c+a)))
				if sum.Cmp(want) != 0 {
					t.Fatalf("cubes: %d %d %d", a, b, c)
				}
			}
		}
	}
}

// The recurrence of Apery's numbers and its certificate.
func TestApery(t *testing.T) {
	z := func(n int64) *big.Int { return big.NewInt(n) }
	b := func(n, k int64) *big.Int { // B(n, k)
		x := new(big.Int).Mul(z(4*(2*n+1)*(k*(2*k+1)-(2*n+1)*(2*n+1))), AperyTerm(n, k))
		return x
	}
	for n := int64(1); n <= 30; n++ {
		p := 34*n*n*n + 51*n*n + 27*n + 5
		for k := int64(0); k <= n+1; k++ {
			l := new(big.Int).Mul(z((n+1)*(n+1)*(n+1)), AperyTerm(n+1, k))
			l.Sub(l, new(big.Int).Mul(z(p), AperyTerm(n, k)))
			l.Add(l, new(big.Int).Mul(z(n*n*n), AperyTerm(n-1, k)))
			if l.Cmp(new(big.Int).Sub(b(n, k), b(n, k-1))) != 0 {
				t.Fatalf("certificate: n = %d, k = %d", n, k)
			}
		}
	}
	for i, want := range []int64{1, 5, 73, 1445, 33001} {
		if Apery(i).Cmp(z(want)) != 0 {
			t.Errorf("Apery(%d)", i)
		}
	}
}
