package equations

import (
	"fmt"
	"math"
	"math/big"
	"slices"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T8/logarithms"
)

// begins checks that both ends of an interval begin with the printed digits.
func begins(t *testing.T, name string, x Iv, text string) {
	t.Helper()
	den := new(big.Float).SetInt(new(big.Int).Lsh(big.NewInt(1), logarithms.Prec))
	for _, e := range []*big.Int{x.Lo, x.Hi} {
		f := new(big.Float).SetPrec(500).SetInt(e)
		if s := f.Quo(f, den).Text('f', 40); !strings.HasPrefix(s, text) {
			t.Errorf("%s: want %s, got %s", name, text, s)
		}
	}
}

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if g, w := fmt.Sprint(got), fmt.Sprint(want); g != w {
		t.Errorf("%s = %s, want %s", name, g, w)
	}
}

// The three cubic equations of the chapter have 9, 2 and 1 small solutions.
func TestSearch(t *testing.T) {
	want := [][2]int64{{-9, 5}, {-1, -1}, {-1, 1}, {-1, 2}, {0, -1}, {1, 0}, {2, -1}, {4, -9}, {5, 4}}
	same(t, "the curve of Section 10.1", Search(1, 1, -2, -1, 400), want)
	same(t, "x^3 - 2y^3 = 1", Search(1, 0, 0, -2, 400), [][2]int64{{-1, -1}, {1, 0}})
	same(t, "s^3 - 9st^2 - 2t^3 = 1", Search(1, 0, -9, -2, 400), [][2]int64{{1, 0}})
}

// The field of Section 10.3: the ring of integers and the ten units.
func TestField(t *testing.T) {
	for a := int64(0); a < 2; a++ {
		for b := int64(0); b < 2; b++ {
			for c := int64(0); c < 2; c++ {
				tr, e2, n := Elem{a, b, c}.Char()
				if whole := tr%2 == 0 && e2%4 == 0 && n%8 == 0; whole != (a+b+c == 0) {
					t.Errorf("(%d + %dt + %dt^2)/2 is an algebraic integer", a, b, c)
				}
			}
		}
	}
	for _, u := range []Elem{E1, E2} {
		if _, _, n := u.Char(); n != 1 || u.Mul(u.Pow(-1)) != (Elem{1, 0, 0}) {
			t.Errorf("%v is not a unit of norm 1", u)
		}
	}
	var want []Elem
	for _, u := range []Elem{{1, 0, 0}, E1, E1.Pow(-1), E2, E2.Pow(-1)} {
		want = append(want, u, Elem{-u[0], -u[1], -u[2]})
	}
	got := SmallUnits(45)
	cmp := func(x, y Elem) int { return slices.Compare(x[:], y[:]) }
	slices.SortFunc(want, cmp)
	slices.SortFunc(got, cmp)
	same(t, "the units with |Log|^2 <= 45", got, want)
}

// All numbers of Section 10.3.
func TestSolve(t *testing.T) {
	d := Solve()
	begins(t, "theta_1", d.Theta[0], "-2.88202054485706")
	begins(t, "theta_2", d.Theta[1], "-0.22346207166923")
	begins(t, "theta_3", d.Theta[2], "3.10548261652630")
	begins(t, "the regulator", d.Reg, "20.3128560863137")
	v := func(p int, x ...Iv) string {
		s := ""
		for _, y := range x {
			s += fmt.Sprintf("%.*f ", p, y.Float())
		}
		return s
	}
	same(t, "v_1", v(5, d.V1[:]...), "3.90915 0.14925 -4.05840 ")
	same(t, "v_2", v(5, d.V2[:]...), "3.30101 -5.07021 1.76919 ")
	same(t, "gap, K_0", v(5, d.Gap, d.K0), "2.65856 1.35790 ")
	same(t, "h(theta)", v(6, d.Height), "0.730554 ")
	same(t, "mu", v(6, d.MuA, d.MuB), "0.249606 0.199794 ")
	same(t, "A", v(4, d.A1, d.A2, d.A3), "16.2336 20.2808 25.8511 ")
	same(t, "C", fmt.Sprintf("%.5e", d.C.Float()), "1.22479e+17")
	n1, n2 := 0.0, 0.0
	for i := range 3 {
		n1 += d.V1[i].Float() * d.V1[i].Float()
		n2 += d.V2[i].Float() * d.V2[i].Float()
	}
	same(t, "squares", fmt.Sprintf("%.3f %.3f %.2f", n1, n2, (math.Sqrt(n1)+math.Sqrt(n2))/2), "31.774 39.734 5.97")

	if len(d.Rounds) != 2 {
		t.Fatalf("%d rounds", len(d.Rounds))
	}
	bounds := func(r []Step, name string) (m int64) {
		for _, s := range r {
			if s.Var == name {
				m = max(m, s.Bound)
			}
		}
		return m
	}
	qmin, qmax, emin, emax := math.Inf(1), 0.0, 1.0, 0.0
	for _, s := range d.Rounds[0] {
		q, _ := new(big.Float).SetInt(s.Q).Float64()
		qmin, qmax = min(qmin, q), max(qmax, q)
		emin, emax = min(emin, s.Eps.Float()), max(emax, s.Eps.Float())
	}
	if qmin < 1.4e19 || qmin > 1.5e19 || qmax > 2.6e20 || qmax < 2.5e20 || emin < 0.083 || emin > 0.084 || emax > 0.363 || emax < 0.362 {
		t.Errorf("first round: q from %.3g to %.3g, eps from %.4f to %.4f", qmin, qmax, emin, emax)
	}
	same(t, "bounds of round 1", []int64{bounds(d.Rounds[0], "a"), bounds(d.Rounds[0], "b")}, []int64{12, 9})
	var q []string
	for _, s := range d.Rounds[1] {
		q = append(q, s.Q.String())
	}
	same(t, "q of round 2", q, []string{"434", "267", "144", "749", "118", "499"})
	same(t, "bounds of round 2", []int64{d.BoundA, d.BoundB}, []int64{2, 1})
	same(t, "numbers in the box", d.Tested, 30)
	same(t, "numbers without t^2", d.WithoutThetaSqr, []Elem{{1, 0, 0}, {-1, 0, 0}})
	same(t, "solutions", d.Solutions, [][2]int64{{1, 0}})
}

