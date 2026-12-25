package hermite

import (
	"math"
	"math/big"
	"strings"
	"testing"
)

func ratPoly(c ...int64) []*big.Rat {
	out := make([]*big.Rat, len(c))
	for i, x := range c {
		out[i] = big.NewRat(x, 1)
	}
	return out
}

var (
	twoSum   = []Factor{{ratPoly(0, 1), 2}, {ratPoly(-2, 0, 1), 1}} // 2 + [sqrt 2] + [-sqrt 2]
	pairSum  = []Factor{{ratPoly(-2, 0, 1), 1}}                     // [sqrt 2] + [-sqrt 2]
	squares  = []Factor{{ratPoly(0, 1), 1}, {ratPoly(-2, 1), -2}}   // 1 - 2[2]
	halfPair = []Factor{{[]*big.Rat{big.NewRat(-1, 2), new(big.Rat), big.NewRat(1, 1)}, 3}}
)

// TestFalseProduct compares N with ((p-1)!)^n times the numbers of the text, and
// checks the congruence for N modulo p.
func TestFalseProduct(t *testing.T) {
	for _, c := range []struct {
		name     string
		sum      []Factor
		n        int64
		l, b, d  int64 // d is the product of the D_i
		p        int64
		quotient string // N/((p-1)!)^n, or "" if the text does not print it
	}{
		{"two", twoSum, 3, 1, 2, -32, 3, "-1591680455383040"},
		{"two", twoSum, 3, 1, 2, -32, 5, "-10565327879477146247374815625216"},
		{"two", twoSum, 3, 1, 2, -32, 7, "-8921671360045683649466612872458016929012602896384"},
		{"pair", pairSum, 2, 1, 1, -8, 3, "43456"},
		{"pair", pairSum, 2, 1, 1, -8, 5, "3404618752"},
		{"squares", squares, 2, 1, -2, -4, 3, "73472"},
		{"squares", squares, 2, 1, -2, -4, 5, "5197330688"},
		{"half", halfPair, 2, 2, 9, -8, 5, ""},
		{"half", halfPair, 2, 2, 9, -8, 7, ""},
	} {
		v := FalseProduct(c.sum, c.l, c.p)
		if !v.IsInt() {
			t.Fatalf("%s, p = %d: N = %s is not an integer", c.name, c.p, v)
		}
		fact := new(big.Int).MulRange(1, c.p-1)
		q, r := new(big.Int).QuoRem(v.Num(), new(big.Int).Exp(fact, big.NewInt(c.n), nil), new(big.Int))
		if r.Sign() != 0 || c.quotient != "" && q.String() != c.quotient {
			t.Errorf("%s, p = %d: quotient %s, remainder %s", c.name, c.p, q, r)
		}
		pred := new(big.Int).Exp(big.NewInt(c.d), big.NewInt(c.p), nil)
		pred.Mul(pred, new(big.Int).Exp(big.NewInt(c.l), big.NewInt(c.n*c.p), nil))
		pred.Mul(pred, big.NewInt(c.b))
		if c.n%2 == 1 {
			pred.Neg(pred)
		}
		m := big.NewInt(c.p)
		if new(big.Int).Mod(new(big.Int).Sub(q, pred), m).Sign() != 0 || new(big.Int).Mod(q, m).Sign() == 0 {
			t.Errorf("%s, p = %d: the quotient %s is not %s modulo p", c.name, c.p, q, pred)
		}
	}
	if n := FalseProduct(twoSum, 1, 3); n.RatString() != "-12733443643064320" {
		t.Errorf("N = %s", n)
	}
}

// TestFalseValues checks J_1 = -230560 and J_2, J_3 = -238592 -+ 29136 sqrt 2, and
// the numbers -(432 +- 80 sqrt 2) of the exercise. The value of psi at sqrt 2 is
// a + b sqrt 2 with the even and the odd coefficients of psi.
func TestFalseValues(t *testing.T) {
	at := func(psi []*big.Rat) (a, b *big.Rat) {
		a, b = new(big.Rat), new(big.Rat)
		for i, c := range psi {
			v := new(big.Rat).Mul(c, big.NewRat(1<<(i/2), 1))
			if i%2 == 0 {
				a.Add(a, v)
			} else {
				b.Add(b, v)
			}
		}
		return a, b
	}
	psi, _ := falsePsi(twoSum, 1, 3)
	a, b := at(psi)
	if psi[0].RatString() != "-230560" || a.RatString() != "-238592" || b.RatString() != "-29136" {
		t.Errorf("J_1 = %s, J_2 = %s + %s sqrt 2", psi[0], a, b)
	}
	psi, _ = falsePsi(pairSum, 1, 3)
	if a, b = at(psi); a.RatString() != "-432" || b.RatString() != "-80" {
		t.Errorf("pair: %s + %s sqrt 2", a, b)
	}
}

// TestNormMod uses the norm a^2 - 2b^2 and a zero pivot.
func TestNormMod(t *testing.T) {
	for _, c := range []struct {
		psi, g []*big.Rat
		want   int64
	}{
		{ratPoly(3, 1), ratPoly(-2, 0, 1), 7},
		{ratPoly(0, 1), ratPoly(-2, 0, 1), -2},
		{ratPoly(0, 1, 0), ratPoly(-2, 0, 0, 1), 2},
		{ratPoly(0, 1, 0), ratPoly(0, -2, 0, 1), 0},
	} {
		if v := NormMod(c.psi, c.g); v.Cmp(big.NewRat(c.want, 1)) != 0 {
			t.Errorf("NormMod = %s, want %d", v, c.want)
		}
	}
}