// The approximants of Section 10.4 and their two bounds.
func TestPade(t *testing.T) {
	want := [][2]int64{{4, 5}, {1008, 1270}, {382520, 481945}, {483870160, 609638200}}
	s := math.Sqrt(1 - 3.0/128)
	k0 := 4 * math.Pow(s, -2.0/3) * (1 + s)
	l0 := 4.0 / 3 * math.Cbrt(2) * 3 / 128 * math.Pow(1-3.0/128, -2.0/3)
	e := 9 * math.Sqrt(3) / (128 * (1 + s) * (1 + s))
	kappa := 1 + math.Log(877)/math.Log(1/e)
	c := 1 / (2 * k0 * 877 * 877 * math.Pow(2*l0, kappa-1))
	same(t, "constants", fmt.Sprintf("%.4f %.4f %.7f %.5f %.3e %.3f", k0, l0, e, kappa, c, 877*math.Pow(2*l0, kappa-1)),
		"8.0160 0.0400 0.0308083 2.94729 1.109e-05 6.412")
	if q := 128 * math.Sqrt(3) * (1 + s) * (1 + s); q >= 877 || kappa >= 2.95 || c <= 1e-5 {
		t.Errorf("Q = %v", q)
	}
	var a0, b0 *big.Int
	for r := range 25 {
		a, b := Approximant(r)
		if r < len(want) {
			same(t, "pair", []*big.Int{a, b}, want[r])
		}
		if r > 0 && new(big.Int).Mul(a0, b).Cmp(new(big.Int).Mul(a, b0)) == 0 {
			t.Errorf("the fractions %d and %d agree", r-1, r)
		}
		a0, b0 = a, b
		// a*2^(1/3) - b = (2a^3 - b^3)/(a^2 2^(2/3) + ab 2^(1/3) + b^2), and a, b > 0.
		cube := func(x *big.Int) *big.Int { return new(big.Int).Exp(x, big.NewInt(3), nil) }
		n, _ := new(big.Float).SetInt(new(big.Int).Sub(new(big.Int).Lsh(cube(a), 1), cube(b))).Float64()
		fa, _ := new(big.Float).SetInt(a).Float64()
		if up := k0 * math.Pow(877, float64(r)); fa > up*(1+1e-12) {
			t.Errorf("a_%d = %g is above %g", r, fa, up)
		}
		if err := n / (3 * fa * fa * math.Cbrt(4)); err <= 0 || err > l0*math.Pow(e, float64(r))*1.02 {
			t.Errorf("the error %d is %g", r, err)
		}
	}
}

func TestConvergents(t *testing.T) {
	p, q := CubeRootConvergents(99)
	same(t, "the number of convergents", len(p), 181)
	var ones []string
	for i := range p {
		v := new(big.Int).Exp(p[i], big.NewInt(3), nil)
		v.Sub(v, new(big.Int).Lsh(new(big.Int).Exp(q[i], big.NewInt(3), nil), 1))
		if v.IsInt64() && (v.Int64() == 1 || v.Int64() == -1) {
			ones = append(ones, p[i].String()+"/"+q[i].String())
		}
	}
	same(t, "convergents with the value 1 or -1", ones, []string{"1/1"})
}