// hermiteIntegral returns the integral of e^(t-u) f(u) over [0, t] by Simpson's rule.
func hermiteIntegral(f func(float64) float64, t float64) float64 {
	const n = 20000
	h, s := t/n, 0.0
	for i := 0; i <= n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		if i == 0 || i == n {
			w = 1
		}
		u := float64(i) * h
		s += w * math.Exp(t-u) * f(u)
	}
	return s * h / 3
}

// TestIntegrals computes the true numbers J_i of 2 + [sqrt 2] + [-sqrt 2].
func TestIntegrals(t *testing.T) {
	a, beta := []float64{0, math.Sqrt2, -math.Sqrt2}, []float64{2, 1, 1}
	numbers := func(p int) (out []float64, product float64) {
		product = 1
		for i := range a {
			f := func(u float64) float64 {
				y := 1.0
				for k := range a {
					e := p
					if k == i {
						e--
					}
					y *= math.Pow(u-a[k], float64(e))
				}
				return y
			}
			s := 0.0
			for k := range a {
				s += beta[k] * hermiteIntegral(f, a[k])
			}
			out, product = append(out, s), product*s
		}
		return out, product
	}
	three, product := numbers(3)
	for i, w := range []float64{-1.852, 2.840, -1.648} {
		if math.Abs(three[i]-w) > 0.0005 {
			t.Errorf("p = 3: J_%d = %.5f", i+1, three[i])
		}
	}
	if math.Abs(product-8.67) > 0.005 {
		t.Errorf("p = 3: product %.4f", product)
	}
	if _, product = numbers(5); math.Abs(product-5.90) > 0.005 {
		t.Errorf("p = 5: product %.4f", product)
	}
}

// TestSumBounds checks the bounds after the example and in the figure of the sizes.
func TestSumBounds(t *testing.T) {
	top := math.Sqrt(2.0/3) * 4 / 3 // the maximum of |x(x^2-2)|, at x^2 = 2/3
	at7 := 32 * math.Pow(2*math.Sqrt2*math.Exp(math.Sqrt2), 3) * math.Pow(1.0887, 18)
	if top > 1.0887 || top < 1.0886 || at7 > 240000 || at7 < 230000 || math.Pow(720, 3) != 373248000 {
		t.Errorf("maximum %.5f, bound at p = 7: %.0f", top, at7)
	}
	for p := 3; p < 200; p++ {
		if !big.NewInt(int64(p)).ProbablyPrime(20) {
			continue
		}
		fact, _ := math.Lgamma(float64(p))
		upper := math.Log(4*math.Sqrt2) + math.Sqrt2 + float64(3*p-1)*math.Log(2*math.Sqrt2)
		if (upper < fact) != (p >= 67) {
			t.Errorf("p = %d: %.2f and %.2f", p, upper, fact)
		}
	}
}

// TestSumValues checks the decimals that the chapter prints. A text is cut, not
// rounded.
func TestSumValues(t *testing.T) {
	r2, r3 := math.Sqrt2, math.Sqrt(3)
	e := math.Exp
	four := func(s, u float64) float64 { return e(s*r2) + e(u*r3) }
	fixed, omega := 1.0, 1.0
	for range 200 {
		fixed, omega = math.Cos(fixed), e(-omega)
	}
	for _, c := range []struct {
		x    float64
		text string
	}{
		{r2*math.E - 1, "2.8442"},
		{2*e(2) - 1, "13.7781"},
		{math.Sin(math.Pi / 180), "0.01745"},
		{math.Sin(1), "0.84147"},
		{math.J0(1), "0.76519"},
		{1 + e(r2) + e(-r2), "5.3563"},
		{e(r2) - 1, "3.1132"},
		{(1 + e(r2) + e(-r2)) * (e(r2) - 1), "16.6757"},
		{e(2*r2) - e(-r2), "16.6757"},
		{r2*e(r2) - 1, "4.8170"},
		{2*e(2*r2) - 1, "32.8376"},
		{2*e(2*r2) + 2*e(-2*r2) - 5, "28.9558"},
		{four(1, 1), "9.7654"},
		{four(1, -1), "4.2901"},
		{four(-1, 1), "5.8953"},
		{four(-1, -1), "0.4200"},
		{four(1, 1) * four(1, -1) * four(-1, 1) * four(-1, -1), "103.7448"},
		{2 + e(r2) + e(-r2), "6.3563"},
		{math.Pow(r2-1, 10), "0.00014"},
		{fixed, "0.73908"},
		{omega, "0.5671"},
		{4 * (e(r2) + e(-r2)), "17.4254"},
		{20 + 4*r2, "25.6568"},
		{20 + 4*r2 - 4*(e(r2)+e(-r2)), "8.2313"},
		{17.0/8 - e(0.75), "0.0079"},
	} {
		s := big.NewFloat(c.x).Text('f', 12)
		if !strings.HasPrefix(s, c.text) {
			t.Errorf("%s: got %s", c.text, s)
		}
	}
}