// The identities of Thue for N <= 8.
func TestThue(t *testing.T) {
	x, y, z := NewForm(1, 0), NewForm(0, 1), NewForm(1, 1)
	same(t, "k_N", []string{thueCheck(t, x, y, z, 0), thueCheck(t, x, y, z, 1), thueCheck(t, x, y, z, 2), thueCheck(t, x, y, z, 3)},
		[]string{"-2", "24", "-420", "8400"})
	for n := 4; n <= 8; n++ {
		thueCheck(t, x, y, z, n)
	}
	a, _, c := Thue(2)
	same(t, "A_2, C_2", []Form{a, c}, []Form{NewForm(6, 21, 21), NewForm(6, -9, 6)})
}

func thueCheck(t *testing.T, x, y, z Form, n int) string {
	t.Helper()
	m := 2*n + 1
	a, b, c := Thue(n)
	a1, b1, _ := Thue(n + 1)
	if !a.Times(x.Power(m)).Plus(1, b.Times(y.Power(m))).Equal(c.Times(z.Power(m))) {
		t.Errorf("identity (1) fails for N = %d", n)
	}
	k := new(big.Int).Binomial(int64(2*n+2), int64(n+1))
	k.Mul(k, new(big.Int).Binomial(int64(3*n+1), int64(n)))
	if n%2 == 0 {
		k.Neg(k)
	}
	left := a.Times(x.Power(m)).Times(b1).Times(y.Power(m+2)).Plus(-1, a1.Times(x.Power(m+2)).Times(b).Times(y.Power(m)))
	if !left.Equal(x.Times(y).Times(z).Power(m).Times(NewForm(1, 1, 1)).Times(Form{k})) {
		t.Errorf("identity (3) fails for N = %d", n)
	}
	return k.String()
}

// The table of Section 10.6 and the primes 2, 3, 11.
func TestPairs(t *testing.T) {
	for _, c := range []struct {
		primes []int64
		eq     int
		pairs  int
		last   [3]int64
	}{
		{[]int64{2}, 1, 3, [3]int64{1, 1, 2}},
		{[]int64{2, 3}, 4, 21, [3]int64{1, 8, 9}},
		{[]int64{2, 3, 5}, 17, 99, [3]int64{3, 125, 128}},
		{[]int64{2, 3, 5, 7}, 63, 375, [3]int64{1, 4374, 4375}},
		{[]int64{2, 3, 11}, 10, 57, [3]int64{}},
		{[]int64{2, 3, 5, 7, 11, 13}, 545, 3267, [3]int64{91, 1771470, 1771561}},
	} {
		e := Equations(c.primes, 100000000)
		if p := Pairs(e); len(e) != c.eq || len(p) != c.pairs {
			t.Errorf("%v: %d equations, %d pairs", c.primes, len(e), len(p))
		}
		if c.last[2] != 0 && e[len(e)-1] != c.last {
			t.Errorf("%v: the largest equation is %v", c.primes, e[len(e)-1])
		}
	}
}

// The list of Section 10.6 for x^3 - 2y^3 = +-2^i 3^j, up to a common sign.
func TestThueMahler(t *testing.T) {
	var got [][2]int64
	for x := int64(0); x <= 60; x++ {
		for y := int64(-60); y <= 60; y++ {
			if gcd(x, y) != 1 || x == 0 && y < 0 {
				continue
			}
			v := Value(1, 0, 0, -2, x, y)
			for _, p := range []int64{2, 3} {
				for v%p == 0 {
					v /= p
				}
			}
			if v == 1 || v == -1 {
				got = append(got, [2]int64{x, y})
			}
		}
	}
	same(t, "solutions", got, [][2]int64{{0, 1}, {1, -1}, {1, 0}, {1, 1}, {2, 1}, {5, 4}})
}

// The numbers of Section 10.8.
func TestHits(t *testing.T) {
	all, hits := Hits(1000)
	same(t, "equations and hits", []int{all, len(hits)}, []int{151896, 31})
	r := Radicals(1000)
	best, at := 0.0, [3]int64{}
	for _, h := range hits {
		if q := math.Log(float64(h[2])) / math.Log(float64(r[h[0]]*r[h[1]]*r[h[2]])); q > best {
			best, at = q, h
		}
	}
	same(t, "the highest quotient", fmt.Sprintf("%.4f %v", best, at), "1.4266 [3 125 128]")
	if 2+59049*109 != 23*23*23*23*23 || 2*3*23*109 != 15042 {
		t.Error("the equation of Section 10.8")
	}
	if s := fmt.Sprintf("%.5f", math.Log(6436343)/math.Log(15042)); !strings.HasPrefix(s, "1.6299") {
		t.Error(s)
	}
}
